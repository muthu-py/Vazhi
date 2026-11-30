import { expect, test } from "@playwright/test";

test("completes a workflow through the floating guidance window", async ({ page }) => {
  await page.context().route("https://mail.google.com/**", (route) => route.abort());
  await page.goto("/");
  test.skip(
    !(await page.evaluate(() => "documentPictureInPicture" in window)),
    "Document PiP is unavailable in this browser mode",
  );

  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);

  const externalRequest = page.context().waitForEvent(
    "request",
    (request) => request.url().startsWith("https://mail.google.com/"),
  );
  await page.getByRole("button", { name: "Open Gmail with guidance" }).click();
  expect((await externalRequest).url()).toContain("mail.google.com");
  await expect.poll(() => page.evaluate(() => {
    const pip = (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window;
    return pip?.document.body.innerText ?? "";
  })).toContain("Step 1 of 8");

  const clickPip = async (label: string) => {
    await page.evaluate((text) => {
      const pip = (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window;
      const button = [...(pip?.document.querySelectorAll("button") ?? [])].find((item) => item.textContent?.trim() === text);
      if (!button || button.disabled) throw new Error(`PiP button unavailable: ${text}`);
      button.click();
    }, label);
  };
  await clickPip("Next");
  await expect.poll(() => page.evaluate(() => (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window?.document.body.innerText ?? "")).toContain("Step 2 of 8");
  await clickPip("Back");
  await expect.poll(() => page.evaluate(() => (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window?.document.body.innerText ?? "")).toContain("Step 1 of 8");

  const steps = [
    "Step 1 of 8",
    "Step 2 of 8",
    "Step 3 of 8",
    "Step 4 of 8",
    "Step 5 of 8",
    "Step 6 of 8",
    "Step 7 of 8",
    "Step 8 of 8",
  ];
  for (let index = 0; index < steps.length; index += 1) {
    await expect.poll(() => page.evaluate(() => {
      const pip = (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window;
      return pip?.document.body.innerText ?? "";
    })).toContain(steps[index]);
    const response = page.waitForResponse(
      (candidate) => candidate.url().endsWith("/interactions") && candidate.request().method() === "POST",
    );
    await clickPip(index === steps.length - 1 ? "Done" : "Next");
    expect((await response).status()).toBe(200);
  }
  await expect(page).toHaveURL(/\/success$/);
  await expect.poll(() => page.evaluate(() => {
    const pip = (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window;
    return pip?.document.body.innerText ?? "closed";
  }), { timeout: 2_000 }).toBe("closed");
});
