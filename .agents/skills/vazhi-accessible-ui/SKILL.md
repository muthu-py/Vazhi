---
name: vazhi-accessible-ui
description: >-
  Enforces Vazhi's elderly-first (60+) accessible UI standards: voice-first
  layout, >=22px guidance text, >=56x56px controls, >=80x80px mic target, high
  contrast, minimal cognitive load, one primary action at a time, keyboard/focus
  clarity, multilingual support, reduced motion, and WCAG 2.2 AA compliance. Use
  when designing, implementing, reviewing, or testing any Vazhi UI.
---

# Vazhi Accessible UI

## Purpose

Ensure Vazhi's browser companion is calm, legible, forgiving, and genuinely usable by older Indian adults (aged 60+) with limited digital literacy, vision/motor constraints, and assistive technology needs.

## When to Use

- Designing UI layouts, typography, color tokens, or component states for Vazhi.
- Implementing React pages or components under `frontend/src/`.
- Reviewing frontend code or running Playwright/axe accessibility checks.
- Resolving tension between generic design advice and Vazhi's elderly-first constraints.

## Required Project References

- [Problem and users](../../../docs/product/problem-and-users.md) and [Product overview](../../../docs/product/product-overview.md)
- [Functional requirements FR-01](../../../docs/requirements/functional-requirements.md#fr-01--presentation-and-user-interaction)
- [Non-functional requirements NFR-03 & NFR-04](../../../docs/requirements/non-functional-requirements.md#nfr-03--accessibility)
- [Cross-cutting concerns CC04 & CC05](../../../docs/architecture/cross-cutting-concerns.md)
- [Manual testing strategy](../../../docs/testing/manual-testing-strategy.md) and [Test strategy](../../../docs/testing/test-strategy.md)

## Mandatory Constraints

1. **Hierarchy over third-party UI skills:** Use `ui-ux-pro-max` and `web-design-guidelines` as complementary references, but Vazhi's approved accessibility/usability requirements always take precedence. Reject decorative trends, dense dashboards, or flashy motion.
2. **Target metrics (NFR-03):**
   - Compliance baseline: **WCAG 2.2 AA** applicable criteria.
   - Main guidance text: **>= 22 CSS px** by default.
   - Primary interaction targets: **>= 56 x 56 CSS px**.
   - Primary microphone/dictation target: **80 x 80 CSS px**.
   - Normal text contrast: **>= 4.5:1**; never convey information by color alone (NFR-03.12).
   - Browser zoom: usable up to **200%** without horizontal overflow or loss of essential controls (NFR-03.07).
3. **Cognitive load & pacing (NFR-04):**
   - Present **one clear primary action/instruction at a time** (NFR-04.01).
   - Keep instructions plain and short (~12 words or fewer where practical, NFR-04.02); avoid technical jargon.
   - Provide **no forced rapid timers** or time-pressure confirmations (NFR-04.07).
   - Require clear user confirmation before consequential actions (NFR-04.08).
4. **Visible states & controls:** Clearly render `listening`, `speaking`, `waiting`/`processing`, and `error` states with semantic live regions (`role="status"` / `aria-live`) and always-available visible text alongside speech (NFR-03.10). Support `repeat`, `pause`, `resume`, `help`, and `cancel` controls when task UI is in scope.
5. **Keyboard, focus & motion:** All essential controls must be keyboard operable with clear, high-visibility `:focus-visible` indicators (`outline-2`+ / visible ring) and zero `outline-none` removals without replacement. Respect `prefers-reduced-motion` (NFR-03.11) and avoid decorative animations.
6. **Multilingual & responsive:** Support UTF-8 rendering for English (`en-IN`), Tamil (`ta-IN`), and Hindi (`hi-IN`) without clipping or fixed-height truncation at 200% zoom.

## Recommended Practices

- Use semantic HTML landmarks (`<main>`, `<header>`, `<section>`, `<button>`, `<label>`) before reaching for ARIA attributes.
- Ensure `<html lang="...">` updates cleanly for active UI locales and avoid putting `role="status"` directly on structural list elements (`<dd>`, `<dt>`) — wrap status text in a child `<span>` when inside `<dl>` (verified in Iteration 0).
- Write plain, encouraging error messages that state what happened and one simple next step.

## Execution Procedure

1. Review NFR-03, NFR-04, and the target user profile before designing or editing UI components.
2. Optionally query `ui-ux-pro-max` for accessible contrast/layout patterns while filtering out animations, small text, or complex multi-panel layouts.
3. Implement semantic HTML + Tailwind utilities enforcing >= 22px guidance typography, >= 56px buttons (80px mic), high contrast, and `prefers-reduced-motion` safety.
4. Verify rendered behavior with Vitest + React Testing Library and Playwright + `@axe-core/playwright` (`wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`).
5. Document manual checks still needed (200% zoom, screen reader, real-device elderly testing).

## Validation Checklist

- [ ] One primary instruction/action emphasized; no multi-column clutter or decorative animations.
- [ ] Guidance text >= 22 CSS px; primary buttons >= 56 x 56 CSS px; mic target 80 x 80 CSS px (when present).
- [ ] Normal text contrast >= 4.5:1 and status never conveyed by color alone.
- [ ] Full keyboard navigation with visible `:focus-visible` outlines and proper `<button>`/`<label>` semantics.
- [ ] Clear text equivalents for all spoken/status states (`listening`, `speaking`, `waiting`, `error`).
- [ ] `prefers-reduced-motion` honored; layout holds at 200% browser zoom and narrow viewports.
- [ ] Automated `@axe-core/playwright` WCAG 2.2 AA check passes with zero violations.

## Completion Criteria

- All UI unit/integration tests, Playwright + axe checks, `eslint`, `prettier`, and `tsc --noEmit` pass, and manual accessibility verification scope/limitations are stated explicitly.

## Prohibited Changes

- Adding decorative animations, complex multi-level navigation, carousels, or dense data tables for primary flows.
- Shrinking touch targets below 56px or guidance text below 22px.
- Removing focus outlines, blocking zoom, or relying on color or audio alone to convey state.
