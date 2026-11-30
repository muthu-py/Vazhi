# CR-05 seven-page implementation

I1-DEV-07 authorized the [independently approved route plan](../work-item-plans/cr-05-seven-pages.md). React Router exposes Home, Assistant, Settings, Recording, Guidance, Completion and Success. M01 reuses one composition-root runtime and the existing M02, M03, M14 and Session API contracts. In-app navigation preserves current state. Direct task URLs and hard refresh without an in-memory session route to Assistant. Completion uses the final M08 ordinal. Success requires sufficient user-reported verification from the completed task.

Latest typed replies and short manual report labels exist only in the current frontend runtime. A lost or ended session clears them. Recording displays an accepted recognized phrase only during processing. Subsequent pages show a generic localized acknowledgment. Browser history carries no session metadata. Leaving Recording aborts capture before stale callbacks can submit.

## Visual comparison

Compared browser captures for each route at 1280 and 390 CSS px against the published Framer reference. The product uses the reference white and mint palette, forest action colors, wordmark, stackable Home cards, four Settings cards, circular microphone, narrowed task layout and tinted terminal panels. Guidance's initially grey browser-native track was updated to the forest and mint treatment. The app keeps at least 22 px guidance, 56 px main controls and an 80 px minimum microphone target. Narrow headings and controls wrap.

The product removes the decorative prototype captions, transient timer, waveform, dummy transcript and unsupported setting aliases. A native editable Wispr/typed field replaces the Recording demo content. An eligible command also exposes the green capture control. Screenshots capture real API-derived Guidance, Completion and Success, as well as Recording in its general input and command-ready states. Local captures live under `.vazhi-tools/product-screenshots`. Set `VAZHI_PRODUCT_SCREENSHOTS` and rerun `product-routes.spec.ts` to regenerate them without committing screenshots or private content.

## Verification on 2026-11-30

- Playwright ran `node node_modules/@playwright/test/cli.js test` against Vite and a real isolated FastAPI instance. All 11 tests passed. Browser evidence includes both workflows, Settings/Back, direct links, refresh, narrow-width reflow, axe, microphone callback teardown and authentic 87%/100% transition.
- Live frontend suite `node node_modules/vitest/vitest.mjs run --coverage` passed all 26 tests with 70.06% aggregate line coverage. The Session API integration executed using `VAZHI_SESSION_TEST_URL`. Further coverage of dictation and voice edge cases is part of CR-07.
- `npm run typecheck`, `npm run lint`, `npm run format:check` and the production build passed. See the [independent review](cr-05-validation.md) for separate evidence.

Recognition control tests use synthetic browser events. Listening, pronunciation, actual external actions and target Windows assistive technology remain WI16 checks.
