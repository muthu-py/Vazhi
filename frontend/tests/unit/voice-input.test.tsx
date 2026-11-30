import { fireEvent, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test, vi } from "vitest";

import { VoiceInput } from "@/modules/voice_input";

const copy = {
  label: "Your request",
  help: "Use Wispr in this field or type your request.",
  submit: "Send request",
  clear: "Clear",
  empty: "Enter a request.",
  tooLong: "Keep your request to 1,000 characters.",
};

test("reviews and edits native inserted text before explicit submission", async () => {
  const submit = vi.fn().mockReturnValue(true);
  const activity = vi.fn();
  render(
    <VoiceInput copy={copy} onSubmit={submit} onInputActivity={activity} />,
  );

  const field = screen.getByRole<HTMLTextAreaElement>("textbox", {
    name: copy.label,
  });
  fireEvent.input(field, { target: { value: "  ईमेल भेजो  " } });
  expect(submit).not.toHaveBeenCalled();
  expect(activity).toHaveBeenCalled();
  await userEvent.click(screen.getByRole("button", { name: copy.submit }));
  expect(submit).toHaveBeenCalledExactlyOnceWith("ईमेल भेजो");
  expect(field.value).toBe("");
});

test("preserves a draft on refusal and supports typed correction and clear", async () => {
  const user = userEvent.setup();
  const submit = vi.fn().mockReturnValue(false);
  render(<VoiceInput copy={copy} onSubmit={submit} />);
  const field = screen.getByRole<HTMLTextAreaElement>("textbox", {
    name: copy.label,
  });
  await user.type(field, "send{Enter}email");
  expect(submit).not.toHaveBeenCalled();
  await user.click(screen.getByRole("button", { name: copy.submit }));
  expect(submit).toHaveBeenCalledWith("send\nemail");
  expect(field.value).toBe("send\nemail");
  await user.click(screen.getByRole("button", { name: copy.clear }));
  expect(field.value).toBe("");
});

test("enforces Unicode limits, announces errors and blocks composing or busy submission", () => {
  const submit = vi.fn().mockReturnValue(true);
  const { rerender } = render(<VoiceInput copy={copy} onSubmit={submit} />);
  const field = screen.getByRole("textbox", { name: copy.label });
  const button = screen.getByRole("button", { name: copy.submit });
  fireEvent.click(button);
  expect(screen.getByRole("alert").textContent).toBe(copy.empty);
  expect(field.getAttribute("aria-invalid")).toBe("true");
  expect(field.getAttribute("aria-describedby")).toContain(
    screen.getByRole("alert").id,
  );
  fireEvent.input(field, { target: { value: "📍".repeat(1001) } });
  fireEvent.click(button);
  expect(screen.getByRole("alert").textContent).toBe(copy.tooLong);
  fireEvent.input(field, { target: { value: "📍".repeat(1000) } });
  fireEvent.compositionStart(field);
  fireEvent.click(button);
  expect(submit).not.toHaveBeenCalled();
  fireEvent.compositionEnd(field);
  rerender(<VoiceInput copy={copy} onSubmit={submit} busy />);
  fireEvent.click(button);
  expect(submit).not.toHaveBeenCalled();
  rerender(<VoiceInput copy={copy} onSubmit={submit} />);
  fireEvent.click(button);
  expect(submit).toHaveBeenCalledExactlyOnceWith("📍".repeat(1000));
});
