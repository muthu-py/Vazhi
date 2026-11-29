# Manual testing strategy

These protocols are planned and await functional implementation. For each run record Windows and browser versions, device voice availability, app locale, zoom, verified evidence, deviations and which controls were used. Obtain consent for observations. Keep test artifacts free of credentials and personal content.

| Protocol | Steps and expected observations |
| --- | --- |
| Windows host | Start a clean local Compose stack, verify one published port, check startup without an env file, run both supported browsers or document the actual matrix |
| Wispr input | Activate host Wispr on a focused Vazhi input, inspect insertion, correct the text and explicitly submit; check manual fallback when Wispr is unavailable |
| Wispr external field | Focus each approved Gmail/Maps field, dictate benign test content and confirm the text stays in the external app until the user separately reports completion |
| English, Tamil and Hindi TTS | Enumerate installed browser voices, check pronunciation and speed, repeat and interrupt, and exercise missing voice/text fallback |
| Tanglish and Hinglish | Use representative utterances with different speakers and noise levels; observe transcription, correction, ambiguity handling and alias coverage |
| Real Gmail | With a test account and consented destination, run compose/review/send, user confirmation and known recovery; confirm that Vazhi does not receive private contents unnecessarily |
| Real Google Maps | Use non-sensitive origins/destinations and known transit options, user confirmation, no-route and ambiguous-place cases |
| Accessibility and elderly usability | Try keyboard, zoom to 200%, screen reader, large controls, contrast, text/speech equivalence and reduced motion; observe consented participants handling errors and repeating tasks independently |

See the [requirements](../requirements/requirements-traceability.md), [use cases](../requirements/use-cases.md) and [manual run records](../../tests/manual/README.md).
