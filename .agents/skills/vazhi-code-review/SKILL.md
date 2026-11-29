---
name: vazhi-code-review
description: >-
  Defines Vazhi's systematic code and module-acceptance review procedure
  covering correctness, requirements compliance, Clean Architecture boundaries,
  security/privacy, accessibility, test adequacy, scope control, documentation
  accuracy, and actual verification evidence with Critical/High/Medium/Low
  classification. Use when reviewing code, tests, PRs, or approving module work.
---

# Vazhi Code Review

## Purpose

Provide a rigorous, evidence-backed engineering review gate that catches architectural drift, scope creep, accessibility/privacy regressions, weak tests, and unverified completion claims before work is accepted.

## When to Use

- Reviewing unit tests, integration tests, PR diffs, or module implementations.
- Performing final module acceptance alongside `verification-loop` and `vazhi-development-workflow`.
- Auditing repository state or deliverables before handover.

## Required Project References

- [AGENTS.md](../../../AGENTS.md) and [CONTRIBUTING.md](../../../CONTRIBUTING.md)
- [Requirements traceability](../../../docs/requirements/requirements-traceability.md) and [Acceptance criteria](../../../docs/requirements/acceptance-criteria.md)
- [Quality gates](../../../docs/testing/quality-gates.md) and [Test strategy](../../../docs/testing/test-strategy.md)
- [Module catalogue](../../../docs/architecture/module-catalogue.md) and [Module dependencies](../../../docs/architecture/module-dependencies.md)
- [System constraints](../../../docs/requirements/system-constraints.md)
- [Iteration 1 roadmap](../../../docs/development/iteration-1/iteration-1-plan.md), [Progress tracker](../../../docs/development/iteration-1/iteration-1-progress.md) and [Independent validation template](../../../docs/development/iteration-1/validation-report-template.md)

## Mandatory Constraints

1. **Evidence-backed independent verification:** Require actual results for applicable checks after the final edit. Review against the explicitly approved plan version and its requirement evidence. Use a different reviewer where practical and keep the validation verdict distinct from explicit human acceptance.
2. **Severity classification:** Classify every finding strictly as **Critical**, **High**, **Medium**, or **Low**:
   - **Critical:** Safety/privacy violation (autonomous external action, OTP/email logging, secret exposure), broken core functionality, unauthorized iteration/deferred feature implementation, or M08 state-authority bypass.
   - **High:** Clean Architecture/module boundary violation, missing user LLD approval, failing/missing tests for critical state transitions or edge cases, WCAG 2.2 AA / NFR-03 regression, or unverified claim reported as passed.
   - **Medium:** Moderate maintainability/DRY/SRP issue, incomplete error handling on non-critical path, missing doc/traceability update, or minor test gap.
   - **Low:** Minor naming, style, or non-blocking documentation clarity improvement.
3. **Actual vs. claimed status:** Cross-check files, approved plans, requirements, tests, reports and tracker entries. Use PASS, FAIL, NOT TESTED or NOT APPLICABLE (with rationale). Record blockers and flag material deviations lacking [informed approval](../../../docs/development/iteration-1/iteration-1-plan.md#deviation-detection-and-informed-approval).
4. **Review all 13 dimensions:**
   1. Functional correctness & state-machine invariants
   2. Approved requirement compliance (FR/NFR/SC IDs)
   3. Architecture, Clean Architecture layers, `public.py`/`index.ts`, & acyclic dependencies
   4. Security & privacy (CC01/CC02, no secrets/PII in logs or fixtures, key-free startup)
   5. Accessibility (NFR-03/NFR-04, WCAG 2.2 AA, elderly-first UX)
   6. Readability, maintainability, SOLID/SRP/KISS/YAGNI, & zero duplicated logic
   7. Error handling, stale/duplicate requests, timeouts, & edge cases
   8. Unit, integration, & contract test adequacy (covering failure paths, not just happy paths)
   9. Regression risks against existing features & Iteration 0 smoke checks
   10. Documentation & traceability accuracy
   11. Scope compliance (no unapproved Iteration 1+ or deferred module work)
   12. Unnecessary complexity, speculative abstractions, or unused dependencies
   13. Actual vs. claimed implementation & verification status

## Recommended Practices

- Check `git diff` / `git status` first to spot unintended edits, leftover debug files, or unrequested dependency additions.
- Verify backend coverage >= 80% on core application/domain logic (NFR-12.05) and frontend coverage >= 70% on core/application logic (NFR-12.06) once modules exist.
- Verify tests assert real behavioral guarantees and boundary failures (e.g., stale version, duplicate interaction ID, invalid confirmation) rather than trivial mocks.

## Execution Procedure

1. Inspect `git status` and changed files. Verify the approved plan version, human approval evidence, eligibility, accepted dependencies and authorized scope.
2. Evaluate the diff across all 13 review dimensions, citing exact `file:line` locations.
3. Run (or verify freshly executed outputs of) all applicable commands in [quality-gates.md](../../../docs/testing/quality-gates.md).
4. Cross-check docs, [requirements-traceability.md](../../../docs/requirements/requirements-traceability.md), and [project-status.md](../../../docs/development/project-status.md) against actual code and test evidence.
5. Record findings by severity, actual command evidence, limitations and an explicit readiness verdict for human acceptance. Link the independent report in the tracker and record acceptance only after explicit human approval.

## Validation Checklist

- [ ] All 13 review dimensions explicitly evaluated.
- [ ] Every finding has severity (`Critical`/`High`/`Medium`/`Low`), `file:line`, impact, and concrete fix.
- [ ] Quality gates executed after final edits (not stale runs or inspection-only claims).
- [ ] Scope, LLD approval, architecture boundaries, privacy/safety, and accessibility verified.
- [ ] Actual vs. claimed status verified against code and command outputs.

## Completion Criteria

- Review report delivered with severity-classified findings, verified command evidence, explicit limitations, and clear pass/block recommendation. Zero Critical or High findings remain unresolved before module acceptance.

## Prohibited Changes

- Approving or marking an implementation complete without running verification commands.
- Waiving Critical/High security, privacy, safety, scope, or architecture violations.
- Modifying code outside authorized review/fix scope without user approval.
