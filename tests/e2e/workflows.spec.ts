import { expect, test } from "@playwright/test";

const cases = [
  {
    goal: "send email",
    steps: [
      "open_gmail",
      "compose_email",
      "enter_recipient",
      "enter_subject",
      "enter_message",
      "review_details",
      "send_email",
      "confirm_sent_notification",
    ],
    field: "recipient",
    dictationStep: "enter_recipient",
    retryAt: "enter_recipient",
    recoveryLabel: "Report: recipient",
  },
  {
    goal: "bus route",
    steps: [
      "open_maps",
      "search_destination",
      "select_destination",
      "open_directions",
      "enter_origin",
      "choose_public_transport",
    ],
    field: "destination",
    dictationStep: "search_destination",
    retryAt: "search_destination",
    recoveryLabel: "Report: destination",
  },
];

for (const scenario of cases) {
  test(`completes ${scenario.goal} in Vazhi with explicit user reports`, async ({
    page,
  }) => {
    const requestIsInteraction = (url: string) => url.endsWith("/interactions");
    async function action(name: string) {
      const response = page.waitForResponse(
        (candidate) =>
          requestIsInteraction(candidate.url()) &&
          candidate.request().method() === "POST",
      );
      await page.getByRole("button", { name, exact: true }).click();
      const result = await response;
      expect(result.status()).toBe(200);
      return (await result.json()).session;
    }
    async function submit(text: string) {
      await page.getByRole("textbox", { name: "Your request" }).fill(text);
      return action("Send request");
    }

    let mutations = 0;
    page.on("request", (request) => {
      if (requestIsInteraction(request.url())) mutations += 1;
    });
    await page.goto("/assistant");
    await page.getByRole("button", { name: "Start guidance" }).click();
    let session = await submit(scenario.goal);
    if (scenario.goal === "bus route") {
      expect(session.pending_question.kind).toBe("goal_parameter");
      session = await submit("Pune");
    }
    for (const step of scenario.steps) {
      expect(session.task.current_step_id).toBe(step);
      if (step === scenario.steps.at(-1)) {
        await expect(page).toHaveURL(/\/completion$/);
        await expect(page.getByText("100%", { exact: true })).toHaveCount(0);
      }
      if (step === scenario.dictationStep) {
        const before = mutations;
        const version = session.state_version;
        await page.getByText("Dictation help", { exact: true }).click();
        await expect(
          page.getByText(`Select the ${scenario.field} field.`, {
            exact: true,
          }),
        ).toBeVisible();
        await page.getByRole("button", { name: "Next cue" }).click();
        await expect(
          page.getByText(
            `Start Wispr using its controls for the ${scenario.field}.`,
            { exact: true },
          ),
        ).toBeVisible();
        await expect(
          page.getByText(`Select the ${scenario.field} field.`, {
            exact: true,
          }),
        ).toHaveCount(0);
        expect(mutations).toBe(before);
        session = await action("Pause");
        expect(session.state_version).toBe(version + 1);
        expect(session.task.state).toBe("paused");
        await expect(
          page.getByText("Dictation help", { exact: true }),
        ).toHaveCount(0);
        session = await action("Resume");
        await page.getByText("Dictation help", { exact: true }).click();
        await expect(
          page.getByText(`Select the ${scenario.field} field.`, {
            exact: true,
          }),
        ).toBeVisible();
      }
      if (step === scenario.retryAt) {
        await page.getByText("Report a mistake", { exact: true }).click();
        session = await action(scenario.recoveryLabel);
        expect(session.task.current_step_id).toBe(step);
        expect(session.task.verification.provenance).toBe("user_reported");
      }
      session = await action("I did this");
    }
    expect(session.task.state).toBe("completed");
    expect(session.task.dictation_cues).toEqual([]);
    expect(session.task.verification.provenance).toBe("user_reported");
    await expect(page).toHaveURL(/\/success$/);
    await expect(page.getByText("100%", { exact: true })).toBeVisible();
    await expect(page.getByText("Completed", { exact: true })).toBeVisible();
  });
}
