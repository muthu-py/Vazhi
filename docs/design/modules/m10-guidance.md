# M10 · Guidance implementation notes

**Plan:** [Approved Draft 0.2](../../development/iteration-1/module-plans/07-m10-guidance.md) · **Status:** Accepted after independent code/contract validation and owner acceptance.

M10 exposes an immutable `GuidanceRequest`, `GuidanceInstruction`, supported guidance/action/variant enums, typed request/template errors, and `render_guidance` through `public.py`. Requests carry M14's language and optional expected response identifier; M06 action keys and M11 field/action enums constrain the supported inputs.

The renderer selects one static English, Tamil or Hindi UTF-8 template. Missing translations fall back to the corresponding English key and report `en-IN`. `ACTION`, `RECOVERY`, `CLARIFICATION`, `COMPLETION` and one `DICTATION` action each return one instruction. Simplified wording is selected by variant; repeat is a stateless re-render. Only fixed localized field labels are interpolated. No external-app content, task mutation, speech playback, provider, or endpoint is involved.

P0 FR-10.01–10.06 are implemented and accepted. FR-10.07 remains deferred until an approved verbosity preference exists; FR-10.08 remains deferred. The owner supplied revised Tamil/Hindi copy after offering native-speaker review; independent linguistic and pronunciation validation was not performed. M11/M14 validation and M08/session integration are still pending, so no end-to-end caller mapping has been verified. M08 integration is downstream and does not block M10 acceptance.
