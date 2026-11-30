import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

test("serves the foundation and the real technical API from one origin", async ({
  page,
  request,
}) => {
  const health = await request.get("/api/v1/health");
  expect(health.ok()).toBeTruthy();
  expect(await health.json()).toEqual({ status: "ok" });

  const readiness = await request.get("/api/v1/ready");
  expect(readiness.ok()).toBeTruthy();
  expect(await readiness.json()).toEqual({ status: "ready" });

  const missingApiRoute = await request.get("/api/v1/missing");
  expect(missingApiRoute.status()).toBe(404);
  expect(missingApiRoute.headers()["content-type"]).toContain("application/json");

  await page.goto("/technical");
  await expect(page.getByRole("heading", { name: "Vazhi", level: 1 })).toBeVisible();
  await expect(page.getByRole("status")).toHaveText("Connected");
  const results = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(results.violations).toEqual([]);
});
