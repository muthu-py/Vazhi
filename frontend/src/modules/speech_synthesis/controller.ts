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

export type SpeechStatus =
  "idle" | "starting" | "speaking" | "unavailable" | "error";

export interface SpeechSnapshot {
  status: SpeechStatus;
  languages: readonly string[];
}

export function createSpeechController(provider: SpeechProvider | null) {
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
    provider?.cancel();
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
    if (!provider || !voice) {
      publish("unavailable");
      return;
    }

    const current = generation;
    publish("starting");
    if (current !== generation) return;
    function finish(status: "idle" | "error") {
      if (current !== generation || disposed) return;
      generation += 1;
      const release = detach;
      detach = undefined;
      release?.();
      publish(status);
    }
    try {
      const release = provider.enqueue(request, voice, {
        start: () => {
          if (current === generation) publish("speaking");
        },
        end: () => finish("idle"),
        error: () => finish("error"),
      });
      if (current === generation) detach = release;
      else release();
    } catch {
      finish("error");
    }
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
