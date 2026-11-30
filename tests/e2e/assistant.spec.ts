import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

test("offers accessible keyboard-first guidance and preserves it on narrow screens", async ({
  page,
}) => {
  await page.setViewportSize({ width: 320, height: 780 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("/");
  await page.keyboard.press("Tab");
  await expect(
    page.getByRole("link", { name: "Skip to guidance" }),
  ).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByRole("main")).toBeFocused();
  await page.getByRole("link", { name: "Get started" }).click();
  const focus = page.getByRole("link", { name: "Speak or type" });
  expect((await focus.boundingBox())?.height).toBeGreaterThanOrEqual(80);
  await focus.click();
  await expect(page).toHaveURL(/\/recording$/);
  const input = page.getByRole("textbox", { name: "Your request" });
  await expect(input).toBeFocused();
  await input.fill("send email");
  await page.getByRole("button", { name: "Send request" }).click();
  await expect(page.getByText("Open Gmail.", { exact: true })).toBeVisible();
  await expect(page.locator(".vazhi-primary:enabled")).toHaveCount(1);
  await expect(page.getByRole("button", { name: "I did this" })).toBeVisible();
  await expect(page.getByText("Open Gmail.", { exact: true })).toHaveCSS(
    "font-size",
    "22px",
  );
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
  const normal = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(normal.violations).toEqual([]);
  await page.getByRole("link", { name: "Settings" }).click();
  const contrast = page.getByRole("checkbox", { name: "High contrast" });
  await contrast.click();
  await expect(page.locator(".vazhi-assistant")).toHaveAttribute(
    "data-contrast",
    "high",
  );
  await expect(contrast).toBeChecked();
  const high = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(high.violations).toEqual([]);
  await page.getByRole("combobox", { name: "Language" }).selectOption("hi-IN");
  await expect(page.locator("html")).toHaveAttribute("lang", "hi-IN");
  if (process.env.VAZHI_UI_SCREENSHOT)
    await page.screenshot({
      path: process.env.VAZHI_UI_SCREENSHOT,
      fullPage: true,
    });
});
