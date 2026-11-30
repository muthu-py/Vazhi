import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";
import { join } from "node:path";
import type { Page } from "@playwright/test";

async function capture(page: Page, name: string) {
  const directory = process.env.VAZHI_PRODUCT_SCREENSHOTS;
  if (!directory) return;
  for (const width of [1280, 390]) {
    await page.setViewportSize({ width, height: 900 });
    await page.screenshot({
      path: join(directory, `${name}-${width}.png`),
      fullPage: true,
    });
  }
  await page.setViewportSize({ width: 1280, height: 900 });
}

test("navigates all seven pages using a single real session", async ({
  page,
}) => {
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: "Technology that guides you." }),
  ).toBeVisible();
  await capture(page, "home");
  await page.getByRole("link", { name: "Get started" }).click();
  await expect(page).toHaveURL(/\/assistant$/);
  await capture(page, "assistant");
  await page.getByRole("link", { name: "Speak or type" }).click();
  await expect(page).toHaveURL(/\/recording$/);
  await expect(page.getByRole("textbox")).toBeVisible();
  await capture(page, "recording");
  await page.getByRole("link", { name: "Welcome", exact: true }).click();
  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  expect(await page.evaluate(() => history.state?.usr ?? null)).toBeNull();
  const progress = page.getByRole("progressbar", { name: "Task progress" });
  await expect(progress).toHaveAttribute("value", "0");
  await capture(page, "guidance");
  await page.getByRole("link", { name: "Speak a command" }).click();
  await expect(
    page.getByRole("button", { name: "Speak a command" }),
  ).toBeVisible();
  await capture(page, "recording-command");
  await page.getByRole("link", { name: "Return to your task" }).click();
  await page.getByRole("link", { name: "Settings" }).click();
  await expect(page).toHaveURL(/\/settings$/);
  const textSize = page.getByRole("combobox", { name: "Guidance text size" });
  await textSize.selectOption("30");
  await expect(textSize).toHaveValue("30");
  await capture(page, "settings");
  await page.goBack();
  await expect(page).toHaveURL(/\/guidance$/);
  await expect(page.getByText("Open Gmail.", { exact: true })).toHaveCSS(
    "font-size",
    "30px",
  );
  await expect(progress).toHaveAttribute("value", "0");
  for (let step = 1; step <= 7; step += 1) {
    await page.getByRole("button", { name: "I did this" }).click();
    await expect(progress).toHaveAttribute("value", String(step));
  }
  await expect(page).toHaveURL(/\/completion$/);
  await expect(
    page.getByRole("heading", { name: "Have you completed the task?" }),
  ).toBeVisible();
  await expect(page.getByText("87%", { exact: true })).toBeVisible();
  await capture(page, "completion");
  await page.getByRole("button", { name: "I did this" }).click();
  await expect(page).toHaveURL(/\/success$/);
  await expect(page.getByText("100%", { exact: true })).toBeVisible();
  await capture(page, "success");
  await page.setViewportSize({ width: 320, height: 780 });
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
  const axe = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(axe.violations).toEqual([]);
  await page.getByRole("link", { name: "Do another task" }).click();
  await expect(page).toHaveURL(/\/assistant$/);
  await page.getByRole("button", { name: "Get help with directions" }).click();
  await expect(page.getByText(/place would you like to travel/i)).toBeVisible();
  await page.getByRole("textbox").fill("Pune");
  await page.getByRole("button", { name: "Send request" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  await expect(progress).toHaveAttribute("max", "6");
  await page.reload();
  await expect(page).toHaveURL(/\/assistant$/);
  await expect(
    page.getByRole("button", { name: "Start guidance" }),
  ).toBeVisible();
});

test("recovers safely from direct task routes and unknown paths", async ({
  page,
}) => {
  for (const route of ["/guidance", "/completion", "/success"]) {
    await page.goto(route);
    await expect(page).toHaveURL(/\/assistant$/);
    await expect(
      page.getByRole("heading", { name: "Let’s do this together." }),
    ).toBeVisible();
  }
  await page.goto("/outside-vazhi");
  await expect(page).toHaveURL(/\/$/);
  await expect(
    page.getByRole("heading", { name: "Technology that guides you." }),
  ).toBeVisible();
});

