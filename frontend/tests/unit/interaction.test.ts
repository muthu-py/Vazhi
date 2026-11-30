import { QueryClient } from "@tanstack/react-query";
import { expect, test, vi } from "vitest";
import { createSessionClient } from "@/infrastructure/api/session";
import { createInteraction } from "@/modules/interaction";

const preferences = {
  language: "en-IN",
  speech_speed: 1,
  text_size_px: 22,
  high_contrast: false,
};
const snapshot = {
  session_id: "synthetic-test-session",
  state_version: 0,
  created_at: "2026-11-30T00:00:00Z",
  idle_timeout_seconds: 1800,
  preferences,
  task: null,
  pending_question: null,
  feedback: null,
};

function response(version: number) {
  return Response.json({
    interaction_id: "same-id",
    interaction_type: "unsupported",
    route: "unsupported",
    session: { ...snapshot, state_version: version },
  });
}

function fixture() {
  const fetch = vi.fn<typeof globalThis.fetch>();
  const cancel = vi.fn();
  const speak = vi.fn();
  const coordinator = createInteraction(
    new QueryClient(),
    createSessionClient(fetch),
    { speak, cancel },
    () => "same-id",
  );
  fetch.mockResolvedValueOnce(
    Response.json({ access_token: "opaque-test-value", session: snapshot }),
  );
  return { fetch, cancel, speak, coordinator };
}

test("keeps the exact unknown-delivery request and never rolls back a newer projection", async () => {
  const { fetch, coordinator } = fixture();
  await coordinator.open();
  fetch.mockRejectedValueOnce(new TypeError("offline"));
  expect(coordinator.submit("send email")).toBe(true);
  expect(coordinator.submit("public transport")).toBe(false);
  await vi.waitFor(() =>
    expect(coordinator.getSnapshot().issue).toBe("network"),
  );
  expect(coordinator.submit("a different request")).toBe(false);
  const originalBody = fetch.mock.calls[1][1]?.body;
  fetch.mockResolvedValueOnce(Response.json({ ...snapshot, state_version: 4 }));
  await coordinator.refresh();
  fetch.mockResolvedValueOnce(response(1));
  await coordinator.retry();
  expect(fetch.mock.calls[3][1]?.body).toBe(originalBody);
  expect(coordinator.getSnapshot().session?.state_version).toBe(4);
});

test("refreshes stale context, drops expired credentials and rejects malformed successful data", async () => {
  const { fetch, coordinator, cancel } = fixture();
  await coordinator.open();
  fetch.mockResolvedValueOnce(
    Response.json({ code: "stale_state", message: "stale" }, { status: 409 }),
  );
  fetch.mockResolvedValueOnce(Response.json({ ...snapshot, state_version: 3 }));
  coordinator.submit("send email");
  await vi.waitFor(() =>
    expect(coordinator.getSnapshot().session?.state_version).toBe(3),
  );
  expect(coordinator.getSnapshot().canRetry).toBe(false);
  fetch.mockResolvedValueOnce(Response.json({ state_version: 4 }));
  await coordinator.refresh();
  expect(coordinator.getSnapshot().issue).toBe("invalid_response");
  fetch.mockResolvedValueOnce(
    Response.json({ code: "session_unavailable" }, { status: 404 }),
  );
  await coordinator.refresh();
  expect(coordinator.getSnapshot()).toMatchObject({
    session: null,
    issue: "session_unavailable",
  });
  expect(cancel).toHaveBeenCalled();
});

test("rejects malformed DELETE success and projections with unexpected fields", async () => {
  const { fetch, coordinator } = fixture();
  await coordinator.open();
  fetch.mockResolvedValueOnce(Response.json(null));
  await coordinator.terminate();
  expect(coordinator.getSnapshot()).toMatchObject({
    issue: "invalid_response",
    session: snapshot,
  });
  fetch.mockResolvedValueOnce(
    Response.json({
      ...snapshot,
      state_version: 2,
      access_token: "unexpected",
    }),
  );
  await coordinator.refresh();
  expect(coordinator.getSnapshot()).toMatchObject({
    issue: "invalid_response",
    session: snapshot,
  });
  fetch.mockResolvedValueOnce(new Response(null, { status: 204 }));
  await coordinator.terminate();
  expect(coordinator.getSnapshot().session).toBeNull();
});

test("discards an old session response even after a new session reaches the same version", async () => {
  const { fetch, coordinator } = fixture();
  await coordinator.open();
  let respond: (data: Response) => void = () => {};
  fetch.mockImplementationOnce(
    () =>
      new Promise((resolve) => {
        respond = resolve;
      }),
  );
  coordinator.submit("send email");
  coordinator.dispose();
  fetch.mockResolvedValueOnce(
    Response.json({
      access_token: "opaque-second-test-value",
      session: { ...snapshot, session_id: "second-session" },
    }),
  );
  await coordinator.open();
  respond(response(1));
  await Promise.resolve();
  expect(coordinator.getSnapshot().session?.session_id).toBe("second-session");
});

test("copies preference mutation values for retry and pins active projections to the coordinator", async () => {
  const fetch = vi.fn<typeof globalThis.fetch>();
  const cache = new QueryClient({ defaultOptions: { queries: { gcTime: 0 } } });
  const coordinator = createInteraction(
    cache,
    createSessionClient(fetch),
    { speak: vi.fn(), cancel: vi.fn() },
    () => "same-id",
  );
  fetch.mockResolvedValueOnce(
    Response.json({ access_token: "opaque-test-value", session: snapshot }),
  );
  await coordinator.open();
  const settings = {
    ...coordinator.getSnapshot().session!.preferences,
    speech_speed: 0.8,
  };
  fetch.mockRejectedValueOnce(new TypeError("offline"));
  expect(coordinator.changePreferences(settings)).toBe(true);
  settings.speech_speed = 1.2;
  await vi.waitFor(() => expect(coordinator.getSnapshot().canRetry).toBe(true));
  fetch.mockResolvedValueOnce(
    Response.json({
      state_version: 1,
      preferences: { ...snapshot.preferences, speech_speed: 0.8 },
    }),
  );
  await coordinator.retry();
  expect(fetch.mock.calls[2][1]?.body).toBe(fetch.mock.calls[1][1]?.body);
  expect(coordinator.getSnapshot().session?.preferences.speech_speed).toBe(0.8);
  coordinator.dispose();
  expect(cache.getQueryData(["vazhi", "session"])).toBeUndefined();
});
