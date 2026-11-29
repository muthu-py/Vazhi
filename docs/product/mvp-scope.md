# MVP scope

**Status.** Future functional release. Iteration 0 has only technical startup and connectivity.

## Included

- **UC-01** guides the user through composing, reviewing and sending an email in real Gmail. The user controls credentials, address, subject, body and send.
- **UC-02** guides a search and public transport directions in real Google Maps, including origin and destination where needed.
- **UC-03** supports explicit confirmations, clarification, known recovery paths, repeat, help, pause, resume and cancel across both workflows.
- Host Wispr Flow is primary dictation. Manual text is the fallback. Browser speech synthesis reads concise guidance with equivalent visible text.
- Deterministic matching for supported goals, declarative workflow definitions and backend-authorized progression support repeatable behaviour. Users report the result; completion depends on that report.
- Initial language support uses configured Indian English, Tamil, Hindi, Tanglish and Hinglish inputs and localized instruction resources. Voice availability and code-mixed recognition require Windows device validation.

## Deferred and excluded

Screen sharing, OCR, automatic verification, generalized AI, personalization analytics, durable accounts, mobile or desktop-native overlays and additional workflows require separate design approval. Interim state is temporary. PostgreSQL is mandatory when durable product data is introduced. Browser recognition is a possible enhancement subject to availability.

User action is the product boundary for email, forms, payments and any consequential operation. The product uses actual third-party applications and standard input behaviour for Wispr. External layout, account, network and transit data availability remain outside Vazhi's control.

Sources pp. 75–81, 157–162 and 292–313. See [acceptance criteria](../requirements/acceptance-criteria.md) and [feature catalogue](feature-catalogue.md).
