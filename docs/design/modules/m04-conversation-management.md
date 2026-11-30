# M04 · Conversation Management

**Status:** P0 policy accepted after implementation and independent validation. Session/API wiring and end-to-end parameter clarification remain work item 10 and its approved contracts.

## Responsibility and boundaries

M04 owns typed turn context, deterministic classification, and routing proposals. Session owns persistence and coordinated commits. M05 interprets new goals, M08 applies typed task controls and remains the only authority for task progression, M09 evaluates task evidence during Session coordination, and M10 owns user-facing guidance. M04 does not retain submitted utterances, log them, evaluate evidence, or control Gmail/Maps.

The public contract is in `backend/src/vazhi/modules/conversation/public.py`. `ConversationState` stores only an optional typed pending question. `ConversationContext` receives the current task projection, expected task revision, and language for the turn. `ConversationResult` returns a classification, routing decision, and only the typed goal/task result or confirmation answer needed by the coordinator.

## Turn handling

1. Normalize the explicit submitted string with Unicode NFKC, case folding, and punctuation/whitespace normalization.
2. Match whole curated control aliases. M04 routes typed pause/resume/cancel/repeat/help controls through the injected M08 public contract; M08 returns the candidate task result.
3. Recognize questions without changing pending state. Interpret yes/no aliases as confirmation only while a typed confirmation question is pending; return affirmative/negative as a typed enum.
4. Route a reply to a pending goal question to Session as a clarification response without copying the reply into M04 state/result. Clear pending state only after the exact typed question has been resolved.
5. Route ordinary active-task responses to Session for M09/M08 handling. A paused task does not accept an ordinary task response.
6. Send a new turn without task/question context through the injected M05 goal-understanding public callable. Return matched goals to Session/M08 for task initialization; preserve only canonical question type/identifier for clarification.

Aliases are an explicit curated set for English, Tamil, Hindi, Tanglish, and Hinglish. Unknown/ambiguous turns do not produce controls or progression. The module does not perform fuzzy matching, translation, or open-ended AI interpretation. No REST API, session repository, concurrency/replay, or bootstrap wiring is included here.

## Verification

Focused conversation tests cover M05 routing outcomes, contextual confirmation, multilingual aliases, pending-question lifecycle, task control delegation, paused/active behavior, collaborator errors, and input/state privacy. See the [M04 implementation report](../../development/iteration-1/reports/09-m04-implementation.md). Session/API integration and end-to-end parameter continuation are not tested in this module item.
