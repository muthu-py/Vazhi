import { expect, test } from "@playwright/test";

test("PiP survives switching to another browser window and closes on return", async ({ page, browser }) => {
  await page.context().route("https://mail.google.com/**", (route) => route.abort());
  await page.goto("/");
  test.skip(!(await page.evaluate(() => "documentPictureInPicture" in window)), "Document PiP unavailable");
  await page.getByRole("button", { name: "Get help with email" }).click();
  await expect(page).toHaveURL(/\/guidance$/);
  await page.getByRole("button", { name: "Open Gmail with guidance" }).click();
  const pipOpen = () => page.evaluate(() => Boolean((window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window));
  await expect.poll(pipOpen).toBe(true);

  const otherContext = await browser.newContext();
  const other = await otherContext.newPage();
  await other.goto("about:blank");
  await other.setContent("<button>Other window</button>");
  await other.bringToFront();
  await other.getByRole("button", { name: "Other window" }).click();
  await expect.poll(() => other.evaluate(() => document.hasFocus())).toBe(true);
  await expect.poll(pipOpen).toBe(true);
  await expect.poll(() => page.evaluate(() => {
    const pip = (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture?.window;
    const panel = pip?.document.querySelector(".vazhi-floating-panel");
    return pip && panel ? pip.getComputedStyle(panel).paddingTop : "";
  })).toBe("8px");
  const dimensions = await page.evaluate(() => {
    const pip = (window as Window & { documentPictureInPicture?: { window: Window | null } }).documentPictureInPicture!.window!;
    const panel = pip.document.querySelector(".vazhi-floating-panel")!;
    const style = pip.getComputedStyle(panel);
    return { padding: [style.paddingTop, style.paddingRight, style.paddingBottom, style.paddingLeft], overflow: pip.document.documentElement.scrollWidth > pip.innerWidth };
  });
  expect(dimensions.padding).toEqual(["8px", "8px", "8px", "8px"]);
  expect(dimensions.overflow).toBe(false);

  await page.bringToFront();
  await expect.poll(() => page.evaluate(() => document.hasFocus())).toBe(true);
  await page.getByRole("heading", { name: "Let’s do this one step at a time." }).click();
  await expect.poll(pipOpen).toBe(false);
  await otherContext.close();
});
