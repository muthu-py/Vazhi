import { QueryClient } from "@tanstack/react-query";
import { expect, test, vi } from "vitest";
import { createSessionClient } from "@/infrastructure/api/session";
import { createInteraction } from "@/modules/interaction";

const base = process.env.VAZHI_SESSION_TEST_URL;

test.skipIf(!base)(
  "runs the frontend coordinator against the real Session API",
  async () => {
    const speak = vi.fn();
    const cancel = vi.fn();
    const coordinator = createInteraction(
      new QueryClient(),
      createSessionClient(fetch, base),
      { speak, cancel },
    );
    const state = coordinator.getSnapshot;
    await coordinator.open();
    try {
      expect(state().session?.state_version).toBe(0);
      const prefs = state().session?.preferences;
      if (!prefs) throw new Error("Session unavailable");
      expect(
        coordinator.changePreferences({ ...prefs, speech_speed: 0.8 }),
      ).toBe(true);
      await vi.waitFor(() =>
        expect(state().session?.preferences.speech_speed).toBe(0.8),
      );
      expect(coordinator.submit("bus route")).toBe(true);
      await vi.waitFor(() =>
        expect(state().session?.pending_question?.kind).toBe("goal_parameter"),
      );
      expect(coordinator.submit("Pune")).toBe(true);
      await vi.waitFor(() =>
        expect(state().session?.task?.current_step_id).toBe("open_maps"),
      );
      expect(speak).toHaveBeenCalledWith(
        expect.objectContaining({ rate: 0.8, language: "en-IN" }),
      );
      expect(coordinator.submit("yes")).toBe(true);
      await vi.waitFor(() =>
        expect(state().session?.task?.current_step_id).toBe(
          "search_destination",
        ),
      );
      expect(state().session?.task?.verification?.provenance).toBe(
        "user_reported",
      );
      await coordinator.refresh();
      expect(state().session?.preferences.speech_speed).toBe(0.8);
    } finally {
      await coordinator.terminate();
      coordinator.dispose();
    }
    expect(state().session).toBeNull();
    expect(cancel).toHaveBeenCalled();
  },
);
