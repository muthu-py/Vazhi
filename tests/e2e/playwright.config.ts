import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: ".",
  testMatch: "*.spec.ts",
  forbidOnly: Boolean(process.env.CI),
  retries: process.env.CI ? 1 : 0,
  use: {
    baseURL: process.env.VAZHI_BASE_URL || "http://localhost:3000",
    browserName: "chromium",
    trace: "retain-on-failure",
  },
});
