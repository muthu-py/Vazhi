import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test, vi } from "vitest";
import { DictationCues } from "@/modules/presentation/pages/DictationCues";
import type { Guidance } from "@/modules/interaction";

test("renders one localized cue and interrupts audio on bounded navigation", async () => {
  const user = userEvent.setup();
  const cues: Guidance[] = [
    { language: "ta-IN", text: "புலத்தைத் தேர்வுசெய்யுங்கள்." },
    { language: "hi-IN", text: "अपना जवाब बोलें।" },
  ];
  const props = {
    cues,
    language: "en-IN" as const,
    size: 26,
    onSpeak: vi.fn(),
    onNavigate: vi.fn(),
  };
  const { rerender } = render(<DictationCues {...props} />);
  await user.click(screen.getByText("Dictation help"));
  const previous = screen.getByRole<HTMLButtonElement>("button", {
    name: "Previous cue",
  });
  const next = screen.getByRole<HTMLButtonElement>("button", {
    name: "Next cue",
  });
  const listen = screen.getByRole<HTMLButtonElement>("button", {
    name: "Listen to cue",
  });
  const first = screen.getByText(cues[0].text);
  expect(first.lang).toBe("ta-IN");
  expect(first.style.fontSize).toBe("26px");
  expect(previous.disabled).toBe(true);
  expect(screen.queryByText(cues[1].text)).toBeNull();
  await user.click(next);
  expect(props.onNavigate).toHaveBeenCalledOnce();
  expect(next.disabled).toBe(true);
  expect(screen.queryByText(cues[0].text)).toBeNull();
  expect(screen.getByText(cues[1].text).lang).toBe("hi-IN");
  await user.click(listen);
  expect(props.onSpeak).toHaveBeenCalledExactlyOnceWith(1);
  rerender(<DictationCues {...props} speechDisabled />);
  expect(listen.disabled).toBe(true);
  await user.click(previous);
  expect(props.onNavigate).toHaveBeenCalledTimes(2);
  expect(previous.disabled).toBe(true);
  expect(screen.getByText(cues[0].text)).toBeDefined();
});

test("omits inactive cue help with no projected cues", () => {
  render(
    <DictationCues
      cues={[]}
      language="en-IN"
      size={22}
      onSpeak={vi.fn()}
      onNavigate={vi.fn()}
    />,
  );
  expect(screen.queryByText("Dictation help")).toBeNull();
});
