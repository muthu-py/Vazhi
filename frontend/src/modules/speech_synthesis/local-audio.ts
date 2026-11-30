import type { SpeechFallback } from "./controller";
import manifest from "./speech-manifest.json";

export function localSpeechFallback(
  createAudio: () => HTMLAudioElement,
): SpeechFallback {
  const clips: Record<string, Record<string, string>> = manifest;
  return {
    prepare({ text, language, rate }) {
      const locale = Object.hasOwn(clips, language) ? clips[language] : null;
      if (!locale || !Object.hasOwn(locale, text)) return null;
      const name = locale[text];
      return (events) => {
        const audio = createAudio();
        audio.preload = "none";
        audio.defaultPlaybackRate = rate;
        audio.src = `${import.meta.env.BASE_URL}assets/speech/${name}`;
        audio.playbackRate = rate;
        audio.addEventListener("playing", events.start);
        audio.addEventListener("ended", events.end);
        audio.addEventListener("error", events.error);
        const release = () => {
          audio.removeEventListener("playing", events.start);
          audio.removeEventListener("ended", events.end);
          audio.removeEventListener("error", events.error);
          audio.pause();
          audio.removeAttribute("src");
          audio.load();
        };
        try {
          void audio.play().catch(events.error);
        } catch (error) {
          release();
          throw error;
        }
        return release;
      };
    },
  };
}
