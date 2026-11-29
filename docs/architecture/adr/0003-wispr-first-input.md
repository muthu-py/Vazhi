# ADR-0003 · Wispr-first voice input

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 157–162, 189–197, 246–256, 293. **Related decisions.** HLD-03/06, TS-03, SC-01/08.

## Context

Wispr Flow runs on the Windows host and can type into a focused field in Vazhi or another application.

## Problem

Use real voice input while retaining user review, supporting key-free startup and respecting provider boundaries.

## Decision drivers

User control, accessibility, existing host capability, optional recognition fallback.

## Alternatives considered

Mandatory browser speech recognition, Whisper/cloud transcription and host Wispr through standard input.

## Decision

Use user-operated host Wispr as primary input. Consume standard input events and explicit submission. Support manual typing.

## Rationale

Vazhi can work with inserted text without a Wispr SDK, direct audio access or external-field content.

## Positive consequences

Simple integration path with text review and separate host/application ownership.

## Negative consequences and trade-offs

Host installation, account availability, language accuracy and app focus require real-device testing. Browser fallback availability varies.

## Implementation implications

Voice Input handles temporary text and user submission. Dictation Assistance gives instructions for external fields only.

## Current implementation status

Host voice features are planned. The foundation starts independently.

## Future evolution

Evaluate approved browser fallback, bundled audio and alternative speech providers when justified.

## Related requirements and decisions

FR-02, FR-11, NFR-10.02, SC-08. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
