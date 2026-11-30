import {
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
  useSyncExternalStore,
} from "react";
import {
  Link,
  Navigate,
  NavLink,
  useLocation,
  useNavigate,
} from "react-router";
import type { Interaction, Issue, Session, Task } from "@/modules/interaction";
import type { SpeechController } from "@/modules/speech_synthesis";
import { assistantCopy } from "../assistant-copy";
import type { AssistantCopy } from "../assistant-copy";
import { productCopy } from "../product-copy";
import type { ProductCopy } from "../product-copy";
import { EndSession, RecordingInput, RequestInput } from "./RequestPanels";
import { SettingsPanel } from "./SettingsPanel";
import { TaskPanel, TaskProgress, taskName } from "./TaskPanel";
import { usePictureInPicture } from "./PictureInPicture";
import "./assistant.css";

export const productRoutes = {
  "/": "home",
  "/assistant": "assistant",
  "/settings": "settings",
  "/recording": "recording",
  "/guidance": "guidance",
  "/completion": "completion",
  "/success": "success",
} as const;
type ProductRoute = (typeof productRoutes)[keyof typeof productRoutes];

function journeyPath(task: Task | null | undefined) {
  if (task?.state === "active" || task?.state === "paused") {
    const progress = task.progress;
    return progress && progress.current_step === progress.total_steps
      ? "/completion"
      : "/guidance";
  }
  if (
    task?.state === "completed" &&
    task.verification?.status === "sufficient" &&
    task.verification.provenance === "user_reported"
  ) {
    return "/success";
  }
  return null;
}

interface Follow {
  sessionId: string;
  version: number;
  priorTaskId: string | undefined;
  includeCurrent: boolean;
}

function after(session: Session, includeCurrent: boolean): Follow {
  return {
    sessionId: session.session_id,
    version: session.state_version,
    priorTaskId: session.task?.task_id,
    includeCurrent,
  };
}

