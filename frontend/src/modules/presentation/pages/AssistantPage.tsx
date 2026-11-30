import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import type {
  Control,
  Interaction,
  Issue,
  Language,
  Preferences,
  Report,
  Session,
} from "@/modules/interaction";
import type { SpeechController } from "@/modules/speech_synthesis";
import { VoiceInput } from "@/modules/voice_input";
import { assistantCopy } from "../assistant-copy";
import type { AssistantCopy } from "../assistant-copy";
import { DictationCues } from "./DictationCues";
import "./assistant.css";

export function AssistantPage({
  interaction,
  speech,
}: {
  interaction: Interaction;
  speech: SpeechController;
}) {
  const view = useSyncExternalStore(
    interaction.subscribe,
    interaction.getSnapshot,
  );
  const audio = useSyncExternalStore(speech.subscribe, speech.getSnapshot);
  const session = view.session;
  const start = useRef<HTMLButtonElement>(null);
  const hadSession = useRef(false);
  const language = session?.preferences.language ?? "en-IN";
  const copy = assistantCopy[language];
  useEffect(() => {
    const previous = document.documentElement.lang;
    document.documentElement.lang = language;
    return () => {
      document.documentElement.lang = previous;
    };
  }, [language]);
  useEffect(() => {
    if (!session && hadSession.current) start.current?.focus();
    hadSession.current = Boolean(session);
  }, [session]);

  const status = view.busy
    ? copy.working
    : audio.status === "speaking"
      ? copy.speaking
      : audio.status === "unavailable" || audio.status === "error"
        ? copy.silent
        : "";

  return (
    <div
      className="vazhi-assistant"
      data-contrast={session?.preferences.high_contrast ? "high" : "standard"}
    >
      <a className="vazhi-skip" href="#assistant-main">
        {copy.skip}
      </a>
      <main
        id="assistant-main"
        tabIndex={-1}
        className="vazhi-page"
        aria-labelledby="vazhi-title"
      >
        <header className="vazhi-header">
          <h1 id="vazhi-title" translate="no">
            Vazhi
          </h1>
          {session && (
            <PreferencesPanel
              copy={copy}
              value={session.preferences}
              disabled={view.busy || view.canRetry}
              onChange={interaction.changePreferences}
            />
          )}
        </header>
        <p className="vazhi-status" role="status">
          {status}
        </p>
        {(view.issue || view.canRetry) && (
          <section className="vazhi-notice" aria-label={copy.refresh}>
            <p role="alert">
              {view.issue ? issueText(copy, view.issue) : copy.problem}
            </p>
            {view.canRetry && (
              <button
                className="vazhi-primary"
                disabled={view.busy}
                onClick={() => void interaction.retry()}
              >
                {copy.retry}
              </button>
            )}
            {session && (
              <button
                disabled={view.busy}
                onClick={() => void interaction.refresh()}
              >
                {copy.refresh}
              </button>
            )}
          </section>
        )}
        {session ? (
          <SessionPanel
            key={session.session_id}
            session={session}
            interaction={interaction}
            disabled={view.busy || view.canRetry}
            busy={view.busy}
            copy={copy}
            hasRecovery={view.canRetry}
          />
        ) : (
          <section
            className="vazhi-welcome"
            aria-labelledby="assistant-welcome"
          >
            <h2 id="assistant-welcome">{copy.welcome}</h2>
            <p>{copy.intro}</p>
            <button
              ref={start}
              className="vazhi-primary"
              disabled={view.busy}
              onClick={() => void interaction.open()}
            >
              {copy.start}
            </button>
          </section>
        )}
      </main>
    </div>
  );
}

function issueText(copy: AssistantCopy, issue: Issue) {
  if (issue === "session_unavailable") return copy.expired;
  if (issue === "stale_state") return copy.updated;
  if (issue === "session_mutation_limit") return copy.exhausted;
  return copy.problem;
}