test("repeats and simplifies without advancement, then cancels and ends the session", async ({
  page,
}) => {
  await page.goto("/");
  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  const progress = page.getByRole("progressbar");
  for (const action of ["Repeat", "Simplify"]) {
    const response = page.waitForResponse(
      (candidate) =>
        candidate.url().endsWith("/interactions") &&
        candidate.request().method() === "POST",
    );
    await page.getByRole("button", { name: action, exact: true }).click();
    expect((await (await response).json()).session.task.current_step_id).toBe(
      "open_gmail",
    );
    await expect(progress).toHaveAttribute("value", "0");
  }
  await page.getByRole("button", { name: "Cancel task" }).click();
  const keep = page.getByRole("button", { name: "Keep going" });
  await expect(keep).toBeFocused();
  await keep.click();
  await expect(page).toHaveURL(/\/guidance$/);
  await page.getByRole("button", { name: "Cancel task" }).click();
  await page.getByRole("button", { name: "Cancel task" }).click();
  await expect(page).toHaveURL(/\/assistant$/);
  await expect(page.getByText("Cancelled", { exact: true })).toBeVisible();
  await expect(page.getByText("Your last response")).toBeVisible();
  await page.getByRole("button", { name: "End session" }).click();
  const ended = page.waitForResponse(
    (response) =>
      response.request().method() === "DELETE" &&
      new URL(response.url()).pathname.startsWith("/api/v1/sessions/"),
  );
  await page.getByRole("button", { name: "End session" }).click();
  expect((await ended).status()).toBe(204);
  await expect(
    page.getByRole("button", { name: "Start guidance" }),
  ).toBeVisible();
  await expect(page.getByText("Your last response")).toHaveCount(0);
});

test("leaving Recording aborts capture and ignores a late final result", async ({
  page,
}) => {
  await page.addInitScript(() => {
    class PendingRecognizer {
      get processLocally() {
        return true;
      }
      set processLocally(_value: boolean) {}
      onstart?: () => void;
      onresult?: (event: unknown) => void;
      onend?: () => void;
      start() {
        const result = this.onresult;
        const end = this.onend;
        window.addEventListener(
          "vazhi-test-late-command",
          () => {
            result?.({
              resultIndex: 0,
              results: [
                { isFinal: true, 0: { transcript: "Done", confidence: 0.99 } },
              ],
            });
            end?.();
          },
          { once: true },
        );
        queueMicrotask(() => this.onstart?.());
      }
      abort() {
        document.documentElement.dataset.aborted = "true";
      }
    }
    Object.defineProperty(window, "SpeechRecognition", {
      value: PendingRecognizer,
      configurable: true,
    });
  });
  await page.goto("/");
  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  await page.getByRole("link", { name: "Speak a command" }).click();
  await page.getByRole("button", { name: "Speak a command" }).click();
  await expect(page.getByText("Listening for one command…")).toBeVisible();
  await page.getByRole("link", { name: "Settings" }).click();
  await expect(page.locator("html")).toHaveAttribute("data-aborted", "true");
  await page.evaluate(() =>
    window.dispatchEvent(new Event("vazhi-test-late-command")),
  );
  await page.getByRole("link", { name: "Return to your task" }).click();
  await expect(page.getByRole("progressbar")).toHaveAttribute("value", "0");
});

test("a lost session clears response and returns the guarded page to Assistant", async ({
  page,
}) => {
  await page.goto("/");
  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  await expect(page.getByText("Your last response")).toBeVisible();
  await page.route("**/api/v1/sessions/*/interactions", async (route) => {
    await route.fulfill({ status: 404, json: { code: "session_unavailable" } });
  });
  await page.getByRole("button", { name: "I did this" }).click();
  await expect(page).toHaveURL(/\/assistant$/);
  await expect(page.getByRole("alert")).toContainText("This session ended.");
  await expect(page.getByText("Your last response")).toHaveCount(0);
  await expect(
    page.getByRole("button", { name: "Start guidance" }),
  ).toBeVisible();
});
