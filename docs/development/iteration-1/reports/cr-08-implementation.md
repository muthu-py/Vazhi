# CR-08 Windows validation preparation

The [approved plan](../work-item-plans/cr-08-manual-preparation.md) prepared the [operator checklist](../wi16-windows-checklist.md) and updated the [WI16 checkpoint](../work-item-plans/16-real-application-workflow-validation.md#execution-checkpoint). The checklist covers seven product routes, real Gmail and Maps outcomes, host Wispr, microphone, audible English/Tamil/Hindi, settings, accessibility and fallback checks. It asks for environment details and redacted observations only.

The production-mode local stack exposes the frontend and same-origin Session API at port 23012. CR-07 confirmed both services healthy, readiness returning ready, the backend without a host port, and 14 live browser cases passing. The repository root had no `.env`. [Open corrected Vazhi](http://127.0.0.1:23012/)

**PASS for operator preparation.** The local deployment and evidence templates are ready. **NOT TESTED** for real operator results. WI16 remains **BLOCKED** pending the manual checks, WI17–WI19 remain **NOT STARTED**, and final MVP acceptance is open.