function SessionPanel({
  session,
  interaction,
  disabled,
  busy,
  copy,
  hasRecovery,
}: {
  session: Session;
  interaction: Interaction;
  disabled: boolean;
  busy: boolean;
  copy: AssistantCopy;
  hasRecovery: boolean;
}) {
  const [last, setLast] = useState("");
  const [confirming, setConfirming] = useState<"end" | "cancel" | null>(null);
  const composer = useRef<HTMLDivElement>(null);
  const heading = useRef<HTMLHeadingElement>(null);
  const keepGoing = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    if (confirming) keepGoing.current?.focus();
    else heading.current?.focus();
  }, [confirming]);
  const task = session.task;
  const cues = task?.dictation_cues;
  const guidance = task?.instruction;
  const feedback = session.feedback;
  const response = task?.state === "active" ? task.expected_response_id : null;
  const report = (evidence: Report, text: string) => {
    if (interaction.report(evidence)) setLast(text);
  };
  const control = (action: Control) => {
    if (action === "cancel") setConfirming("cancel");
    else interaction.control(action);
  };

  return (
    <>
      <section className="vazhi-guidance" aria-labelledby="current-guidance">
        {task && (
          <p className="vazhi-task">
            {task.workflow_id === "gmail.send_email" ? copy.gmail : copy.maps}
            <span>{copy[task.state]}</span>
          </p>
        )}
        <h2 ref={heading} id="current-guidance" tabIndex={-1}>
          {copy.next}
        </h2>
        <div
          aria-live="polite"
          aria-atomic="true"
          className="vazhi-instruction"
          style={{ fontSize: session.preferences.text_size_px }}
        >
          {guidance ? (
            <p lang={guidance.language}>{guidance.text}</p>
          ) : (
            !feedback && <p>{copy.waiting}</p>
          )}
          {feedback && <p lang={feedback.language}>{feedback.text}</p>}
        </div>
        {task?.confirmation_prompt && response && (
          <p className="vazhi-prompt" lang={task.confirmation_prompt.language}>
            {task.confirmation_prompt.text}
          </p>
        )}
        <div className="vazhi-actions">
          {response && (
            <button
              className={hasRecovery || confirming ? "" : "vazhi-primary"}
              disabled={disabled || !!confirming}
              onClick={() =>
                report(
                  { evidence_kind: "outcome_reported", identifier: response },
                  copy.confirm,
                )
              }
            >
              {copy.confirm}
            </button>
          )}
          {(guidance || feedback) &&
            task?.state !== "paused" &&
            task?.state !== "cancelled" && (
              <button disabled={busy} onClick={interaction.speakCurrent}>
                {copy.listen}
              </button>
            )}
          {task?.available_actions.map((action) => (
            <button
              key={action}
              className={
                action === "resume" && !confirming && !hasRecovery
                  ? "vazhi-primary"
                  : ""
              }
              disabled={disabled || !!confirming}
              onClick={() => control(action)}
            >
              {copy[action]}
            </button>
          ))}
        </div>
        {task?.state === "active" && cues && cues.length > 0 && (
          <DictationCues
            key={`${task.task_id}:${task.current_step_id}:${session.preferences.language}:${cues[0].language}`}
            cues={cues}
            language={session.preferences.language}
            size={session.preferences.text_size_px}
            onSpeak={interaction.speakCue}
            onNavigate={interaction.interrupt}
          />
        )}
        {response && (
          <details className="vazhi-mistakes">
            <summary>{copy.mistakes}</summary>
            <div className="vazhi-actions">
              <button
                disabled={disabled || !!confirming}
                onClick={() =>
                  report({ evidence_kind: "uncertain" }, copy.unsure)
                }
              >
                {copy.unsure}
              </button>
              {task?.recovery_trigger_ids.map((trigger) => {
                const label = recoveryLabel(copy, trigger);
                return (
                  <button
                    key={trigger}
                    disabled={disabled || !!confirming}
                    onClick={() =>
                      report(
                        {
                          evidence_kind: "recovery_trigger_reported",
                          identifier: trigger,
                        },
                        label,
                      )
                    }
                  >
                    {label}
                  </button>
                );
              })}
            </div>
          </details>
        )}
      </section>

      <section className="vazhi-composer">
        {last && (
          <p className="vazhi-last">
            <strong>{copy.last}</strong>
            <br />
            {last}
          </p>
        )}
        <div ref={composer}>
          <button
            className={`vazhi-focus ${(!task || task.state === "completed" || task.state === "cancelled") && !hasRecovery && !confirming ? "vazhi-primary" : ""}`}
            disabled={disabled || !!confirming}
            onClick={() => {
              interaction.interrupt();
              composer.current?.querySelector("textarea")?.focus();
            }}
          >
            {copy.focus}
          </button>
          <VoiceInput
            busy={disabled || !!confirming}
            copy={{
              label: copy.inputLabel,
              help: copy.inputHelp,
              submit: copy.submit,
              clear: copy.clear,
              empty: copy.empty,
              tooLong: copy.tooLong,
            }}
            onInputActivity={interaction.interrupt}
            onSubmit={(text) => {
              if (!interaction.submit(text)) return false;
              setLast(text);
              return true;
            }}
          />
        </div>
      </section>
      {confirming ? (
        <section
          aria-label={
            confirming === "end" ? copy.confirmEnd : copy.confirmCancel
          }
          className="vazhi-notice"
        >
          <p role="status">
            {confirming === "end" ? copy.confirmEnd : copy.confirmCancel}
          </p>
          <div className="vazhi-actions">
            <button
              ref={keepGoing}
              className={hasRecovery ? "" : "vazhi-primary"}
              onClick={() => setConfirming(null)}
            >
              {copy.stay}
            </button>
            <button
              disabled={busy}
              onClick={() => {
                if (confirming === "end") void interaction.terminate();
                else interaction.control("cancel");
                setConfirming(null);
              }}
            >
              {confirming === "end" ? copy.end : copy.cancel}
            </button>
          </div>
        </section>
      ) : (
        <button
          className="vazhi-end"
          disabled={busy}
          onClick={() => setConfirming("end")}
        >
          {copy.end}
        </button>
      )}
    </>
  );
}

