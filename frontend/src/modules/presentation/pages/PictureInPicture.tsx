import {
  createContext,
  useContext,
  useEffect,
  useRef,
  useState,
  useSyncExternalStore,
} from "react";
import { createPortal } from "react-dom";
import type { ReactNode } from "react";
import type { Interaction } from "@/modules/interaction";
import { assistantCopy } from "../assistant-copy";
import { TaskProgress, recoveryLabel } from "./TaskPanel";
import { openGuidanceWindows } from "./picture-in-picture";

const PipContext = createContext<(workflow: string) => void>(() => {});
export const usePictureInPicture = () => useContext(PipContext);

export function PictureInPicture({
  interaction,
  children,
}: {
  interaction: Interaction;
  children: ReactNode;
}) {
  const view = useSyncExternalStore(
    interaction.subscribe,
    interaction.getSnapshot,
  );
  const session = view.session;
  const task = session?.task;
  const copy = assistantCopy[session?.preferences.language ?? "en-IN"];
  const [container, setContainer] = useState<HTMLDivElement | null>(null);
  const [unavailable, setUnavailable] = useState(false);
  const [blocked, setBlocked] = useState(false);
  const pip = useRef<Window | null>(null);
  const url =
    task?.workflow_id === "gmail.send_email"
      ? "https://mail.google.com/"
      : "https://www.google.com/maps";

  useEffect(() => {
    if (!container) return;
    if (pip.current)
      pip.current.document.documentElement.lang =
        session?.preferences.language ?? "en-IN";
  }, [container, session?.preferences.language]);
  useEffect(() => {
    if (!container) return;
    const returned = () => pip.current?.close();
    document.addEventListener("pointerdown", returned);
    document.addEventListener("keydown", returned);
    return () => {
      document.removeEventListener("pointerdown", returned);
      document.removeEventListener("keydown", returned);
    };
  }, [container]);
  useEffect(() => {
    if (!container || task?.state !== "completed") return;
    const timer = window.setTimeout(() => pip.current?.close(), 600);
    return () => window.clearTimeout(timer);
  }, [container, task?.state]);
  useEffect(() => {
    if (container && (!task || task.state === "cancelled"))
      pip.current?.close();
  }, [container, task]);
  useEffect(() => () => pip.current?.close(), []);

  function open(workflow: string) {
    const destination =
      workflow === "gmail.send_email"
        ? "https://mail.google.com/"
        : "https://www.google.com/maps";
    const api = (
      window as Window & {
        documentPictureInPicture?: {
          requestWindow: (options: {
            width: number;
            height: number;
          }) => Promise<Window>;
        };
      }
    ).documentPictureInPicture;
    const result = openGuidanceWindows(
      destination,
      pip.current
        ? () => Promise.resolve(pip.current!)
        : api
          ? () => api.requestWindow({ width: 340, height: 220 })
          : undefined,
      window.open.bind(window),
    );
    setBlocked(result.blocked);
    if (!result.pip) {
      setUnavailable(true);
      return;
    }
    void result.pip
      .then((win) => {
        if (pip.current === win) return;
        for (const style of document.head.querySelectorAll(
          "style, link[rel='stylesheet']",
        )) {
          if (style instanceof HTMLLinkElement && style.sheet) {
            try {
              const copy = win.document.createElement("style");
              copy.textContent = Array.from(
                style.sheet.cssRules,
                (rule) => rule.cssText,
              ).join("\n");
              win.document.head.append(copy);
            } catch {
              win.document.head.append(style.cloneNode(true));
            }
          } else {
            win.document.head.append(style.cloneNode(true));
          }
        }
        win.document.title = "Vazhi guidance";
        win.document.documentElement.lang =
          session?.preferences.language ?? "en-IN";
        win.document.body.style.margin = "0";
        const node = win.document.createElement("div");
        win.document.body.append(node);
        win.addEventListener(
          "pagehide",
          () => {
            if (pip.current === win) {
              pip.current = null;
              setContainer(null);
            }
          },
          { once: true },
        );
        pip.current = win;
        setContainer(node);
        setUnavailable(false);
      })
      .catch(() => setUnavailable(true));
  }

  const response = task?.state === "active" ? task.expected_response_id : null;
  const guidance = session?.feedback ?? task?.instruction;
  return (
    <PipContext.Provider value={open}>
      {children}
      {task && (unavailable || blocked) && (
        <div className="vazhi-assistant vazhi-pip-notice" role="status">
          {unavailable && <p>{copy.pipUnavailable}</p>}
          {blocked && (
            <p>
              {copy.externalBlocked}{" "}
              <a href={url} target="_blank" rel="noopener noreferrer">
                {copy.openSite}
              </a>
            </p>
          )}
        </div>
      )}
      {container &&
        session &&
        task &&
        createPortal(
          <div
            className="vazhi-assistant vazhi-floating"
            data-contrast={
              session.preferences.high_contrast ? "high" : "standard"
            }
          >
            <main
              className="vazhi-floating-panel"
              aria-label={copy.floatingTitle}
            >
              <header className="vazhi-floating-header">
                <h1 translate="no">Vazhi</h1>
                <span>{view.busy ? copy.working : copy[task.state]}</span>
              </header>
              <TaskProgress
                task={task}
                language={session.preferences.language}
                copy={copy}
              />
              {task.state === "completed" ? (
                <p role="status" className="vazhi-floating-instruction">
                  ✓ {guidance?.text ?? copy.success}
                </p>
              ) : (
                <>
                  {view.issue && <p role="alert">{copy.problem}</p>}
                  <p
                    className="vazhi-floating-instruction"
                    lang={guidance?.language ?? session.preferences.language}
                    style={{ fontSize: session.preferences.text_size_px }}
                    aria-live="polite"
                  >
                    {guidance?.text ?? copy.waiting}
                  </p>
                  <div className="vazhi-actions">
                    {response && (
                      <button
                        disabled={
                          view.busy ||
                          view.canRetry ||
                          !task.progress ||
                          task.progress.current_step <= 1
                        }
                        onClick={() => interaction.submit("back")}
                      >
                        {copy.previousStep}
                      </button>
                    )}
                    {response && (
                      <button
                        className="vazhi-primary"
                        disabled={view.busy || view.canRetry}
                        onClick={() =>
                          interaction.report({
                            evidence_kind: "outcome_reported",
                            identifier: response,
                          })
                        }
                      >
                        {task.progress &&
                        task.progress.current_step < task.progress.total_steps
                          ? copy.nextStep
                          : copy.done}
                      </button>
                    )}
                    {guidance && task.state === "active" && (
                      <button
                        disabled={view.busy}
                        onClick={interaction.speakCurrent}
                      >
                        {copy.repeat}
                      </button>
                    )}
                    {task.available_actions
                      .filter(
                        (action) => action === "pause" || action === "resume",
                      )
                      .map((action) => (
                        <button
                          key={action}
                          disabled={view.busy || view.canRetry}
                          onClick={() => interaction.control(action)}
                        >
                          {copy[action]}
                        </button>
                      ))}
                    {view.canRetry && (
                      <button
                        disabled={view.busy}
                        onClick={() => void interaction.retry()}
                      >
                        {copy.retry}
                      </button>
                    )}
                    {view.issue && !view.canRetry && (
                      <button
                        disabled={view.busy}
                        onClick={() => void interaction.refresh()}
                      >
                        {copy.refresh}
                      </button>
                    )}
                  </div>
                  {response && (
                    <details className="vazhi-mistakes">
                      <summary>{copy.mistakes}</summary>
                      <div className="vazhi-actions">
                        <button
                          disabled={view.busy || view.canRetry}
                          onClick={() =>
                            interaction.report({ evidence_kind: "uncertain" })
                          }
                        >
                          {copy.unsure}
                        </button>
                        {task.recovery_trigger_ids.map((trigger) => (
                          <button
                            key={trigger}
                            disabled={view.busy || view.canRetry}
                            onClick={() =>
                              interaction.report({
                                evidence_kind: "recovery_trigger_reported",
                                identifier: trigger,
                              })
                            }
                          >
                            {recoveryLabel(copy, trigger)}
                          </button>
                        ))}
                      </div>
                    </details>
                  )}
                </>
              )}
              <button
                className="vazhi-pip-back"
                onClick={() => pip.current?.close()}
              >
                {copy.backToVazhi}
              </button>
            </main>
          </div>,
          container,
        )}
    </PipContext.Provider>
  );
}
