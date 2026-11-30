import { expect, it, vi } from "vitest";
import { openGuidanceWindows } from "@/modules/presentation/pages/picture-in-picture";

it("requests floating guidance and opens the destination in the same turn", async () => {
  const events: string[] = [];
  const pip = {} as Window;
  const requestWindow = vi.fn(() => {
    events.push("pip");
    return Promise.resolve(pip);
  });
  const open = vi.fn(() => {
    events.push("site");
    return { opener: {} } as Window;
  });
  const result = openGuidanceWindows(
    "https://mail.google.com/",
    requestWindow,
    open,
  );
  expect(events).toEqual(["pip", "site"]);
  expect(await result.pip).toBe(pip);
  expect(result.blocked).toBe(false);
});

it("still opens the site when floating guidance is unavailable", () => {
  const open = vi.fn(() => null);
  const result = openGuidanceWindows(
    "https://www.google.com/maps",
    undefined,
    open,
  );
  expect(open).toHaveBeenCalled();
  expect(result.pip).toBeNull();
  expect(result.blocked).toBe(true);
});
