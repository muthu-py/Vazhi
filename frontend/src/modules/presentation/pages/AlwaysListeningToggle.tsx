/**
 * AlwaysListeningToggle
 *
 * A self-contained toggle that enables/disables continuous background voice
 * capture via `useContinuousCapture`.  When active, a fixed "🎤 Listening…"
 * badge is shown at the bottom of the screen so the user always knows the
 * microphone is live, even while in Gmail or Google Maps.
 *
 * Accessibility
 * - Toggle button ≥ 80×80 px (mic target size per Vazhi elderly-first standards).
 * - `role="status"` live region for the badge so screen readers announce it.
 * - Visible :focus-visible outline.
 * - Hidden entirely when continuous SpeechRecognition is unavailable.
 * - Respects `prefers-reduced-motion` (no animation on badge).
 */

import { useState } from "react";
import type { Interaction, Session } from "@/modules/interaction";
import { useContinuousCapture } from "@/modules/voice_input/use-continuous-capture";
import type { AssistantCopy } from "../assistant-copy";

interface AlwaysListeningToggleProps {
  session: Session;
  interaction: Interaction;
  copy: AssistantCopy;
  disabled: boolean;
  onCommand: () => void;
}

export function AlwaysListeningToggle({
  session,
  interaction,
  copy,
  disabled,
  onCommand,
}: AlwaysListeningToggleProps) {
  const [enabled, setEnabled] = useState(false);

  const capture = useContinuousCapture({
    session,
    interaction,
    enabled: enabled && !disabled,
    onCommand: () => onCommand(),
  });

  if (!capture.available) return null;

  const isListening = capture.status === "listening";
  const isDenied = capture.status === "denied";
  const isUnavailable = capture.status === "unavailable";

  function toggle() {
    if (disabled) return;
    setEnabled((prev) => !prev);
  }

  return (
    <div className="vazhi-always-listening">
      <button
        className={`vazhi-always-btn ${enabled ? "vazhi-always-btn--active" : ""}`}
        aria-pressed={enabled}
        aria-label={enabled ? copy.stopListening : copy.keepListening}
        disabled={disabled}
        onClick={toggle}
      >
        <span className="vazhi-always-icon" aria-hidden="true">
          {enabled ? "🎤" : "🎙"}
        </span>
        <span className="vazhi-always-label">
          {enabled ? copy.stopListening : copy.keepListening}
        </span>
      </button>

      {enabled && <p className="vazhi-always-hint">{copy.listeningHint}</p>}

      {enabled && capture.lastHeard && (
        <p className="vazhi-always-hint" role="status">
          “{capture.lastHeard}”
        </p>
      )}

      {isDenied && (
        <p className="vazhi-always-warning" role="alert">
          {copy.listeningDenied}
        </p>
      )}

      {isUnavailable && !isDenied && (
        <p className="vazhi-always-warning" role="alert">
          {copy.listeningUnavailable}
          {capture.lastError ? ` (${capture.lastError})` : ""}
        </p>
      )}

      {/* Fixed badge — shown only when microphone is actively listening */}
      {isListening && (
        <div className="vazhi-listening-badge" role="status" aria-live="polite">
          {copy.listeningBadge}
        </div>
      )}
    </div>
  );
}
