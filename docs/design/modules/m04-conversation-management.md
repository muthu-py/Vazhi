# M04 · Conversation Management

The owner accepted the P0 standalone policy. Item 10 implements and verifies Session/API wiring and Maps parameter clarification. [Item 10 validation](../../development/iteration-1/reports/10-session-and-rest-api-validation.md)

## Responsibility and boundaries

M04 owns typed turn context, deterministic classification, and routing proposals. Session owns persistence and coordinated commits. M05 interprets new goals, M08 applies typed task controls and remains the only authority for task progression, M09 evaluates task evidence during Session coordination, and M10 owns user-facing guidance. M04 does not retain submitted utterances, log them, evaluate evidence, or control Gmail/Maps.

The public contract is in `backend/src/vazhi/modules/conversation/public.py`. `ConversationState` stores only an optional typed pending question. `ConversationContext` receives the current task projection, expected task revision, and language for the turn. `ConversationResult` returns a classification, routing decision, and only the typed goal/task result or confirmation answer needed by the coordinator.

## Turn handling

1. Normalize the explicit submitted string with Unicode NFKC, case folding, and punctuation/whitespace normalization.
2. Match whole curated control aliases. M04 routes typed pause/resume/cancel/repeat/help controls through the injected M08 public contract; M08 returns the candidate task result.
3. Recognize questions without changing pending state. Interpret yes/no aliases as confirmation only while a typed confirmation question is pending; return affirmative/negative as a typed enum.
4. Use the configured M05 resolver for a pending parameter. A single valid destination can resolve the Maps goal and an explicit supported goal can replace it. Preserve the typed pending question for invalid or ambiguous replies. Pass the typed goal transiently to M08 and commit the resolved conversation state after a successful start.
5. Route ordinary active-task responses to Session for M09/M08 handling. A paused task does not accept an ordinary task response.
6. Send a new turn without task/question context through the injected M05 goal-understanding public callable. Return matched goals to Session/M08 for task initialization; preserve only canonical question type/identifier for clarification.

Aliases are an explicit curated set for English, Tamil, Hindi, Tanglish, and Hinglish. Unknown/ambiguous turns do not produce controls or progression. The module does not perform fuzzy matching, translation, or open-ended AI interpretation. No REST API, session repository, concurrency/replay, or bootstrap wiring is included here.

## Verification

Focused conversation tests cover M05 routing outcomes, contextual confirmation, multilingual aliases, pending-question lifecycle, task control delegation, paused and active behavior, collaborator errors, and input/state privacy. Item 10 verifies parameter continuation and confirmation binding through REST. [M04 implementation report](../../development/iteration-1/reports/09-m04-implementation.md) · [Item 10 implementation report](../../development/iteration-1/reports/10-session-and-rest-api-implementation.md)
