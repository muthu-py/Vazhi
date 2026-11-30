export type CaptureStatus =
  "idle" | "starting" | "listening" | "unclear" | "unavailable" | "denied";
export interface CaptureEvents {
  start(): void;
  result(text: string, confidence: number): void;
  end(): void;
  error(reason?: string): void;
}
export interface CommandProvider {
  start(language: string, events: CaptureEvents): () => void;
}

export function matchesVoiceCommand(
  text: string,
  allowed: readonly string[],
): boolean {
  const command = text
    .normalize("NFKC")
    .trim()
    .toLowerCase()
    .replace(/[.!।]+$/u, "");
  if (/["“”«»?।！？]/u.test(command) || /^[‘']/u.test(command)) return false;
  const normalized = command
    .replace(/['’]/gu, " ")
    .trim()
    .replace(/\s+/gu, " ");
  return !!normalized && allowed.includes(normalized);
}

export function beginVoiceCommand(
  provider: CommandProvider,
  language: string,
  allowed: readonly string[],
  submit: (text: string) => void,
  status: (status: CaptureStatus) => void,
): () => void {
  let live = true;
  let transcript: string | undefined;
  let conflict = false;
  let release: (() => void) | undefined;
  let deferred: string | undefined;
  function finish(next: CaptureStatus) {
    if (!live) return false;
    live = false;
    clearTimeout(timeout);
    release?.();
    status(next);
    return true;
  }
  const timeout = setTimeout(() => finish("unavailable"), 15000);
  status("starting");
  try {
    release = provider.start(language, {
      start: () => {
        if (live) status("listening");
      },
      result: (text, confidence) => {
        if (!live) return;
        if (
          !Number.isFinite(confidence) ||
          confidence < 0.8 ||
          !matchesVoiceCommand(text, allowed) ||
          (transcript && transcript !== text)
        ) {
          conflict = true;
          return;
        }
        transcript = text;
      },
      end: () => {
        const command = conflict ? undefined : transcript;
        if (!finish(command ? "idle" : "unclear") || !command) return;
        if (release) submit(command);
        else deferred = command;
      },
      error: (reason) => {
        finish(
          reason === "not-allowed" || reason === "service-not-allowed"
            ? "denied"
            : "unavailable",
        );
      },
    });
    if (!live) release();
  } catch {
    deferred = undefined;
    finish("unavailable");
  }
  if (deferred) submit(deferred);
  return () => {
    finish("idle");
  };
}

interface Recognition {
  lang: string;
  processLocally?: boolean;
  continuous: boolean;
  interimResults: boolean;
  maxAlternatives: number;
  onstart: (() => void) | null;
  onend: (() => void) | null;
  onerror: ((event: { error?: string }) => void) | null;
  onresult:
    | ((event: {
        resultIndex: number;
        results: ArrayLike<{
          isFinal: boolean;
          0?: { transcript: string; confidence: number };
        }>;
      }) => void)
    | null;
  start(): void;
  abort(): void;
}
interface RecognitionHost {
  SpeechRecognition?: new () => Recognition;
  webkitSpeechRecognition?: new () => Recognition;
}

export function browserCommandProvider(host: object): CommandProvider | null {
  const { SpeechRecognition, webkitSpeechRecognition } =
    host as RecognitionHost;
  const Constructor = SpeechRecognition ?? webkitSpeechRecognition;
  if (!Constructor || !("processLocally" in Constructor.prototype)) return null;
  return {
    start(language, events) {
      const recognition = new Constructor();
      recognition.processLocally = true;
      recognition.lang = language;
      recognition.continuous = false;
      recognition.interimResults = false;
      recognition.maxAlternatives = 1;
      recognition.onstart = events.start;
      recognition.onend = events.end;
      recognition.onerror = ({ error }) => events.error(error);
      recognition.onresult = ({ results, resultIndex }) => {
        for (let index = resultIndex; index < results.length; index += 1) {
          const result = results[index];
          const candidate = result?.[0];
          if (result?.isFinal && candidate)
            events.result(candidate.transcript, candidate.confidence);
        }
      };
      const release = () => {
        recognition.onstart = null;
        recognition.onend = null;
        recognition.onerror = null;
        recognition.onresult = null;
        try {
          recognition.abort();
        } catch {
          /* The browser may have already released the microphone. */
        }
      };
      try {
        recognition.start();
      } catch (error) {
        release();
        throw error;
      }
      return release;
    },
  };
}

/**
 * A continuous voice-command provider that keeps the microphone open across
 * utterances and does NOT require the `processLocally` extension.
 *
 * Use this for the "always listening" mode so the user can say a command
 * while Vazhi is minimised / snapped to a side window without switching back.
 *
 * Returns null when SpeechRecognition is entirely unavailable.
 */
export function continuousBrowserCommandProvider(
  host: object,
): CommandProvider | null {
  const { SpeechRecognition, webkitSpeechRecognition } =
    host as RecognitionHost;
  const Constructor = SpeechRecognition ?? webkitSpeechRecognition;
  if (!Constructor) return null;
  return {
    start(language, events) {
      const recognition = new Constructor();
      recognition.lang = language;
      recognition.continuous = true;
      recognition.interimResults = false;
      recognition.maxAlternatives = 1;
      recognition.onstart = events.start;
      recognition.onend = events.end;
      recognition.onerror = ({ error }) => events.error(error);
      recognition.onresult = ({ results, resultIndex }) => {
        for (let index = resultIndex; index < results.length; index += 1) {
          const result = results[index];
          const candidate = result?.[0];
          if (result?.isFinal && candidate)
            events.result(candidate.transcript, candidate.confidence);
        }
      };
      const release = () => {
        recognition.onstart = null;
        recognition.onend = null;
        recognition.onerror = null;
        recognition.onresult = null;
        try {
          recognition.abort();
        } catch {
          /* The browser may have already released the microphone. */
        }
      };
      try {
        recognition.start();
      } catch (error) {
        release();
        throw error;
      }
      return release;
    },
  };
}
