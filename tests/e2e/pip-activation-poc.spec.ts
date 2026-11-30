import { expect, test } from "@playwright/test";

test("Chrome allows PiP and external tab from one user gesture", async ({ page }) => {
  await page.route("http://localhost:3000/", (route) =>
    route.fulfill({
      contentType: "text/html",
      body: `
    <button id="open">Open PiP and external tab</button>
    <pre id="result">waiting</pre>
    <script>
      document.querySelector('#open').addEventListener('click', () => {
        const pip = window.documentPictureInPicture
          ? window.documentPictureInPicture.requestWindow({ width: 340, height: 220 })
              .then((pipWindow) => ({ status: 'opened', width: pipWindow.innerWidth, height: pipWindow.innerHeight }))
              .catch((error) => ({ status: error.name }))
          : Promise.resolve('unsupported');
        const external = window.open('https://example.com', '_blank');
        Promise.all([pip, Promise.resolve(external ? 'opened' : 'blocked')])
          .then(([pipResult, tabResult]) => {
            document.querySelector('#result').textContent = JSON.stringify({ pip: pipResult, tab: tabResult });
          });
      });
    </script>
  `,
    }),
  );
  await page.goto("http://localhost:3000/");
  expect(await page.evaluate(() => window.isSecureContext)).toBe(true);
  test.skip(
    !(await page.evaluate(() => "documentPictureInPicture" in window)),
    "Document PiP is unavailable in this browser mode",
  );
  const externalRequest = page.context().waitForEvent(
    "request",
    (request) => request.url().startsWith("https://example.com/"),
  );
  await page.getByRole("button", { name: "Open PiP and external tab" }).click();
  await externalRequest;
  await expect(page.locator("#result")).not.toHaveText("waiting");
  const result = JSON.parse(await page.locator("#result").textContent() ?? "{}");
  console.log("PiP activation proof:", result);
  expect(result.tab).toBe("opened");
  expect(result.pip.status).toBe("opened");
  expect(result.pip.width).toBeGreaterThanOrEqual(300);
  expect(result.pip.height).toBeGreaterThanOrEqual(180);
  await page.evaluate(() => window.documentPictureInPicture?.window?.close());
});
