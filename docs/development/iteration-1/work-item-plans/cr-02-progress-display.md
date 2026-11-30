# CR-02 supporting correction · Workflow completion bar

Version 0.1 · 2026-11-30. The owner requested a percentage completion bar while continuing the corrective sprint. The separate voice verification reviewer approved this plan under I1-DEV-07 and confirmed that only a genuinely completed task should show 100%.

M08 derives the current step and total from the validated M06 workflow. A task that has not reached the terminal completed state counts the steps preceding its current step as complete. A completed task counts every step. Pause holds the same projection. Recovery to an earlier step lowers the count accordingly. A cancelled task preserves partial progress. Expose an additive read-only `progress` projection on the task. Use no client workflow counters.

Presentation shows a labeled native progress element and a localized percentage. A successful final confirmation reaches 100%. Older API projections without progress omit the bar. This projection also lets the later seven-route UI distinguish a genuine final confirmation step from an ordinary step without recreating workflow details.

Test real API initialization, progression, recovery and completion, then verify accessible browser state and formatting. Backend progression authority remains unchanged.
