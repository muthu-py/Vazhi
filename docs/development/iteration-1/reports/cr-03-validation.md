# CR-03 independent validation

**PASS for delegated technical acceptance** on 2026-11-30 under I1-DEV-07. A separate reviewer approved build-only use of unmodified Debian eSpeak NG, publicly reviewed the upstream output condition, then verified that only generated narration and manifest are distributed. They independently verified that all 338 clip names match exact locale and text digests and that each clip has a valid MP3 signature.

The reviewer found that assigning the media source can reset `playbackRate`. The fix supplies `defaultPlaybackRate` before the source and reapplies `playbackRate` afterwards. The reviewer reran `npm test -- tests/unit/speech-synthesis.test.ts` after the fix (8 passed), and `git diff --check` passed. The implementation browser run observed 0.8× playback for all three locales. The review covered pre-start fallback, stale callbacks, content isolation, cancellation and no overlapping providers. Actual Windows listening remains outstanding.
