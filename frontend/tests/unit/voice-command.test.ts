import { expect, test, vi } from "vitest";
import {
  beginVoiceCommand,
  browserCommandProvider,
  matchesVoiceCommand,
} from "@/modules/voice_input";
import type { CommandProvider, CaptureEvents } from "@/modules/voice_input";

test("requires a complete unquoted non-question alias", () => {
  expect(matchesVoiceCommand("  Ho gaya. ", ["ho gaya"])).toBe(true);
  for (const phrase of [
    "I said done",
    '"done"',
    "Done?",
    "I haven’t done it",
  ]) {
    expect(matchesVoiceCommand(phrase, ["done"])).toBe(false);
  }
});

test("does not construct a browser provider that cannot process locally", () => {
  const Constructor = vi.fn();
  expect(browserCommandProvider({})).toBeNull();
  expect(browserCommandProvider({ SpeechRecognition: Constructor })).toBeNull();
  expect(Constructor).not.toHaveBeenCalled();
});

test("browser capture filters interim results and tears down handlers before abort", () => {
  let handlersAtAbort: unknown[] = [];
  const events = {
    start: vi.fn(),
    result: vi.fn(),
    end: vi.fn(),
    error: vi.fn(),
  };
  class SampleRecognition {
    static instances: SampleRecognition[] = [];
    private local = false;
    lang = "";
    continuous = true;
    interimResults = true;
    maxAlternatives = 0;
    onstart?: () => void;
    onend?: () => void;
    onerror?: (event: { error: string }) => void;
    onresult?: (event: {
      resultIndex: number;
      results: Array<{
        isFinal: boolean;
        0: { transcript: string; confidence: number };
      }>;
    }) => void;
    get processLocally() {
      return this.local;
    }
    set processLocally(value: boolean) {
      this.local = value;
    }
    constructor() {
      SampleRecognition.instances.push(this);
    }
    start = vi.fn();
    abort() {
      handlersAtAbort = [this.onstart, this.onresult, this.onerror, this.onend];
    }
  }
  const provider = browserCommandProvider({
    SpeechRecognition: SampleRecognition,
  });
  const release = provider?.start("ta-IN", events);
  const [capture] = SampleRecognition.instances;
  expect(capture).toMatchObject({
    lang: "ta-IN",
    processLocally: true,
    continuous: false,
    interimResults: false,
    maxAlternatives: 1,
  });
  const phrase = { transcript: "முடிச்சிட்டேன்", confidence: 0.91 };
  capture?.onstart?.();
  capture?.onresult?.({
    resultIndex: 0,
    results: [
      { isFinal: false, 0: phrase },
      { isFinal: true, 0: phrase },
    ],
  });
  capture?.onerror?.({ error: "not-allowed" });
  expect(events.start).toHaveBeenCalledOnce();
  expect(events.result).toHaveBeenCalledExactlyOnceWith(
    phrase.transcript,
    phrase.confidence,
  );
  expect(events.error).toHaveBeenCalledExactlyOnceWith("not-allowed");
  release?.();
  expect(handlersAtAbort).toEqual([null, null, null, null]);
});

test("publishes only one clear final after capture ends", () => {
  let events: CaptureEvents | undefined;
  const command = vi.fn();
  const provider: CommandProvider = {
    start(_language, next) {
      events = next;
      return vi.fn();
    },
  };
  beginVoiceCommand(provider, "en-IN", ["done"], command, vi.fn());
  events?.start();
  events?.result("Done.", 0.95);
  events?.result("Done.", 0.95);
  expect(command).not.toHaveBeenCalled();
  events?.end();
  events?.end();
  expect(command).toHaveBeenCalledExactlyOnceWith("Done.");
});

test.each([
  { results: [["Done.", 0.2]] },
  {
    results: [
      ["Done.", 0.95],
      ["Repeat.", 0.25],
    ],
  },
  {
    results: [
      ["Done.", 0.95],
      ["Repeat.", 0.95],
    ],
  },
] as const)(
  "rejects weak or conflicting final recognition %j",
  ({ results }) => {
    const command = vi.fn();
    const status = vi.fn();
    beginVoiceCommand(
      {
        start(_language, events) {
          events.start();
          for (const [text, confidence] of results)
            events.result(text, confidence);
          events.end();
          return vi.fn();
        },
      },
      "en-IN",
      ["done", "repeat"],
      command,
      status,
    );
    expect(command).not.toHaveBeenCalled();
    expect(status).toHaveBeenLastCalledWith("unclear");
  },
);

test("releases a synchronous recognizer before submitting the command", () => {
  const release = vi.fn();
  const command = vi.fn();
  beginVoiceCommand(
    {
      start(_language, events) {
        events.start();
        events.result("Done.", 0.95);
        events.end();
        return release;
      },
    },
    "en-IN",
    ["done"],
    command,
    vi.fn(),
  );
  expect(command).toHaveBeenCalledExactlyOnceWith("Done.");
  expect(release.mock.invocationCallOrder[0]).toBeLessThan(
    command.mock.invocationCallOrder[0],
  );
});

test("cancellation and timeout are terminal even after a final", () => {
  vi.useFakeTimers();
  try {
    let events: CaptureEvents | undefined;
    const command = vi.fn();
    const status = vi.fn();
    const provider: CommandProvider = {
      start(_language, next) {
        events = next;
        return vi.fn();
      },
    };
    const abort = beginVoiceCommand(
      provider,
      "en-IN",
      ["done"],
      command,
      status,
    );
    abort();
    events?.result("Done.", 0.95);
    events?.end();
    beginVoiceCommand(provider, "en-IN", ["done"], command, status);
    events?.result("Done.", 0.95);
    vi.advanceTimersByTime(15000);
    events?.end();
    expect(command).not.toHaveBeenCalled();
    expect(status).toHaveBeenLastCalledWith("unavailable");
  } finally {
    vi.useRealTimers();
  }
});
