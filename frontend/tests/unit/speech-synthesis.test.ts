import { expect, test, vi } from "vitest";

import {
  browserSpeechProvider,
  createSpeechController,
  localSpeechFallback,
} from "@/modules/speech_synthesis";
import type { SpeechEvents, SpeechProvider } from "@/modules/speech_synthesis";

const instruction = { text: "Open Gmail.", language: "en-IN", rate: 0.8 };

function fixture() {
  const voices = [{ lang: "en-GB" }, { lang: "en-IN" }];
  const events: SpeechEvents[] = [];
  const detach = vi.fn();
  const cancel = vi.fn();
  const unlisten = vi.fn();
  let voiceChanged = () => {};
  const enqueue = vi.fn<SpeechProvider["enqueue"]>(
    (_request, _voice, status) => {
      events.push(status);
      return detach;
    },
  );
  const provider: SpeechProvider = {
    voices: () => voices,
    enqueue,
    cancel,
    listenForVoices(callback) {
      voiceChanged = callback;
      return unlisten;
    },
  };
  return {
    voices,
    events,
    enqueue,
    detach,
    cancel,
    voiceChanged: () => voiceChanged(),
    unlisten,
    provider,
  };
}

test("reads available voices and selects exact then same-language regional voices", () => {
  const fake = fixture();
  const controller = createSpeechController(fake.provider);
  const updated = vi.fn();
  controller.subscribe(updated);
  controller.speak(instruction);
  expect(fake.enqueue.mock.calls[0].slice(0, 2)).toEqual([
    instruction,
    { lang: "en-IN" },
  ]);
  fake.events[0].start();
  expect(controller.getSnapshot().status).toBe("speaking");
  fake.events[0].end();
  expect(controller.getSnapshot().status).toBe("idle");
  fake.voices.pop();
  fake.voiceChanged();
  expect(controller.getSnapshot().languages).toEqual(["en-GB"]);
  controller.repeat();
  expect(fake.enqueue.mock.calls[1][1]).toEqual({ lang: "en-GB" });
  expect(updated).toHaveBeenCalled();
});

test("invalidates overlapping or cancelled callbacks and detaches on disposal", () => {
  const fake = fixture();
  const controller = createSpeechController(fake.provider);
  controller.speak(instruction);
  fake.cancel.mockImplementation(() => fake.events[0].end());
  controller.repeat();
  expect(fake.detach).toHaveBeenCalled();
  expect(controller.getSnapshot().status).toBe("starting");
  fake.events[0].error();
  expect(controller.getSnapshot().status).toBe("starting");
  fake.events[1].start();
  controller.cancel();
  fake.events[1].start();
  expect(controller.getSnapshot().status).toBe("idle");
  controller.speak(instruction);
  fake.events[2].error();
  expect(controller.getSnapshot().status).toBe("error");
  controller.dispose();
  expect(fake.unlisten).toHaveBeenCalledOnce();
  controller.repeat();
  expect(fake.enqueue).toHaveBeenCalledTimes(3);
});

test("falls back on absent voices or providers and safely rejects invalid requests", () => {
  const absent = createSpeechController(null);
  absent.speak(instruction);
  expect(absent.getSnapshot().status).toBe("unavailable");
  const fake = fixture();
  const controller = createSpeechController(fake.provider);
  controller.speak({ ...instruction, language: "ta-IN" });
  expect(controller.getSnapshot().status).toBe("unavailable");
  fake.voices.push({ lang: "ta-IN" });
  fake.voiceChanged();
  controller.repeat();
  expect(fake.enqueue).toHaveBeenCalledTimes(1);
  controller.speak({ ...instruction, rate: 1.5 });
  expect(controller.getSnapshot().status).toBe("error");
  expect(fake.enqueue).toHaveBeenCalledTimes(1);
});

test("honors cancellation by a synchronous starting subscriber", () => {
  const fake = fixture();
  const controller = createSpeechController(fake.provider);
  controller.subscribe(() => {
    if (controller.getSnapshot().status === "starting") controller.cancel();
  });
  controller.speak(instruction);
  expect(fake.enqueue).not.toHaveBeenCalled();
  expect(controller.getSnapshot().status).toBe("idle");
});

