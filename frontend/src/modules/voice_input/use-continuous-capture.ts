/**
 * useContinuousCapture
 *
 * Keeps the microphone open continuously (via `continuousBrowserCommandProvider`)
 * so the user can say a voice command while Vazhi is minimised or snapped in a
 * side window — without switching focus back to the Vazhi tab.
 *
 * Key design decisions
 * --------------------
 * - Does NOT abort on `window.blur` or `visibilitychange`, unlike the one-shot
 *   `useCommandCapture` hook.  This is intentional so that recognition persists
 *   when the user is in Gmail / Google Maps.
 * - After every `end` event (browser closes the stream), the hook automatically
 *   restarts recognition as long as `enabled` is still true.
 * - Accepts `confidence === 0` (some browsers omit confidence in continuous
 *   mode) or `confidence >= 0.5`, relying on strict `matchesVoiceCommand`
 *   matching against the step's allowed commands.
 * - Stops with `"unavailable"` after 3 consecutive non-recoverable errors
 *   (e.g. `"network"`, `"audio-capture"`) instead of looping silently.
 * - Exposes `lastHeard` and `lastError` for transparent UI feedback.
 */

import { useEffect, useLayoutEffect, useRef, useState } from "react";
import type { Interaction, Session } from "@/modules/interaction";
import {
  continuousBrowserCommandProvider,
  matchesVoiceCommand,
} from "./voice-command";
import type { CaptureStatus } from "./voice-command";

export interface ContinuousCaptureOptions {
  session: Session;
  interaction: Interaction;
  enabled: boolean;
  /** Called with the matched command text after the interaction is submitted. */
  onCommand?: (text: string) => void;
}

export interface ContinuousCaptureHandle {
  /** Whether continuous SpeechRecognition is available in this browser. */
  available: boolean;
  status: CaptureStatus;
  /** Most recent final transcript heard (matched or unmatched), for feedback. */
  lastHeard: string | null;
  /** Most recent SpeechRecognition error reason, if any. */
  lastError: string | null;
}

const RESTART_DELAY_MS = 300;
const MAX_CONSECUTIVE_ERRORS = 3;

function checkAvailability(): boolean {
  return (
    continuousBrowserCommandProvider(
      typeof window !== "undefined" ? window : {},
    ) !== null
  );
}

export function useContinuousCapture({
  session,
  interaction,
  enabled,
  onCommand,
}: ContinuousCaptureOptions): ContinuousCaptureHandle {
  const [status, setStatus] = useState<CaptureStatus>("idle");
  const [lastHeard, setLastHeard] = useState<string | null>(null);
  const [lastError, setLastError] = useState<string | null>(null);
  const [available] = useState(checkAvailability);

  const sessionRef = useRef(session);
  const interactionRef = useRef(interaction);
  const onCommandRef = useRef(onCommand);

  useLayoutEffect(() => {
    sessionRef.current = session;
  });
  useLayoutEffect(() => {
    interactionRef.current = interaction;
  });
  useLayoutEffect(() => {
    onCommandRef.current = onCommand;
  });

  const providerRef = useRef(
    continuousBrowserCommandProvider(
      typeof window !== "undefined" ? window : {},
    ),
  );

  useEffect(() => {
    if (!enabled || !providerRef.current) {
      setStatus("idle");
      setLastError(null);
      return;
    }

    const provider = providerRef.current;
    let live = true;
    let release: (() => void) | null = null;
    let restartTimer: ReturnType<typeof setTimeout> | null = null;
    let denied = false;
    let consecutiveErrors = 0;

    function stop() {
      live = false;
      if (restartTimer !== null) {
        clearTimeout(restartTimer);
        restartTimer = null;
      }
      release?.();
      release = null;
    }

    function startRecognition() {
      if (!live || denied) return;
      const currentSession = sessionRef.current;
      const allowed = currentSession.task?.voice_commands;
      if (!allowed?.length) {
        setStatus("idle");
        return;
      }

      setStatus("starting");

      try {
        release = provider.start(currentSession.preferences.language, {
          start: () => {
            if (live) {
              setStatus("listening");
              setLastError(null);
            }
          },
          result: (text, confidence) => {
            if (!live) return;
            consecutiveErrors = 0;
            setLastHeard(text);
            // Some browsers report confidence === 0 when confidence is omitted.
            const confident =
              confidence === 0 ||
              (Number.isFinite(confidence) && confidence >= 0.5);
            if (!confident || !matchesVoiceCommand(text, allowed)) return;
            const capturedSession = sessionRef.current;
            interactionRef.current.interrupt();
            if (interactionRef.current.submitVoice(text, capturedSession)) {
              onCommandRef.current?.(text);
            }
          },
          end: () => {
            release = null;
            if (!live) {
              setStatus("idle");
              return;
            }
            restartTimer = setTimeout(() => {
              restartTimer = null;
              startRecognition();
            }, RESTART_DELAY_MS);
          },
          error: (reason) => {
            release = null;
            if (!live) return;
            if (reason === "not-allowed" || reason === "service-not-allowed") {
              denied = true;
              live = false;
              setLastError(reason);
              setStatus("denied");
              return;
            }
            // "no-speech" and "aborted" are normal in continuous mode; restart.
            if (reason === "no-speech" || reason === "aborted") {
              restartTimer = setTimeout(() => {
                restartTimer = null;
                startRecognition();
              }, RESTART_DELAY_MS);
              return;
            }
            consecutiveErrors += 1;
            setLastError(reason ?? "error");
            if (consecutiveErrors >= MAX_CONSECUTIVE_ERRORS) {
              live = false;
              setStatus("unavailable");
              return;
            }
            restartTimer = setTimeout(() => {
              restartTimer = null;
              startRecognition();
            }, RESTART_DELAY_MS);
          },
        });
      } catch {
        setStatus("unavailable");
        live = false;
      }
    }

    startRecognition();

    return () => {
      stop();
      setStatus("idle");
    };
  }, [enabled, session.task?.voice_commands, session.preferences.language]);

  return { available, status, lastHeard, lastError };
}
