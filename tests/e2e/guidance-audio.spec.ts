import { expect, test } from "@playwright/test";

for (const language of ["en-IN", "ta-IN", "hi-IN"]) {
  test(`plays a decoded local guidance clip for ${language} without browser voices`, async ({
    page,
  }) => {
    await page.addInitScript(() => {
      Object.defineProperty(window.speechSynthesis, "getVoices", {
        value: () => [],
      });
      const Audio = window.Audio;
      window.Audio = class extends Audio {
        constructor() {
          super();
          this.addEventListener("playing", () => {
            document.documentElement.dataset.playedClip = this.currentSrc;
            document.documentElement.dataset.playedRate = String(
              this.playbackRate,
            );
          });
        }
      };
    });
    await page.goto("/assistant");
    await page.getByRole("button", { name: "Start guidance" }).click();
    await page.getByRole("link", { name: "Settings" }).click();
    const speed = page.getByRole("combobox", { name: "Speech speed" });
    await speed.selectOption("0.8");
    await expect(speed).toHaveValue("0.8");
    if (language !== "en-IN") {
      await page.getByRole("combobox").first().selectOption(language);
      await expect(page.locator("html")).toHaveAttribute("lang", language);
    }
    await page.goBack();
    const textbox = page.getByRole("textbox");
    await textbox.fill("send email");
    await textbox.locator("..").locator("button[type=submit]").click();
    const listen = {
      "en-IN": "Listen to guidance",
      "ta-IN": "வழிமுறையைக் கேளுங்கள்",
      "hi-IN": "निर्देश सुनें",
    }[language];
    await page.getByRole("button", { name: listen, exact: true }).click();
    await expect(page.locator("html")).toHaveAttribute(
      "data-played-clip",
      /\/assets\/speech\/[a-f0-9]{24}\.mp3$/,
    );
    await expect(page.locator("html")).toHaveAttribute(
      "data-played-rate",
      "0.8",
    );
  });
}
