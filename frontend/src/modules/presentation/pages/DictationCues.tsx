import { useState } from "react";
import type { Guidance, Language } from "@/modules/interaction";

const labels = {
  "en-IN": {
    title: "Dictation help",
    back: "Previous cue",
    next: "Next cue",
    listen: "Listen to cue",
  },
  "ta-IN": {
    title: "பேசிப் பதிவுசெய்ய உதவி",
    back: "முந்தைய வழிமுறை",
    next: "அடுத்த வழிமுறை",
    listen: "வழிமுறையைக் கேளுங்கள்",
  },
  "hi-IN": {
    title: "बोलकर लिखने की मदद",
    back: "पिछला निर्देश",
    next: "अगला निर्देश",
    listen: "निर्देश सुनें",
  },
};

export function DictationCues({
  cues,
  language,
  size,
  speechDisabled = false,
  onSpeak,
  onNavigate,
}: {
  cues: Guidance[];
  language: Language;
  size: number;
  speechDisabled?: boolean;
  onSpeak: (cue: number) => void;
  onNavigate: () => void;
}) {
  const [index, setIndex] = useState(0);
  const cue = cues[index];
  if (!cue) return null;
  const words = labels[language];
  function move(offset: number) {
    onNavigate();
    setIndex((current) =>
      Math.max(0, Math.min(cues.length - 1, current + offset)),
    );
  }
  return (
    <details className="vazhi-mistakes">
      <summary>{words.title}</summary>
      <p
        lang={cue.language}
        style={{ fontSize: size }}
        aria-live="polite"
        className="vazhi-instruction"
      >
        {cue.text}
      </p>
      <div className="vazhi-actions">
        <button disabled={index === 0} onClick={() => move(-1)}>
          {words.back}
        </button>
        <button disabled={index === cues.length - 1} onClick={() => move(1)}>
          {words.next}
        </button>
        <button disabled={speechDisabled} onClick={() => onSpeak(index)}>
          {words.listen}
        </button>
      </div>
    </details>
  );
}