function recoveryLabel(copy: AssistantCopy, trigger: string) {
  const field =
    (
      [
        "recipient",
        "subject",
        "message",
        "sent",
        "destination",
        "origin",
        "routes",
      ] as const
    ).find((name) => trigger.includes(name)) ??
    (trigger.includes("send") ? "sent" : null);
  return field ? copy.mistake.replace("{reason}", copy[field]) : copy.mistakes;
}

function PreferencesPanel({
  copy,
  value,
  disabled,
  onChange,
}: {
  copy: AssistantCopy;
  value: Preferences;
  disabled: boolean;
  onChange: (value: Preferences) => boolean;
}) {
  return (
    <details className="vazhi-preferences">
      <summary>{copy.settings}</summary>
      <div className="vazhi-options">
        <label>
          {copy.language}
          <select
            value={value.language}
            disabled={disabled}
            onChange={(event) =>
              onChange({
                ...value,
                language: event.currentTarget.value as Language,
              })
            }
          >
            <option value="en-IN" lang="en-IN">
              English
            </option>
            <option value="ta-IN" lang="ta-IN">
              தமிழ்
            </option>
            <option value="hi-IN" lang="hi-IN">
              हिन्दी
            </option>
          </select>
        </label>
        <label>
          {copy.speed}
          <select
            value={value.speech_speed}
            disabled={disabled}
            onChange={(event) =>
              onChange({
                ...value,
                speech_speed: Number(event.currentTarget.value),
              })
            }
          >
            {[0.7, 0.8, 0.9, 1, 1.1, 1.2].map((rate) => (
              <option value={rate} key={rate}>
                {new Intl.NumberFormat(value.language, {
                  minimumFractionDigits: 1,
                }).format(rate)}
                ×
              </option>
            ))}
          </select>
        </label>
        <label>
          {copy.size}
          <select
            value={value.text_size_px}
            disabled={disabled}
            onChange={(event) =>
              onChange({
                ...value,
                text_size_px: Number(event.currentTarget.value),
              })
            }
          >
            {[22, 26, 30].map((size) => (
              <option value={size} key={size}>
                {new Intl.NumberFormat(value.language).format(size)}
              </option>
            ))}
          </select>
        </label>
        <label className="vazhi-check">
          <input
            type="checkbox"
            checked={value.high_contrast}
            disabled={disabled}
            onChange={(event) =>
              onChange({ ...value, high_contrast: event.currentTarget.checked })
            }
          />
          {copy.contrast}
        </label>
      </div>
    </details>
  );
}