test("adapts browser voices, rate, events and cleanup without defaulting to another language", () => {
  class Utterance {
    constructor(public text: string) {}
  }
  const browser = {
    getVoices: () => [{ lang: "en-GB" }, { lang: "ta-IN" }],
    addEventListener: vi.fn(),
    removeEventListener: vi.fn(),
    speak: vi.fn(),
    cancel: vi.fn(),
  };
  const provider = browserSpeechProvider({
    speechSynthesis: browser,
    SpeechSynthesisUtterance: Utterance,
  } as unknown as Window & typeof globalThis);
  const controller = createSpeechController(provider);
  controller.speak({ text: "வணக்கம்", language: "ta-IN", rate: 0.7 });
  const spoken = browser.speak.mock.calls[0][0];
  expect(spoken).toMatchObject({
    text: "வணக்கம்",
    lang: "ta-IN",
    voice: { lang: "ta-IN" },
    rate: 0.7,
  });
  spoken.onstart();
  expect(controller.getSnapshot().status).toBe("speaking");
  controller.dispose();
  expect(spoken.onstart).toBeNull();
  expect(browser.cancel).toHaveBeenCalledOnce();
  expect(browser.removeEventListener).toHaveBeenCalledWith(
    "voiceschanged",
    expect.any(Function),
  );
  expect(browserSpeechProvider()).toBeNull();
});

test("uses the local clip for missing voices and browser startup errors", () => {
  const fake = fixture();
  const events: SpeechEvents[] = [];
  const release = vi.fn();
  const enqueue = vi.fn((next: SpeechEvents) => {
    events.push(next);
    return release;
  });
  const controller = createSpeechController(fake.provider, {
    prepare: () => enqueue,
  });
  controller.speak({ ...instruction, language: "ta-IN" });
  expect(fake.enqueue).not.toHaveBeenCalled();
  events[0].start();
  expect(controller.getSnapshot().status).toBe("speaking");
  controller.speak(instruction);
  expect(release).toHaveBeenCalledOnce();
  fake.events[0].error();
  expect(fake.cancel).toHaveBeenCalledOnce();
  expect(enqueue).toHaveBeenCalledTimes(2);
  fake.events[0].start();
  expect(controller.getSnapshot().status).toBe("starting");
  events[1].end();
  expect(controller.getSnapshot().status).toBe("idle");
  controller.speak(instruction);
  fake.events[1].start();
  fake.events[1].error();
  expect(controller.getSnapshot().status).toBe("error");
  expect(enqueue).toHaveBeenCalledTimes(2);
});

test("falls back when the browser starts neither playback nor an error", () => {
  vi.useFakeTimers();
  try {
    const fake = fixture();
    const enqueue = vi.fn(() => vi.fn());
    const controller = createSpeechController(fake.provider, {
      prepare: () => enqueue,
    });
    controller.speak(instruction);
    vi.advanceTimersByTime(4000);
    expect(fake.cancel).toHaveBeenCalledOnce();
    expect(enqueue).toHaveBeenCalledOnce();
    controller.dispose();
    expect(vi.getTimerCount()).toBe(0);
  } finally {
    vi.useRealTimers();
  }
});

test("handles missing clips, autoplay rejection, repeat and interruption", async () => {
  const audio = document.createElement("audio");
  const play = vi
    .spyOn(audio, "play")
    .mockRejectedValueOnce(new DOMException("Activation required"))
    .mockResolvedValue(undefined);
  vi.spyOn(audio, "pause").mockImplementation(() => {});
  vi.spyOn(audio, "load").mockImplementation(() => {});
  const controller = createSpeechController(
    null,
    localSpeechFallback(() => audio),
  );
  controller.speak({ ...instruction, text: "unknown text" });
  expect(controller.getSnapshot().status).toBe("unavailable");
  expect(play).not.toHaveBeenCalled();
  controller.speak(instruction);
  await Promise.resolve();
  expect(controller.getSnapshot().status).toBe("error");
  expect(audio.getAttribute("src")).toBeNull();
  controller.repeat();
  expect(audio.getAttribute("src")).toMatch(/^\/assets\/speech\/\w{24}\.mp3$/);
  expect(audio.playbackRate).toBe(0.8);
  expect(controller.getSnapshot().status).toBe("starting");
  audio.dispatchEvent(new Event("playing"));
  expect(controller.getSnapshot().status).toBe("speaking");
  controller.cancel();
  audio.dispatchEvent(new Event("ended"));
  expect(audio.getAttribute("src")).toBeNull();
  expect(controller.getSnapshot().status).toBe("idle");
  controller.repeat();
  audio.dispatchEvent(new Event("error"));
  expect(controller.getSnapshot().status).toBe("error");
  controller.dispose();
});
