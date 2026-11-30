import { useId, useRef, useState } from "react";
import type { FormEvent } from "react";

export interface VoiceInputCopy {
  label: string;
  help: string;
  submit: string;
  clear: string;
  empty: string;
  tooLong: string;
}

interface VoiceInputProps {
  copy: VoiceInputCopy;
  busy?: boolean;
  onInputActivity?: () => void;
  onSubmit: (text: string) => boolean;
}

const MAX_CHARACTERS = 1000;
const control =
  "min-h-14 min-w-14 rounded-md border border-current px-3 py-2 focus-visible:outline-2 focus-visible:outline-offset-2";

export function VoiceInput({
  copy,
  busy = false,
  onInputActivity,
  onSubmit,
}: VoiceInputProps) {
  const id = useId();
  const field = useRef<HTMLTextAreaElement>(null);
  const composing = useRef(false);
  const [draft, setDraft] = useState("");
  const [error, setError] = useState<"empty" | "tooLong" | null>(null);
  const helpId = `${id}-help`;
  const errorId = `${id}-error`;

  function clear() {
    setDraft("");
    setError(null);
    field.current?.focus();
  }

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy || composing.current) return;

    const text = draft.trim();
    const issue = !text
      ? "empty"
      : [...text].length > MAX_CHARACTERS
        ? "tooLong"
        : null;
    setError(issue);
    if (issue) {
      field.current?.focus();
    } else if (onSubmit(text)) {
      setDraft("");
    }
  }

  return (
    <form onSubmit={submit} aria-busy={busy} className="grid gap-3">
      <label htmlFor={id} className="text-xl font-semibold">
        {copy.label}
      </label>
      <p id={helpId} className="text-[22px]">
        {copy.help}
      </p>
      <textarea
        id={id}
        ref={field}
        value={draft}
        rows={3}
        readOnly={busy}
        aria-describedby={error ? `${helpId} ${errorId}` : helpId}
        aria-invalid={error !== null}
        onFocus={onInputActivity}
        onCompositionStart={() => {
          composing.current = true;
        }}
        onCompositionEnd={() => {
          composing.current = false;
        }}
        onChange={(event) => {
          setDraft(event.currentTarget.value);
          setError(null);
          onInputActivity?.();
        }}
        className={`${control} w-full text-[22px]`}
      />
      {error && (
        <p id={errorId} role="alert">
          {copy[error]}
        </p>
      )}
      <div className="flex flex-wrap gap-3">
        <button
          className={`${control} font-semibold`}
          type="submit"
          disabled={busy}
        >
          {copy.submit}
        </button>
        <button
          className={control}
          type="button"
          onClick={clear}
          disabled={busy || !draft}
        >
          {copy.clear}
        </button>
      </div>
    </form>
  );
}
