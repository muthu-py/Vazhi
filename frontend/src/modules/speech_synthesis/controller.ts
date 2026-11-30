export interface SpeechRequest {
  text: string;
  language: string;
  rate: number;
}

export interface SpeechVoice {
  lang: string;
}

export interface SpeechEvents {
  start: () => void;
  end: () => void;
  error: () => void;
}

export interface SpeechProvider {
  voices(): readonly SpeechVoice[];
  listenForVoices(listener: () => void): () => void;
  enqueue(
    request: SpeechRequest,
    voice: SpeechVoice,
    events: SpeechEvents,
  ): () => void;
  cancel(): void;
}

type Playback = (events: SpeechEvents) => () => void;

export interface SpeechFallback {
  prepare(request: SpeechRequest): Playback | null;
}

export type SpeechStatus =
  "idle" | "starting" | "speaking" | "unavailable" | "error";

export interface SpeechSnapshot {
  status: SpeechStatus;
  languages: readonly string[];
}

export function createSpeechController(
  provider: SpeechProvider | null,
  fallback?: SpeechFallback,
) {
  const subscribers = new Set<() => void>();
  let last: SpeechRequest | null = null;
  let detach: (() => void) | undefined;
  let generation = 0;
  let disposed = false;
  let snapshot: SpeechSnapshot = { status: "idle", languages: listLanguages() };

  function listLanguages() {
    return [...new Set(provider?.voices().map(({ lang }) => lang))];
  }

  function publish(status: SpeechStatus) {
    if (disposed) return;
    snapshot = { status, languages: listLanguages() };
    subscribers.forEach((listener) => listener());
  }

  const unlisten = provider?.listenForVoices(() => publish(snapshot.status));

  function stop() {
    generation += 1;
    if (!detach) return;
    const release = detach;
    detach = undefined;
    release();
  }

  function play(enqueue: Playback, onStartupError?: () => void) {
    const current = ++generation;
    publish("starting");
    if (current !== generation) return;
    let started = false;
    let enqueuing = true;
    let settled: "idle" | "error" | undefined;
    const timeout = setTimeout(() => finish("error"), 4000);

    function finish(status: "idle" | "error") {
      if (current !== generation || disposed) return;
      if (enqueuing) {
        settled ??= status;
        return;
      }
      clearTimeout(timeout);
      generation += 1;
      const release = detach;
      detach = undefined;
      release?.();
      if (status === "error" && !started && onStartupError) onStartupError();
      else publish(status);
    }

    try {
      const release = enqueue({
        start: () => {
          if (current !== generation || settled) return;
          started = true;
          clearTimeout(timeout);
          publish("speaking");
        },
        end: () => finish("idle"),
        error: () => finish("error"),
      });
      const cleanup = () => {
        clearTimeout(timeout);
        release();
      };
      if (current === generation) detach = cleanup;
      else cleanup();
    } catch {
      finish("error");
    }
    enqueuing = false;
    if (settled) finish(settled);
  }

  function speak(request: SpeechRequest) {
    if (disposed) return;
    stop();
    if (
      !request.text.trim() ||
      !Number.isFinite(request.rate) ||
      request.rate < 0.7 ||
      request.rate > 1.2
    ) {
      publish("error");
      return;
    }

    last = { ...request };
    const language = request.language.toLowerCase();
    const primary = language.split("-")[0];
    const voices = provider?.voices() ?? [];
    const voice =
      voices.find(({ lang }) => lang.toLowerCase() === language) ??
      voices.find(({ lang }) => lang.toLowerCase().split("-")[0] === primary);
    function playClip(missing: "unavailable" | "error") {
      const clip = fallback?.prepare(request);
      if (clip) play(clip);
      else publish(missing);
    }
    if (!provider || !voice) {
      playClip("unavailable");
      return;
    }

    play(
      (events) => {
        let release: () => void;
        try {
          release = provider.enqueue(request, voice, events);
        } catch (error) {
          provider.cancel();
          throw error;
        }
        return () => {
          release();
          provider.cancel();
        };
      },
      () => playClip("error"),
    );
  }

  return {
    getSnapshot: () => snapshot,
    subscribe(listener: () => void) {
      if (!disposed) subscribers.add(listener);
      return () => {
        subscribers.delete(listener);
      };
    },
    speak,
    repeat() {
      if (last) speak(last);
    },
    cancel() {
      stop();
      publish("idle");
    },
    dispose() {
      if (disposed) return;
      disposed = true;
      stop();
      last = null;
      unlisten?.();
      subscribers.clear();
    },
  };
}

export type SpeechController = ReturnType<typeof createSpeechController>;
