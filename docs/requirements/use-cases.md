# Planned functional use cases

## UC-01 · Send an email in Gmail

**Preconditions.** The real Gmail site is reachable. The user signs into their own account independently and has the recipient address. **Main flow.** The user submits a supported goal. Vazhi gives a single instruction at a time to open Gmail, compose, address the email, enter subject and message, review the details, and operate Send. The user can dictate into external fields with host Wispr and confirms progress after each required action. **Exceptions.** Clarify ambiguous goals, help the user recover from a reported mistake, and ask the user to stop or cancel if the site or intended recipient cannot be confirmed. **Completion.** The user reports seeing Gmail's sent confirmation. **Status.** Planned P0.

## UC-02 · Obtain public transport directions in Google Maps

**Preconditions.** The real Maps site is accessible and relevant transit data is available. The user knows the destination and can identify a starting location. **Main flow.** Clarify the destination if necessary, guide the user through selecting it, opening Directions, entering an origin and choosing public transit. All external inputs and selections are performed by the user. **Exceptions.** Ask which place was intended, explain unavailable transport results without inventing routes, and offer repeat or cancellation. **Completion.** The user reports that public transport route options are visible. **Status.** Planned P0.

## UC-03 · Assistance and recovery

**Preconditions.** A supported task is active and the user can submit speech-derived or typed text or use available controls. **Main flow.** Interpret confirmations in context. Repeat reissues guidance without advancing. Help or a report of difficulty selects a predefined clarification or recovery path. Pause suspends progression, resume restores the current step, and cancel ends the task. A next-instruction request respects current verification needs. **Exceptions.** Ambiguous, invalid, stale or duplicate input cannot accidentally advance a step. **Completion.** The task remains consistent and the user receives the next applicable instruction or a clear termination acknowledgement. **Status.** Planned P0.

Examples from p. 302 include Done / Panniten / Ho gaya, Say again / Marubadiyum sollunga / Phir se bolo, and I'm stuck / Enakku puriyala / Samajh nahi aaya. Actual aliases and native-script equivalents require module design and validation. Sources pp. 77–78 and 301–302. See [functional requirements](functional-requirements.md).