export function ProductPage({
  page,
  interaction,
  speech,
  lastReply,
  onReply,
}: {
  page: ProductRoute;
  interaction: Interaction;
  speech: SpeechController;
  lastReply: string;
  onReply: (reply: string) => void;
}) {
  const navigate = useNavigate();
  const onOpenExternal = usePictureInPicture();
  const location = useLocation();
  const view = useSyncExternalStore(
    interaction.subscribe,
    interaction.getSnapshot,
  );
  const audio = useSyncExternalStore(speech.subscribe, speech.getSnapshot);
  const session = view.session;
  const task = session?.task;
  const taskPath = journeyPath(task);
  const activePath =
    taskPath === "/guidance" || taskPath === "/completion" ? taskPath : null;
  const [follow, setFollow] = useState<Follow>();
  const lang = session?.preferences.language ?? "en-IN";
  const copy = assistantCopy[lang];
  const words = productCopy[lang];
  const disabled = view.busy || view.canRetry;
  const main = useRef<HTMLElement>(null);
  const previousSession = useRef(session?.session_id);
  const mounted = useRef(false);
  useLayoutEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
    };
  }, []);
  useEffect(() => {
    const previous = document.documentElement.lang;
    document.documentElement.lang = lang;
    return () => {
      document.documentElement.lang = previous;
    };
  }, [lang]);
  useEffect(() => {
    if (location.key !== "default") main.current?.focus();
  }, [location.key]);
  useEffect(() => {
    if (!previousSession.current && session?.session_id) {
      main.current?.querySelector("textarea")?.focus();
    }
    previousSession.current = session?.session_id;
  }, [session?.session_id]);

  const taskPage =
    page === "guidance" || page === "completion" || page === "success";
  if (taskPage && location.pathname !== taskPath) {
    return <Navigate to={taskPath ?? "/assistant"} replace />;
  }
  if (
    follow &&
    session &&
    follow.sessionId === session.session_id &&
    session.state_version > follow.version
  ) {
    if (
      task &&
      (taskPath || task.state === "cancelled") &&
      (follow.includeCurrent || follow.priorTaskId !== task.task_id)
    ) {
      return (
        <Navigate to={taskPath ?? "/assistant"} replace={page !== "home"} />
      );
    }
    if (page === "home") return <Navigate to="/assistant" />;
  }

  function submit(text: string) {
    if (!session || !interaction.submit(text)) return false;
    onReply(text);
    setFollow(after(session, Boolean(activePath)));
    return true;
  }

  async function startGoal(goal: string) {
    const current = interaction.getSnapshot();
    if (current.busy || current.canRetry) return;
    const currentPath = journeyPath(current.session?.task);
    if (currentPath === "/guidance" || currentPath === "/completion") {
      void navigate(currentPath);
      return;
    }
    if (!current.session) await interaction.open();
    if (!mounted.current) return;
    const opened = interaction.getSnapshot().session;
    if (!opened || !interaction.submit(goal)) return;
    onReply(goal === "send email" ? words.email : words.directions);
    setFollow(after(opened, false));
  }

  const start = (
    <button
      className={page === "assistant" ? "" : "vazhi-primary"}
      disabled={disabled}
      onClick={() => void interaction.open()}
    >
      {copy.start}
    </button>
  );
  const status = view.busy
    ? copy.working
    : page === "assistant" || page === "recording" || taskPage
      ? audio.status === "speaking"
        ? copy.speaking
        : audio.status === "unavailable" || audio.status === "error"
          ? copy.silent
          : ""
      : "";
  return (
    <div
      className="vazhi-assistant"
      data-page={page}
      data-contrast={session?.preferences.high_contrast ? "high" : "standard"}
    >
      <a className="vazhi-skip" href="#assistant-main">
        {copy.skip}
      </a>
      <header className="vazhi-header">
        <Link
          to="/"
          className="vazhi-brand"
          translate="no"
          onClick={interaction.interrupt}
        >
          <span className="vazhi-brand-mark" aria-hidden="true" /> vazhi
        </Link>
        <nav aria-label={words.nav}>
          <NavLink to="/" end onClick={interaction.interrupt}>
            {words.home}
          </NavLink>
          <NavLink to="/assistant" onClick={interaction.interrupt}>
            {words.assistant}
          </NavLink>
          <NavLink to="/settings" onClick={interaction.interrupt}>
            {copy.settings}
          </NavLink>
        </nav>
      </header>
      <main
        id="assistant-main"
        ref={main}
        className={`vazhi-page ${taskPage || page === "recording" ? "vazhi-narrow" : ""}`}
        tabIndex={-1}
      >
        <p className="vazhi-status" role="status">
          {status}
        </p>
        {(view.issue || view.canRetry) && (
          <section className="vazhi-notice" aria-label={copy.refresh}>
            <p role="alert">
              {view.issue ? issueText(copy, view.issue) : copy.problem}
            </p>
            <div className="vazhi-actions">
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
            </div>
          </section>
        )}
        {page === "home" && (
          <>
            <PageHeading title={words.homeTitle} lead={words.homeLead} />
            <section className="vazhi-card vazhi-tinted vazhi-hero">
              <h2>{words.homePanel}</h2>
              <p>{words.homePanelText}</p>
              <Link
                className={`vazhi-button ${view.canRetry ? "" : "vazhi-primary"}`}
                to="/assistant"
              >
                {words.start}
              </Link>
            </section>
            <Shortcuts words={words} disabled={disabled} onChoose={startGoal} />
          </>
        )}
        {page === "assistant" && (
          <>
            <PageHeading
              title={words.assistantTitle}
              lead={words.assistantLead}
            />
            <section className="vazhi-card">
              <h2>{words.assistantPanel}</h2>
              <p>{words.assistantPrompt}</p>
              {activePath ? (
                <Link
                  className={`vazhi-button ${view.canRetry ? "" : "vazhi-primary"}`}
                  to={activePath}
                >
                  {words.currentTask}
                </Link>
              ) : (
                <div className="vazhi-mic-area vazhi-tinted">
                  <Link
                    to="/recording"
                    className="vazhi-mic"
                    aria-label={copy.focus}
                    onClick={() => {
                      interaction.interrupt();
                      if (!session) void interaction.open();
                    }}
                  >
                    <span className="vazhi-mic-symbol" aria-hidden="true" />
                  </Link>
                  <span aria-hidden="true">{copy.focus}</span>
                  <span>{words.languageName}</span>
                </div>
              )}
              {task?.state === "cancelled" && (
                <p role="status">{copy.cancelled}</p>
              )}
              {session?.feedback && !activePath && (
                <p
                  className="vazhi-instruction"
                  role="status"
                  lang={session.feedback.language}
                  style={{ fontSize: session.preferences.text_size_px }}
                >
                  {session.feedback.text}
                </p>
              )}
              {!session && start}
              {session && !activePath && (
                <RequestInput
                  copy={copy}
                  interaction={interaction}
                  onSubmit={submit}
                  disabled={disabled}
                />
              )}
            </section>
            {!activePath && (
              <Shortcuts
                words={words}
                disabled={disabled}
                onChoose={startGoal}
              />
            )}
            {session && (
              <EndSession
                key={session.session_id}
                copy={copy}
                interaction={interaction}
                disabled={view.busy}
              />
            )}
          </>
        )}
        {page === "settings" && (
          <>
            <PageHeading
              title={words.settingsTitle}
              lead={words.settingsLead}
            />
            {session ? (
              <SettingsPanel
                value={session.preferences}
                copy={copy}
                words={words}
                disabled={disabled}
                onChange={interaction.changePreferences}
              />
            ) : (
              start
            )}
            <div className="vazhi-actions">
              <Link className="vazhi-button" to={activePath ?? "/assistant"}>
                {activePath ? words.currentTask : words.back}
              </Link>
            </div>
          </>
        )}
        {page === "recording" && (
          <>
            <PageHeading
              title={words.recordingTitle}
              lead={
                task?.voice_commands?.length
                  ? words.recordingCommand
                  : words.recordingLead
              }
            />
            {session ? (
              <RecordingInput
                key={session.session_id}
                session={session}
                copy={copy}
                words={words}
                destination={activePath ?? "/assistant"}
                busy={view.busy}
                disabled={disabled}
                interaction={interaction}
                onSubmit={submit}
                onCommand={() => {
                  onReply(words.commandSent);
                  setFollow(after(session, true));
                }}
              />
            ) : (
              <section className="vazhi-card">
                {start}
                <Link className="vazhi-button" to="/assistant">
                  {words.back}
                </Link>
              </section>
            )}
            {!activePath && session?.feedback && (
              <p
                className="vazhi-instruction"
                role="status"
                lang={session.feedback.language}
                style={{ fontSize: session.preferences.text_size_px }}
              >
                {session.feedback.text}
              </p>
            )}
          </>
        )}
        {(page === "guidance" || page === "completion") && session && task && (
          <>
            <PageHeading
              title={
                page === "completion"
                  ? words.completionTitle
                  : words.guidanceTitle
              }
              lead={
                page === "completion"
                  ? words.completionLead
                  : words.guidanceLead
              }
            />
            {task.state === "active" && (
              <button
                className="vazhi-pip-launch"
                onClick={() => onOpenExternal(task.workflow_id)}
              >
                {task.workflow_id === "gmail.send_email"
                  ? copy.openGmail
                  : copy.openMaps}
              </button>
            )}
            <TaskPanel
              key={task.task_id}
              task={task}
              session={session}
              copy={copy}
              interaction={interaction}
              onReply={onReply}
              disabled={disabled}
              completion={page === "completion"}
            />
          </>
        )}
        {page === "success" && session && task && (
          <section className="vazhi-card vazhi-tinted vazhi-success">
            <span className="vazhi-success-mark" aria-hidden="true">
              ✓
            </span>
            <PageHeading title={words.successTitle} lead={words.successLead} />
            <p className="vazhi-task">
              {taskName(task, copy)} <span>{copy.completed}</span>
            </p>
            <TaskProgress task={task} language={lang} copy={copy} />
            {task.instruction && (
              <p
                className="vazhi-instruction"
                lang={task.instruction.language}
                style={{ fontSize: session.preferences.text_size_px }}
              >
                {task.instruction.text}
              </p>
            )}
            <div className="vazhi-actions">
              <Link
                className={`vazhi-button ${view.canRetry ? "" : "vazhi-primary"}`}
                to="/assistant"
                onClick={interaction.interrupt}
              >
                {words.another}
              </Link>
              {task.instruction && (
                <button disabled={disabled} onClick={interaction.speakCurrent}>
                  {copy.listen}
                </button>
              )}
              <Link
                className="vazhi-button"
                to="/"
                onClick={interaction.interrupt}
              >
                {words.home}
              </Link>
            </div>
          </section>
        )}
        {session && lastReply && page !== "home" && page !== "settings" && (
          <div className="vazhi-last">
            <strong>{copy.last}</strong>
            <p>{lastReply}</p>
          </div>
        )}
      </main>
    </div>
  );
}

