import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import { expect, test, vi } from "vitest";

import { AppRoutes } from "@/app/router";

function renderFoundation() {
  return render(
    <QueryClientProvider client={new QueryClient()}>
      <MemoryRouter initialEntries={["/technical"]}>
        <AppRoutes />
      </MemoryRouter>
    </QueryClientProvider>,
  );
}

test("shows the foundation stage and a successful live health response", async () => {
  const fetch = vi.fn().mockResolvedValue(Response.json({ status: "ok" }));
  vi.stubGlobal("fetch", fetch);
  renderFoundation();

  expect(screen.getByRole("main", { name: "Vazhi" }).tagName).toBe("MAIN");
  expect(
    screen.getByRole("heading", { name: "Vazhi", level: 1 }).textContent,
  ).toBe("Vazhi");
  expect(
    screen.getByRole("heading", { name: /Iteration 0.*Project Foundation/ })
      .tagName,
  ).toBe("H2");
  expect(screen.getByRole("status").textContent).toContain(
    "Checking connection",
  );
  expect(await screen.findByText("Connected")).toBe(screen.getByRole("status"));
  expect(fetch).toHaveBeenCalledWith("/api/v1/health", expect.anything());
});

test("reports a network failure and lets the user retry", async () => {
  vi.stubGlobal(
    "fetch",
    vi
      .fn()
      .mockRejectedValueOnce(new TypeError("offline"))
      .mockResolvedValueOnce(Response.json({ status: "ok" })),
  );
  const user = userEvent.setup();
  renderFoundation();

  expect(await screen.findByText("Unavailable")).toBe(
    screen.getByRole("status"),
  );
  await user.click(screen.getByRole("button", { name: "Check connection" }));
  expect(await screen.findByText("Connected")).toBe(screen.getByRole("status"));
});

test.each([
  ["an HTTP error", () => Response.json({ status: "ok" }, { status: 503 })],
  ["an invalid schema", () => Response.json({ status: "ready" })],
  ["an HTML fallback", () => new Response("<html></html>")],
])("does not treat %s as a healthy backend", async (_description, response) => {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue(response()));
  renderFoundation();
  expect(await screen.findByText("Unavailable")).toBe(
    screen.getByRole("status"),
  );
});
