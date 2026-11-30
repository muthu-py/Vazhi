import { useEffect, useRef, useState } from "react";
import { Link } from "react-router";
import type {
  Interaction,
  Language,
  Session,
  Task,
} from "@/modules/interaction";
import type { AssistantCopy } from "../assistant-copy";
import { AlwaysListeningToggle } from "./AlwaysListeningToggle";
import { DictationCues } from "./DictationCues";
import { commandLabel } from "./use-command-capture";

export function taskName(task: Task, copy: AssistantCopy) {
  return task.workflow_id === "gmail.send_email" ? copy.gmail : copy.maps;
}

export function TaskProgress({
  task,
  language,
  copy,
}: {
  task: Task;
  language: Language;
  copy: AssistantCopy;
}) {
  const progress = task.progress;
  if (!progress) return null;
  const number = new Intl.NumberFormat(language);
  const percent = new Intl.NumberFormat(language, {
    style: "percent",
    maximumFractionDigits: 0,
  });
  return (
    <div className="vazhi-progress">
      <p>
        {copy.stepCount
          .replace("{step}", number.format(progress.current_step))
          .replace("{total}", number.format(progress.total_steps))}
        <span>
          {percent.format(
            Math.floor(
              (progress.completed_steps * 100) / progress.total_steps,
            ) / 100,
          )}
        </span>
      </p>
      <progress
        aria-label={copy.progress}
        max={progress.total_steps}
        value={progress.completed_steps}
      />
    </div>
  );
}

export function TaskPanel({
  task,
  session,
  interaction,
  copy,
  disabled,
  completion,
  onReply,
}: {
  task: Task;
  session: Session;
  interaction: Interaction;
  copy: AssistantCopy;
  disabled: boolean;
  completion: boolean;
  onReply: (reply: string) => void;
}) {
  const [cancelStep, setCancelStep] = useState<string | null>(null);
  const confirmCancel = cancelStep === task.current_step_id;
  const keepGoing = useRef<HTMLButtonElement>(null);
  const cancel = useRef<HTMLButtonElement>(null);
  const wasConfirming = useRef(false);
  useEffect(() => {
    if (confirmCancel) keepGoing.current?.focus();
    else if (wasConfirming.current) cancel.current?.focus();
    wasConfirming.current = confirmCancel;
  }, [confirmCancel]);
  const { language, text_size_px: size } = session.preferences;
  const response = task.state === "active" ? task.expected_response_id : null;
  const cues = task.dictation_cues;
  const voice = !!task.voice_commands?.length;
  return (
    <section
      className={`vazhi-guidance ${completion ? "vazhi-tinted" : ""}`}
      aria-label={taskName(task, copy)}
    >
      <p className="vazhi-task">
        {taskName(task, copy)} <span>{copy[task.state]}</span>
      </p>
      <TaskProgress task={task} copy={copy} language={language} />
      <div
        aria-live="polite"
        aria-atomic="true"
        className="vazhi-instruction"
        style={{ fontSize: size }}
      >
        {task.instruction && (
          <p
            className="vazhi-task-instruction"
            lang={task.instruction.language}
          >
            {task.instruction.text}
          </p>
        )}
        {session.feedback && (
          <p lang={session.feedback.language}>{session.feedback.text}</p>
        )}
      </div>
      {task.confirmation_prompt && response && (
        <p className="vazhi-prompt" lang={task.confirmation_prompt.language}>
          {task.confirmation_prompt.text}
        </p>
      )}
      {!confirmCancel && (
        <>
          {completion && voice && !disabled && (
            <div className="vazhi-mic-area">
              <Link
                className="vazhi-mic"
                to="/recording"
                aria-label={commandLabel(language)}
                onClick={interaction.interrupt}
              >
                <span className="vazhi-mic-symbol" aria-hidden="true" />
              </Link>
              <span aria-hidden="true">{commandLabel(language)}</span>
            </div>
          )}
          <div className="vazhi-actions">
            {response && (
              <button
                className={completion && voice ? "" : "vazhi-primary"}
                disabled={disabled}
                onClick={() => {
                  if (
                    interaction.report({
                      evidence_kind: "outcome_reported",
                      identifier: response,
                    })
                  )
                    onReply(copy.confirm);
                }}
              >
                {copy.confirm}
              </button>
            )}
            {(!completion || !voice) && (
              <Link
                className="vazhi-button"
                to="/recording"
                onClick={interaction.interrupt}
              >
                {voice ? commandLabel(language) : copy.focus}
              </Link>
            )}
            {completion && voice && (
              <Link
                className="vazhi-button"
                to="/recording"
                onClick={interaction.interrupt}
              >
                {copy.focus}
              </Link>
            )}
            {task.state === "active" &&
              (task.instruction || session.feedback) && (
                <button disabled={disabled} onClick={interaction.speakCurrent}>
                  {copy.listen}
                </button>
              )}
            {task.available_actions.map((action) => (
              <button
                key={action}
                ref={action === "cancel" ? cancel : undefined}
                className={action === "resume" ? "vazhi-primary" : ""}
                disabled={disabled}
                onClick={() =>
                  action === "cancel"
                    ? setCancelStep(task.current_step_id)
                    : interaction.control(action)
                }
              >
                {copy[action]}
              </button>
            ))}
          </div>
        </>
      )}
      {confirmCancel && (
        <div className="vazhi-notice">
          <p role="status">{copy.confirmCancel}</p>
          <div className="vazhi-actions">
            <button
              ref={keepGoing}
              className="vazhi-primary"
              onClick={() => setCancelStep(null)}
            >
              {copy.stay}
            </button>
            <button
              disabled={disabled}
              onClick={() => {
                if (interaction.control("cancel")) setCancelStep(null);
              }}
            >
              {copy.cancel}
            </button>
          </div>
        </div>
      )}
      {task.state === "active" && !!cues?.length && (
        <DictationCues
          key={`${task.task_id}:${task.current_step_id}:${language}:${cues[0].language}`}
          cues={cues}
          language={language}
          size={size}
          speechDisabled={disabled || confirmCancel}
          onSpeak={interaction.speakCue}
          onNavigate={interaction.interrupt}
        />
      )}
      {task.state === "active" && !!task.voice_commands?.length && (
        <AlwaysListeningToggle
          session={session}
          interaction={interaction}
          copy={copy}
          disabled={disabled || confirmCancel}
          onCommand={() => onReply(copy.confirm)}
        />
      )}
      {response && !confirmCancel && (
        <details className="vazhi-mistakes">
          <summary>{copy.mistakes}</summary>
          <div className="vazhi-actions">
            <button
              disabled={disabled}
              onClick={() => {
                if (interaction.report({ evidence_kind: "uncertain" }))
                  onReply(copy.unsure);
              }}
            >
              {copy.unsure}
            </button>
            {task.recovery_trigger_ids.map((trigger) => (
              <button
                key={trigger}
                disabled={disabled}
                onClick={() => {
                  if (
                    interaction.report({
                      evidence_kind: "recovery_trigger_reported",
                      identifier: trigger,
                    })
                  )
                    onReply(recoveryLabel(copy, trigger));
                }}
              >
                {recoveryLabel(copy, trigger)}
              </button>
            ))}
          </div>
        </details>
      )}
    </section>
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
