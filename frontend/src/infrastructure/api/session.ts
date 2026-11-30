export type Language = "en-IN" | "ta-IN" | "hi-IN";
export type Control = "pause" | "resume" | "cancel" | "repeat" | "help";
export interface Preferences {
  language: Language;
  speech_speed: number;
  text_size_px: number;
  high_contrast: boolean;
}
export interface Guidance {
  text: string;
  language: Language;
}
export interface TaskProgress {
  current_step: number;
  completed_steps: number;
  total_steps: number;
}
export interface Task {
  task_id: string;
  workflow_id: string;
  workflow_version: number;
  state: "active" | "paused" | "completed" | "cancelled";
  current_step_id: string;
  instruction: Guidance | null;
  confirmation_prompt: Guidance | null;
  expected_response_id: string | null;
  available_actions: Control[];
  recovery_trigger_ids: string[];
  dictation_cues?: Guidance[];
  voice_commands?: string[];
  progress?: TaskProgress;
  verification: {
    status: "sufficient" | "insufficient" | "uncertain" | "failed";
    provenance: "user_reported";
    matched_trigger_id: string | null;
  } | null;
}
export interface Session {
  session_id: string;
  created_at: string;
  idle_timeout_seconds: number;
  state_version: number;
  preferences: Preferences;
  task: Task | null;
  feedback: Guidance | null;
  pending_question: {
    kind: "goal_parameter" | "goal_ambiguity" | "confirmation";
    identifier: string;
  } | null;
}
export interface SessionAccess {
  id: string;
  token: string;
}
interface TaskContext {
  task_id: string;
  step_id: string;
}
export type Report =
  | { evidence_kind: "uncertain" }
  | {
      evidence_kind: "outcome_reported" | "recovery_trigger_reported";
      identifier: string;
    };
type Input =
  | { kind: "text"; text: string; context?: TaskContext }
  | ({ kind: "report"; context: TaskContext } & Report);
export type Mutation = {
  interaction_id: string;
  expected_state_version: number;
} & ({ input: Input } | { preferences: Preferences });
export type Issue =
  | "network"
  | "invalid_response"
  | "session_unavailable"
  | "stale_state"
  | "interaction_conflict"
  | "session_mutation_limit"
  | "invalid_request"
  | "server_error";

export class SessionFailure extends Error {
  constructor(public readonly issue: Issue) {
    super(issue);
  }
}
const languages = ["en-IN", "ta-IN", "hi-IN"];
const controls = ["pause", "resume", "cancel", "repeat", "help"];
function record(
  value: unknown,
  fields?: number,
): value is Record<string, unknown> {
  return (
    typeof value === "object" &&
    value !== null &&
    !Array.isArray(value) &&
    (fields === undefined || Object.keys(value).length === fields)
  );
}
function version(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= 0;
}
function oneOf(value: unknown, choices: readonly string[]) {
  return typeof value === "string" && choices.includes(value);
}
function isPreferences(value: unknown): value is Preferences {
  return (
    record(value, 4) &&
    oneOf(value.language, languages) &&
    typeof value.speech_speed === "number" &&
    value.speech_speed >= 0.7 &&
    value.speech_speed <= 1.2 &&
    [22, 26, 30].some((size) => size === value.text_size_px) &&
    typeof value.high_contrast === "boolean"
  );
}
function guidance(value: unknown) {
  return (
    value === null ||
    (record(value, 2) &&
      typeof value.text === "string" &&
      oneOf(value.language, languages))
  );
}
function isProgress(value: unknown, state: unknown) {
  if (!record(value, 3)) return false;
  const { current_step, completed_steps, total_steps } = value;
  return (
    version(current_step) &&
    version(completed_steps) &&
    version(total_steps) &&
    current_step >= 1 &&
    current_step <= total_steps &&
    (state === "completed"
      ? current_step === total_steps && completed_steps === total_steps
      : completed_steps === current_step - 1)
  );
}
function isTask(value: unknown) {
  if (value === null) return true;
  if (
    !record(value) ||
    !record(
      value,
      11 +
        Number(Object.hasOwn(value, "dictation_cues")) +
        Number(Object.hasOwn(value, "voice_commands")) +
        Number(Object.hasOwn(value, "progress")),
    )
  )
    return false;
  const verification = value.verification;
  return (
    typeof value.task_id === "string" &&
    typeof value.workflow_id === "string" &&
    version(value.workflow_version) &&
    oneOf(value.state, ["active", "paused", "completed", "cancelled"]) &&
    typeof value.current_step_id === "string" &&
    (value.progress === undefined || isProgress(value.progress, value.state)) &&
    guidance(value.instruction) &&
    guidance(value.confirmation_prompt) &&
    (value.expected_response_id === null ||
      typeof value.expected_response_id === "string") &&
    Array.isArray(value.available_actions) &&
    value.available_actions.every((item: unknown) => oneOf(item, controls)) &&
    Array.isArray(value.recovery_trigger_ids) &&
    value.recovery_trigger_ids.every(
      (item: unknown) => typeof item === "string",
    ) &&
    (value.dictation_cues === undefined ||
      (Array.isArray(value.dictation_cues) &&
        value.dictation_cues.every(
          (cue: unknown) => cue !== null && guidance(cue),
        ))) &&
    (value.voice_commands === undefined ||
      (Array.isArray(value.voice_commands) &&
        value.voice_commands.every(
          (item: unknown) => typeof item === "string",
        ))) &&
    (verification === null ||
      (record(verification, 3) &&
        verification.provenance === "user_reported" &&
        oneOf(verification.status, [
          "sufficient",
          "insufficient",
          "uncertain",
          "failed",
        ]) &&
        (verification.matched_trigger_id === null ||
          typeof verification.matched_trigger_id === "string")))
  );
}
function isSession(value: unknown): value is Session {
  if (!record(value, 8)) return false;
  const question = value.pending_question;
  return (
    typeof value.session_id === "string" &&
    typeof value.created_at === "string" &&
    version(value.idle_timeout_seconds) &&
    version(value.state_version) &&
    isPreferences(value.preferences) &&
    isTask(value.task) &&
    guidance(value.feedback) &&
    (question === null ||
      (record(question, 2) &&
        typeof question.identifier === "string" &&
        oneOf(question.kind, [
          "goal_parameter",
          "goal_ambiguity",
          "confirmation",
        ])))
  );
}

