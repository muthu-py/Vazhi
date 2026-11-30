import { expect, test } from "@playwright/test";

test("a foreground recognized command advances the real workflow once", async ({
  page,
}) => {
  await page.addInitScript(() => {
    class TestRecognizer {
      get processLocally() {
        return true;
      }
      set processLocally(value: boolean) {
        if (!value) throw new Error("local required");
      }
      onstart?: () => void;
      onresult?: (event: unknown) => void;
      onend?: () => void;
      start() {
        queueMicrotask(() => {
          this.onstart?.();
          const result = {
            isFinal: true,
            0: { transcript: "Done.", confidence: 0.97 },
          };
          this.onresult?.({ resultIndex: 0, results: [result, result] });
          this.onend?.();
        });
      }
      abort() {}
    }
    Object.defineProperty(window, "SpeechRecognition", {
      value: TestRecognizer,
      configurable: true,
    });
  });
  await page.goto("/assistant");
  await page.getByRole("button", { name: "Start guidance" }).click();
  await page.getByRole("textbox", { name: "Your request" }).fill("send email");
  await page.getByRole("button", { name: "Send request" }).click();
  await expect(page.getByText("Open Gmail.", { exact: true })).toBeVisible();
  const progress = page.getByRole("progressbar", { name: "Task progress" });
  await expect(progress).toHaveAttribute("max", "8");
  await expect(progress).toHaveAttribute("value", "0");
  await expect(page.getByText("0%", { exact: true })).toBeVisible();
  let observed = 0;
  page.on("request", (request) => {
    if (request.method() === "POST" && request.url().endsWith("/interactions"))
      observed += 1;
  });
  const result = page.waitForResponse(
    (response) =>
      response.url().endsWith("/interactions") &&
      response.request().method() === "POST",
  );
  await page.getByRole("link", { name: "Speak a command" }).click();
  await expect(page).toHaveURL(/\/recording$/);
  await page.getByRole("button", { name: "Speak a command" }).click();
  const body = await (await result).json();
  expect(body.session.state_version).toBe(2);
  expect(body.session.task.current_step_id).toBe("compose_email");
  expect(body.session.task.verification.provenance).toBe("user_reported");
  expect(observed).toBe(1);
  await expect(progress).toHaveAttribute("value", "1");
  await expect(page.getByText("12%", { exact: true })).toBeVisible();
});

test("permission refusal retains the step and leaves explicit typed fallback", async ({
  page,
}) => {
  await page.addInitScript(() => {
    class DeniedRecognizer {
      get processLocally() {
        return true;
      }
      set processLocally(_value: boolean) {}
      onerror?: (event: { error: string }) => void;
      start() {
        queueMicrotask(() => this.onerror?.({ error: "not-allowed" }));
      }
      abort() {}
    }
    Object.defineProperty(window, "SpeechRecognition", {
      value: DeniedRecognizer,
      configurable: true,
    });
  });
  await page.goto("/");
  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  await page.getByRole("link", { name: "Speak a command" }).click();
  await page.getByRole("button", { name: "Speak a command" }).click();
  await expect(page.getByText(/Microphone access was denied/)).toBeVisible();
  await page.getByRole("link", { name: "Return to your task" }).click();
  await expect(page.getByRole("progressbar")).toHaveAttribute("value", "0");
  await page.getByRole("link", { name: "Speak a command" }).click();
  await page.getByRole("textbox").fill("Done");
  await page.getByRole("button", { name: "Send request" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  await expect(page.getByRole("progressbar")).toHaveAttribute("value", "1");
});
