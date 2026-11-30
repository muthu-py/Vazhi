/**
 * Tests for continuousBrowserCommandProvider and useContinuousCapture.
 */

import { act, renderHook } from "@testing-library/react";
import { beforeEach, expect, test, vi } from "vitest";
import { continuousBrowserCommandProvider } from "@/modules/voice_input";
import { useContinuousCapture } from "@/modules/voice_input/use-continuous-capture";
import type { CaptureEvents } from "@/modules/voice_input";

// ─── Shared SpeechRecognition mock ───────────────────────────────────────────

class MockRecognition {
  static instances: MockRecognition[] = [];
  lang = "";
  continuous = false;
  interimResults = true;
  maxAlternatives = 0;
  onstart: (() => void) | null = null;
  onend: (() => void) | null = null;
  onerror: ((e: { error?: string }) => void) | null = null;
  onresult:
    | ((e: {
        resultIndex: number;
        results: ArrayLike<{
          isFinal: boolean;
          0?: { transcript: string; confidence: number };
        }>;
      }) => void)
    | null = null;
  start = vi.fn();
  abort = vi.fn(() => {
    // simulate the browser firing end after abort
    this.onend?.();
  });
  constructor() {
    MockRecognition.instances.push(this);
  }
}

function latestRecognition() {
  return MockRecognition.instances[MockRecognition.instances.length - 1];
}

beforeEach(() => {
  MockRecognition.instances = [];
  vi.clearAllMocks();
});

// ─── continuousBrowserCommandProvider ────────────────────────────────────────

test("returns null when SpeechRecognition is unavailable", () => {
  expect(continuousBrowserCommandProvider({})).toBeNull();
});

test("does not require processLocally — returns provider when only SpeechRecognition exists", () => {
  const provider = continuousBrowserCommandProvider({
    SpeechRecognition: MockRecognition,
  });
  expect(provider).not.toBeNull();
});

test("sets continuous:true and interimResults:false", () => {
  const provider = continuousBrowserCommandProvider({
    SpeechRecognition: MockRecognition,
  });
  const events: CaptureEvents = {
    start: vi.fn(),
    result: vi.fn(),
    end: vi.fn(),
    error: vi.fn(),
  };
  provider!.start("en-IN", events);
  const rec = latestRecognition();
  expect(rec.continuous).toBe(true);
  expect(rec.interimResults).toBe(false);
  expect(rec.lang).toBe("en-IN");
});

test("forwards final results and skips non-final", () => {
  const provider = continuousBrowserCommandProvider({
    SpeechRecognition: MockRecognition,
  });
  const events: CaptureEvents = {
    start: vi.fn(),
    result: vi.fn(),
    end: vi.fn(),
    error: vi.fn(),
  };
  provider!.start("en-IN", events);
  const rec = latestRecognition();
  rec.onresult?.({
    resultIndex: 0,
    results: [
      { isFinal: false, 0: { transcript: "done", confidence: 0.95 } },
      { isFinal: true, 0: { transcript: "done", confidence: 0.95 } },
    ],
  });
  expect(events.result).toHaveBeenCalledExactlyOnceWith("done", 0.95);
});

test("release aborts and clears handlers", () => {
  const provider = continuousBrowserCommandProvider({
    SpeechRecognition: MockRecognition,
  });
  const events: CaptureEvents = {
    start: vi.fn(),
    result: vi.fn(),
    end: vi.fn(),
    error: vi.fn(),
  };
  const release = provider!.start("en-IN", events);
  const rec = latestRecognition();
  release();
  expect(rec.abort).toHaveBeenCalledOnce();
  expect(rec.onstart).toBeNull();
  expect(rec.onend).toBeNull();
  expect(rec.onerror).toBeNull();
  expect(rec.onresult).toBeNull();
});

// ─── useContinuousCapture ────────────────────────────────────────────────────

function makeSession(overrides: Record<string, unknown> = {}) {
  return {
    session_id: "s1",
    state_version: 1,
    preferences: {
      language: "en-IN",
      speech_speed: 1,
      text_size_px: 22,
      high_contrast: false,
    },
    task: {
      task_id: "t1",
      workflow_id: "gmail.send_email",
      state: "active",
      current_step_id: "step1",
      voice_commands: ["done", "i did this"],
      instruction: null,
      dictation_cues: [],
      available_actions: [],
      recovery_trigger_ids: [],
      expected_response_id: "resp1",
      progress: { current_step: 1, total_steps: 3, completed_steps: 0 },
      confirmation_prompt: null,
      verification: null,
    },
    feedback: null,
    ...overrides,
  } as unknown as import("@/modules/interaction").Session;
}

function makeInteraction() {
  return {
    submitVoice: vi.fn(() => true),
    interrupt: vi.fn(),
    subscribe: vi.fn(() => () => {}),
    getSnapshot: vi.fn(),
  } as unknown as import("@/modules/interaction").Interaction;
}

