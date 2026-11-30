import type { SpeechProvider } from "./controller";

export function browserSpeechProvider(
  host?: Window & typeof globalThis,
): SpeechProvider | null {
  if (
    !host?.speechSynthesis ||
    typeof host.SpeechSynthesisUtterance !== "function"
  )
    return null;
  const synthesis = host.speechSynthesis;
  const Utterance = host.SpeechSynthesisUtterance;
  let browserVoices: readonly SpeechSynthesisVoice[] = [];
  return {
    voices() {
      browserVoices = synthesis.getVoices();
      return browserVoices;
    },
    listenForVoices(listener) {
      synthesis.addEventListener("voiceschanged", listener);
      return () => synthesis.removeEventListener("voiceschanged", listener);
    },
    enqueue(request, voice, events) {
      const utterance = new Utterance(request.text);
      utterance.lang = voice.lang;
      utterance.rate = request.rate;
      const selected =
        browserVoices.find((candidate) => candidate === voice) ??
        browserVoices.find((candidate) => candidate.lang === voice.lang);
      if (!selected)
        throw new Error("The selected browser voice is unavailable.");
      utterance.voice = selected;
      utterance.onstart = events.start;
      utterance.onend = events.end;
      utterance.onerror = events.error;
      const release = () => {
        utterance.onstart = null;
        utterance.onend = null;
        utterance.onerror = null;
      };
      try {
        synthesis.speak(utterance);
      } catch (error) {
        release();
        throw error;
      }
      return release;
    },
    cancel() {
      synthesis.cancel();
    },
  };
}