function PageHeading({ title, lead }: { title: string; lead: string }) {
  return (
    <div className="vazhi-page-heading">
      <h1>{title}</h1>
      <p>{lead}</p>
    </div>
  );
}

function Shortcuts({
  words,
  disabled,
  onChoose,
}: {
  words: ProductCopy;
  disabled: boolean;
  onChoose: (goal: string) => Promise<void>;
}) {
  return (
    <section className="vazhi-shortcuts" aria-labelledby="vazhi-choices">
      <h2 id="vazhi-choices">{words.choices}</h2>
      <div className="vazhi-shortcut-grid">
        {[
          [words.email, words.emailText, words.emailAction, "send email", "✉"],
          [
            words.directions,
            words.directionsText,
            words.directionsAction,
            "bus route",
            "⌖",
          ],
        ].map(([title, text, label, goal, glyph]) => (
          <article className="vazhi-card" key={goal}>
            <h3>
              <span aria-hidden="true">{glyph}</span> {title}
            </h3>
            <p>{text}</p>
            <button disabled={disabled} onClick={() => void onChoose(goal)}>
              {label}
            </button>
          </article>
        ))}
      </div>
    </section>
  );
}

function issueText(copy: AssistantCopy, issue: Issue) {
  if (issue === "session_unavailable") return copy.expired;
  if (issue === "stale_state") return copy.updated;
  if (issue === "session_mutation_limit") return copy.exhausted;
  return copy.problem;
}