test("available is false when SpeechRecognition is absent", () => {
  // No mock installed on window in this test.
  const session = makeSession();
  const interaction = makeInteraction();
  const { result } = renderHook(() =>
    useContinuousCapture({ session, interaction, enabled: true }),
  );
  expect(result.current.available).toBe(false);
  expect(result.current.status).toBe("idle");
});

test("stays idle when enabled is false", () => {
  const host = { SpeechRecognition: MockRecognition };
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const { result } = renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: false }),
    );
    expect(result.current.status).toBe("idle");
    expect(MockRecognition.instances).toHaveLength(0);
  } finally {
    vi.unstubAllGlobals();
    // suppress unused warning
    void host;
  }
});

test("transitions to starting then listening when enabled", async () => {
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const { result } = renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: true }),
    );
    expect(result.current.available).toBe(true);
    // After mount the hook calls start() synchronously.
    expect(MockRecognition.instances).toHaveLength(1);
    const rec = latestRecognition();
    await act(async () => {
      rec.onstart?.();
    });
    expect(result.current.status).toBe("listening");
  } finally {
    vi.unstubAllGlobals();
  }
});

test("calls interaction.submitVoice when a matching command is recognised", async () => {
  vi.useFakeTimers();
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const onCommand = vi.fn();
    renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: true, onCommand }),
    );
    const rec = latestRecognition();
    await act(async () => {
      rec.onresult?.({
        resultIndex: 0,
        results: [
          { isFinal: true, 0: { transcript: "done", confidence: 0.95 } },
        ],
      });
    });
    expect(interaction.interrupt).toHaveBeenCalled();
    expect(interaction.submitVoice).toHaveBeenCalledWith("done", session);
    expect(onCommand).toHaveBeenCalledWith("done");
  } finally {
    vi.useRealTimers();
    vi.unstubAllGlobals();
  }
});

test("ignores low-confidence results", async () => {
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: true }),
    );
    const rec = latestRecognition();
    await act(async () => {
      rec.onresult?.({
        resultIndex: 0,
        results: [
          { isFinal: true, 0: { transcript: "done", confidence: 0.4 } },
        ],
      });
    });
    expect(interaction.submitVoice).not.toHaveBeenCalled();
  } finally {
    vi.unstubAllGlobals();
  }
});

test("accepts confidence === 0 (omitted by browser) and records lastHeard", async () => {
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const { result } = renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: true }),
    );
    const rec = latestRecognition();
    await act(async () => {
      rec.onresult?.({
        resultIndex: 0,
        results: [{ isFinal: true, 0: { transcript: "done", confidence: 0 } }],
      });
    });
    expect(result.current.lastHeard).toBe("done");
    expect(interaction.submitVoice).toHaveBeenCalledWith("done", session);
  } finally {
    vi.unstubAllGlobals();
  }
});

test("stops as unavailable after 3 consecutive network errors", async () => {
  vi.useFakeTimers();
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const { result } = renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: true }),
    );
    for (let i = 0; i < 3; i += 1) {
      const rec = latestRecognition();
      await act(async () => {
        rec.onerror?.({ error: "network" });
      });
      if (i < 2) {
        await act(async () => {
          vi.advanceTimersByTime(350);
        });
      }
    }
    expect(result.current.status).toBe("unavailable");
    expect(result.current.lastError).toBe("network");
  } finally {
    vi.useRealTimers();
    vi.unstubAllGlobals();
  }
});

test("transitions to denied on not-allowed error and does not restart", async () => {
  vi.useFakeTimers();
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const { result } = renderHook(() =>
      useContinuousCapture({ session, interaction, enabled: true }),
    );
    const rec = latestRecognition();
    await act(async () => {
      rec.onerror?.({ error: "not-allowed" });
    });
    expect(result.current.status).toBe("denied");
    // No restart should have been queued.
    await act(async () => {
      vi.advanceTimersByTime(1000);
    });
    expect(MockRecognition.instances).toHaveLength(1); // no new instance
  } finally {
    vi.useRealTimers();
    vi.unstubAllGlobals();
  }
});

test("returns to idle and aborts recognition when disabled", async () => {
  vi.stubGlobal("SpeechRecognition", MockRecognition);
  try {
    const session = makeSession();
    const interaction = makeInteraction();
    const { result, rerender } = renderHook(
      ({ enabled }: { enabled: boolean }) =>
        useContinuousCapture({ session, interaction, enabled }),
      { initialProps: { enabled: true } },
    );
    const rec = latestRecognition();
    await act(async () => {
      rec.onstart?.();
    });
    expect(result.current.status).toBe("listening");

    await act(async () => {
      rerender({ enabled: false });
    });
    expect(rec.abort).toHaveBeenCalled();
    expect(result.current.status).toBe("idle");
  } finally {
    vi.unstubAllGlobals();
  }
});
