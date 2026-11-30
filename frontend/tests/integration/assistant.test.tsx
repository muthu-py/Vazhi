import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import { expect, test, vi } from "vitest";
import { AppRoutes } from "@/app/router";

test("starts an assistant session, focuses the review field and never auto-submits", async () => {
  const session = {
    session_id: "session-test",
    state_version: 0,
    created_at: "2026-11-30T00:00:00Z",
    idle_timeout_seconds: 1800,
    preferences: {
      language: "en-IN",
      speech_speed: 1,
      text_size_px: 22,
      high_contrast: false,
    },
    task: null,
    pending_question: null,
    feedback: null,
  };
  const transport = vi
    .fn()
    .mockResolvedValueOnce(
      Response.json({ session, access_token: "synthetic" }),
    )
    .mockImplementationOnce((_url, options) => {
      const body = JSON.parse(options.body);
      return Promise.resolve(
        Response.json({
          interaction_id: body.interaction_id,
          session: {
            ...session,
            state_version: 1,
            feedback: {
              text: "Which place would you like to travel to?",
              language: "en-IN",
            },
          },
        }),
      );
    });
  vi.stubGlobal("fetch", transport);
  const user = userEvent.setup();
  render(
    <QueryClientProvider client={new QueryClient()}>
      <MemoryRouter>
        <AppRoutes />
      </MemoryRouter>
    </QueryClientProvider>,
  );
  await user.click(
    await screen.findByRole("button", { name: "Start guidance" }),
  );
  expect(document.activeElement).toBe(
    await screen.findByRole("heading", { name: "Current guidance" }),
  );
  await user.click(
    await screen.findByRole("button", { name: "Speak or type" }),
  );
  const text = screen.getByRole("textbox", { name: "Your request" });
  expect(document.activeElement).toBe(text);
  await user.type(text, "bus route");
  expect(transport).toHaveBeenCalledTimes(1);
  await user.click(screen.getByRole("button", { name: "Send request" }));
  expect(
    await screen.findByText("Which place would you like to travel to?"),
  ).toBeDefined();
  expect(screen.getByText("bus route")).toBeDefined();
  transport.mockRejectedValueOnce(new TypeError("offline"));
  await user.type(text, "Pune");
  await user.click(screen.getByRole("button", { name: "Send request" }));
  await screen.findByRole("button", { name: "Retry request" });
  transport.mockResolvedValueOnce(
    Response.json({ ...session, state_version: 2 }),
  );
  await user.click(screen.getByRole("button", { name: "Refresh guidance" }));
  await screen.findByRole("button", { name: "Retry request" });
  await user.click(screen.getByRole("button", { name: "End session" }));
  expect(document.activeElement).toBe(
    screen.getByRole("button", { name: "Keep going" }),
  );
});
