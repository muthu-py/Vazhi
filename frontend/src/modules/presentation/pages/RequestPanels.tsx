import { useEffect, useRef, useState } from "react";
import { Link } from "react-router";
import type { Interaction, Session } from "@/modules/interaction";
import { VoiceInput } from "@/modules/voice_input";
import type { AssistantCopy } from "../assistant-copy";
import type { ProductCopy } from "../product-copy";
import { useCommandCapture } from "./use-command-capture";

export function RequestInput({
  copy,
  interaction,
  onSubmit,
  disabled,
}: {
  copy: AssistantCopy;
  interaction: Interaction;
  onSubmit: (text: string) => boolean;
  disabled: boolean;
}) {
  return (
    <div className="vazhi-composer">
      <VoiceInput
        busy={disabled}
        copy={{
          label: copy.inputLabel,
          help: copy.inputHelp,
          submit: copy.submit,
          clear: copy.clear,
          empty: copy.empty,
          tooLong: copy.tooLong,
        }}
        onInputActivity={interaction.interrupt}
        onSubmit={onSubmit}
      />
    </div>
  );
}

export function RecordingInput({
  session,
  interaction,
  copy,
  words,
  destination,
  disabled,
  busy,
  onSubmit,
  onCommand,
}: {
  session: Session;
  interaction: Interaction;
  copy: AssistantCopy;
  words: ProductCopy;
  destination: string;
  disabled: boolean;
  busy: boolean;
  onSubmit: (text: string) => boolean;
  onCommand: () => void;
}) {
  const [command, setCommand] = useState("");
  const voice = useCommandCapture(session, interaction, (text) => {
    setCommand(text);
    onCommand();
  });
  return (
    <section className="vazhi-card">
      {voice.eligible && (
        <div className="vazhi-mic-area" data-active={voice.listening}>
          <button
            className="vazhi-mic"
            aria-label={voice.label}
            disabled={disabled}
            onClick={() => {
              setCommand("");
              voice.toggle();
            }}
          >
            <span className="vazhi-mic-symbol" aria-hidden="true" />
          </button>
          <span aria-hidden="true">{voice.label}</span>
          <p role="status">{voice.message}</p>
          {busy && command && (
            <p className="vazhi-transcript" role="status">
              {command}
            </p>
          )}
        </div>
      )}
      <RequestInput
        copy={copy}
        interaction={interaction}
        onSubmit={onSubmit}
        disabled={disabled || voice.active}
      />
      <Link className="vazhi-button" to={destination}>
        {destination === "/assistant" ? words.back : words.currentTask}
      </Link>
    </section>
  );
}

export function EndSession({
  interaction,
  copy,
  disabled,
}: {
  interaction: Interaction;
  copy: AssistantCopy;
  disabled: boolean;
}) {
  const [confirming, setConfirming] = useState(false);
  const keepGoing = useRef<HTMLButtonElement>(null);
  const end = useRef<HTMLButtonElement>(null);
  const wasConfirming = useRef(false);
  useEffect(() => {
    if (confirming) keepGoing.current?.focus();
    else if (wasConfirming.current) end.current?.focus();
    wasConfirming.current = confirming;
  }, [confirming]);
  return confirming ? (
    <section className="vazhi-notice" aria-label={copy.confirmEnd}>
      <p role="status">{copy.confirmEnd}</p>
      <div className="vazhi-actions">
        <button
          ref={keepGoing}
          className="vazhi-primary"
          onClick={() => setConfirming(false)}
        >
          {copy.stay}
        </button>
        <button
          disabled={disabled}
          onClick={() => {
            setConfirming(false);
            void interaction.terminate();
          }}
        >
          {copy.end}
        </button>
      </div>
    </section>
  ) : (
    <button
      ref={end}
      className="vazhi-end"
      disabled={disabled}
      onClick={() => setConfirming(true)}
    >
      {copy.end}
    </button>
  );
}
