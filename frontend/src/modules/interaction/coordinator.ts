import type { QueryClient } from "@tanstack/react-query";
import { SessionFailure } from "@/infrastructure/api/session";
import type {
  Control,
  Issue,
  Mutation,
  Preferences,
  Report,
  Session,
  SessionAccess,
  SessionClient,
} from "@/infrastructure/api/session";
import type { SpeechController } from "@/modules/speech_synthesis";
import { matchesVoiceCommand } from "@/modules/voice_input";

export interface InteractionSnapshot {
  busy: boolean;
  session: Session | null;
  issue: Issue | null;
  canRetry: boolean;
}

export function createInteraction(
  query: QueryClient,
  transport: SessionClient,
  audio: Pick<SpeechController, "speak" | "cancel">,
  newId: () => string = () => crypto.randomUUID(),
) {
  const subscribers = new Set<() => void>();
  const key = ["vazhi", "session"];
  query.setQueryDefaults(key, { gcTime: Infinity });
  let access: SessionAccess | null = null;
  let pending: Mutation | null = null;
  let generation = 0;
  let state: InteractionSnapshot = {
    busy: false,
    session: null,
    issue: null,
    canRetry: false,
  };

  function publish(busy: boolean, issue: Issue | null = null) {
    state = {
      busy,
      issue,
      session: query.getQueryData<Session>(key) ?? null,
      canRetry: pending !== null && !busy,
    };
    subscribers.forEach((listener) => listener());
  }

  function clear(issue: Issue | null = null) {
    generation += 1;
    access = null;
    pending = null;
    audio.cancel();
    query.removeQueries({ queryKey: key, exact: true });
    publish(false, issue);
  }

  function apply(session: Session) {
    const current = query.getQueryData<Session>(key);
    if (
      current &&
      (session.session_id !== current.session_id ||
        session.state_version <= current.state_version)
    )
      return false;
    query.setQueryData(key, session);
    return true;
  }

  function speak(session: Session) {
    if (session.task?.state === "paused" || session.task?.state === "cancelled")
      return;
    const instruction = session.feedback ?? session.task?.instruction;
    if (instruction)
      audio.speak({ ...instruction, rate: session.preferences.speech_speed });
  }

  function issueOf(error: unknown): Issue {
    return error instanceof SessionFailure ? error.issue : "server_error";
  }

  function fail(error: unknown) {
    const issue = issueOf(error);
    if (issue === "session_unavailable") clear(issue);
    else publish(false, issue);
  }

  async function open() {
    if (access || state.busy) return;
    const epoch = ++generation;
    publish(true);
    try {
      const opened = await transport.open();
      if (epoch !== generation) return;
      access = opened.access;
      apply(opened.session);
      publish(false);
    } catch (error) {
      if (epoch === generation) fail(error);
    }
  }

  async function refresh() {
    if (!access || state.busy) return;
    const epoch = generation;
    publish(true);
    try {
      const session = await transport.read(access);
      if (epoch !== generation) return;
      apply(session);
      publish(false);
    } catch (error) {
      if (epoch === generation) fail(error);
    }
  }

  async function terminate() {
    if (!access || state.busy) return;
    const epoch = generation;
    audio.cancel();
    publish(true);
    try {
      await transport.terminate(access);
      if (epoch === generation) clear();
    } catch (error) {
      if (epoch === generation) fail(error);
    }
  }

  async function retry() {
    if (!access || !pending || state.busy) return;
    const currentAccess = access;
    const mutation = pending;
    const epoch = generation;
    publish(true);
    try {
      if ("input" in mutation) {
        const next = await transport.interact(currentAccess, mutation);
        if (epoch !== generation) return;
        if (apply(next)) speak(next);
      } else {
        const next = await transport.updatePreferences(currentAccess, mutation);
        if (epoch !== generation) return;
        const current = query.getQueryData<Session>(key);
        if (current) apply({ ...current, ...next });
      }
      pending = null;
      publish(false);
    } catch (error) {
      if (epoch !== generation) return;
      const issue = issueOf(error);
      if (
        issue !== "network" &&
        issue !== "server_error" &&
        issue !== "invalid_response"
      ) {
        pending = null;
      }
      if (issue === "stale_state") {
        try {
          const next = await transport.read(currentAccess);
          if (epoch !== generation) return;
          apply(next);
          publish(false, issue);
        } catch (refreshError) {
          if (epoch === generation) fail(refreshError);
        }
      } else fail(error);
    }
  }

  function context() {
    const task = state.session?.task;
    if (!task || (task.state !== "active" && task.state !== "paused"))
      return undefined;
    return { task_id: task.task_id, step_id: task.current_step_id };
  }

  function queue(
    data:
      | Omit<
          Extract<Mutation, { input: unknown }>,
          "interaction_id" | "expected_state_version"
        >
      | { preferences: Preferences },
  ) {
    if (!access || !state.session || state.busy || pending) return false;
    const version = state.session.state_version;
    pending = {
      ...data,
      interaction_id: newId(),
      expected_state_version: version,
    };
    audio.cancel();
    void retry();
    return true;
  }

  return {
    getSnapshot: () => state,
    subscribe(listener: () => void) {
      subscribers.add(listener);
      return () => {
        subscribers.delete(listener);
      };
    },
    open,
    refresh,
    terminate,
    retry,
    submit(text: string) {
      return queue({ input: { kind: "text", text, context: context() } });
    },
    submitVoice(text: string, captured: Session) {
      const allowed = captured.task?.voice_commands;
      if (
        state.session !== captured ||
        !allowed ||
        !matchesVoiceCommand(text, allowed)
      )
        return false;
      return queue({ input: { kind: "text", text, context: context() } });
    },
    control(control: Control) {
      if (!state.session?.task?.available_actions.includes(control))
        return false;
      return queue({
        input: { kind: "text", text: control, context: context() },
      });
    },
    report(report: Report) {
      const active = context();
      return active && state.session?.task?.state === "active"
        ? queue({ input: { kind: "report", context: active, ...report } })
        : false;
    },
    changePreferences(preferences: Preferences) {
      return queue({ preferences: { ...preferences } });
    },
    interrupt: () => audio.cancel(),
    speakCurrent() {
      if (state.session && !state.busy) speak(state.session);
    },
    speakCue(index: number) {
      const session = state.session;
      const cue = session?.task?.dictation_cues?.[index];
      if (session && cue && session.task?.state === "active" && !state.busy) {
        audio.speak({ ...cue, rate: session.preferences.speech_speed });
      }
    },
    dispose() {
      subscribers.clear();
      clear();
    },
  };
}

export type Interaction = ReturnType<typeof createInteraction>;