export function createSessionClient(
  request: typeof fetch = globalThis.fetch,
  base = "/api/v1/sessions",
) {
  async function send(
    method: string,
    tail: string,
    access?: SessionAccess,
    data?: unknown,
  ): Promise<unknown> {
    const url =
      base + (access ? `/${encodeURIComponent(access.id)}` : "") + tail;
    const headers: Record<string, string> = {};
    if (access) headers.Authorization = `Bearer ${access.token}`;
    if (data !== undefined) headers["Content-Type"] = "application/json";
    let response: Response;
    try {
      response = await request(url, {
        method,
        headers,
        redirect: "error",
        cache: "no-store",
        signal: AbortSignal.timeout(12000),
        ...(data === undefined ? {} : { body: JSON.stringify(data) }),
      });
    } catch {
      throw new SessionFailure("network");
    }
    if (response.status === 204 && method === "DELETE") return null;
    if (response.ok && method === "DELETE")
      throw new SessionFailure("invalid_response");
    const parsed: unknown = await response.json().catch(() => null);
    if (response.ok) return parsed;
    if (access && (response.status === 401 || response.status === 404))
      throw new SessionFailure("session_unavailable");
    if (response.status === 409 && record(parsed)) {
      if (
        parsed.code === "stale_state" ||
        parsed.code === "invalid_task_context"
      )
        throw new SessionFailure("stale_state");
      if (
        parsed.code === "interaction_conflict" ||
        parsed.code === "session_mutation_limit"
      )
        throw new SessionFailure(parsed.code);
    }
    throw new SessionFailure(
      response.status < 500 ? "invalid_request" : "server_error",
    );
  }
  return {
    async open() {
      const data = await send("POST", "", undefined, {});
      if (
        !record(data) ||
        !isSession(data.session) ||
        typeof data.access_token !== "string" ||
        !data.access_token
      ) {
        throw new SessionFailure("invalid_response");
      }
      return {
        access: { id: data.session.session_id, token: data.access_token },
        session: data.session,
      };
    },
    async read(access: SessionAccess) {
      const session = await send("GET", "", access);
      if (!isSession(session) || session.session_id !== access.id)
        throw new SessionFailure("invalid_response");
      return session;
    },
    async terminate(access: SessionAccess) {
      if ((await send("DELETE", "", access)) !== null)
        throw new SessionFailure("invalid_response");
    },
    async interact(
      access: SessionAccess,
      mutation: Mutation & { input: Input },
    ) {
      const data = await send("POST", "/interactions", access, mutation);
      if (
        !record(data) ||
        data.interaction_id !== mutation.interaction_id ||
        !isSession(data.session) ||
        data.session.session_id !== access.id
      ) {
        throw new SessionFailure("invalid_response");
      }
      return data.session;
    },
    async updatePreferences(
      access: SessionAccess,
      mutation: Mutation & { preferences: Preferences },
    ) {
      const data = await send("PUT", "/preferences", access, mutation);
      if (
        !record(data) ||
        !version(data.state_version) ||
        !isPreferences(data.preferences)
      )
        throw new SessionFailure("invalid_response");
      return {
        state_version: data.state_version,
        preferences: data.preferences,
      };
    },
  };
}

export type SessionClient = ReturnType<typeof createSessionClient>;
