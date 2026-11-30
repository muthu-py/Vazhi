import { useLayoutEffect, useRef, useState } from "react";
import type { Interaction, Session } from "@/modules/interaction";
import {
  beginVoiceCommand,
  browserCommandProvider,
} from "@/modules/voice_input";
import type { CaptureStatus } from "@/modules/voice_input";

const messages = {
  "en-IN": {
    command: "Speak a command",
    stop: "Stop listening",
    starting: "Starting microphone…",
    listening: "Listening for one command…",
    unclear: "The command was unclear. Try again, type, or use the controls.",
    unavailable:
      "On-device commands are unavailable. Type or use the controls.",
    denied:
      "Microphone access was denied. Use Wispr, type, or go back to the controls.",
  },
  "ta-IN": {
    command: "கட்டளையைச் சொல்லுங்கள்",
    stop: "கேட்பதை நிறுத்துங்கள்",
    starting: "ஒலிவாங்கி தொடங்குகிறது…",
    listening: "ஒரு கட்டளையைக் கேட்கிறது…",
    unclear: "கட்டளை தெளிவாக இல்லை. மீண்டும் சொல்லுங்கள் அல்லது எழுதுங்கள்.",
    unavailable:
      "சாதனத்தில் குரல் கட்டளைகள் கிடைக்கவில்லை. எழுதுங்கள் அல்லது பொத்தான்களைப் பயன்படுத்துங்கள்.",
    denied: "ஒலிவாங்கிக்கு அனுமதி இல்லை. விஸ்பரைப் பயன்படுத்துங்கள் அல்லது எழுதுங்கள்.",
  },
  "hi-IN": {
    command: "आदेश बोलें",
    stop: "सुनना बंद करें",
    starting: "माइक्रोफ़ोन शुरू हो रहा है…",
    listening: "एक आदेश सुन रहे हैं…",
    unclear: "आदेश साफ़ नहीं था। फिर बोलें, लिखें या बटन इस्तेमाल करें।",
    unavailable:
      "इस डिवाइस पर बोलकर आदेश देना उपलब्ध नहीं है। लिखें या बटन इस्तेमाल करें।",
    denied: "माइक्रोफ़ोन की अनुमति नहीं मिली। Wispr इस्तेमाल करें या लिखें।",
  },
};

export function commandLabel(language: Session["preferences"]["language"]) {
  return messages[language].command;
}

export function useCommandCapture(
  session: Session,
  interaction: Interaction,
  onSubmit: (transcript: string) => void,
) {
  const [status, setStatus] = useState<CaptureStatus>("idle");
  const close = useRef<(() => void) | null>(null);
  const stop = () => {
    close.current?.();
    close.current = null;
  };
  useLayoutEffect(() => {
    const abort = () => {
      close.current?.();
      close.current = null;
    };
    const visibility = () => {
      if (document.hidden) abort();
    };
    window.addEventListener("blur", abort);
    window.addEventListener("pagehide", abort);
    document.addEventListener("visibilitychange", visibility);
    const unsubscribe = interaction.subscribe(() => {
      const current = interaction.getSnapshot();
      if (current.busy || current.session !== session) abort();
    });
    return () => {
      unsubscribe();
      window.removeEventListener("blur", abort);
      window.removeEventListener("pagehide", abort);
      document.removeEventListener("visibilitychange", visibility);
      abort();
    };
  }, [interaction, session]);

  const allowed = session.task?.voice_commands;
  const words = messages[session.preferences.language];
  const active = status === "starting" || status === "listening";
  return {
    eligible: !!allowed?.length,
    active,
    listening: status === "listening",
    label: active ? words.stop : words.command,
    message: status === "idle" ? "" : words[status],
    toggle() {
      if (active) {
        stop();
        return;
      }
      const provider = browserCommandProvider(window);
      if (!provider || !allowed?.length || document.hidden) {
        setStatus("unavailable");
        return;
      }
      interaction.interrupt();
      close.current = beginVoiceCommand(
        provider,
        session.preferences.language,
        allowed,
        (text) => {
          if (interaction.submitVoice(text, session)) onSubmit(text);
          else setStatus("unclear");
        },
        setStatus,
      );
    },
  };
}
