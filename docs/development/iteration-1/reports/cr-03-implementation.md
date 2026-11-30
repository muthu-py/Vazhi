# CR-03 implementation

Under the independently approved [plan](../work-item-plans/cr-03-multilingual-speech.md), M03 tries same-language browser speech first, then an exact local asset if the browser cannot start. A failed mid-utterance attempt keeps translated text visible. Manual replay uses the current settings. Generation uses the public M10 renderer. The normal build and Nginx image serve the 338 fixed clips (5,769,298 bytes) without a runtime speech dependency. [Generation and provenance](../speech-audio-provenance.md)

## Verification on 2026-11-30

- `python backend/scripts/generate_guidance_audio.py /output` in a temporary Debian 13 container with eSpeak NG 1.52.0+dfsg-5 and FFmpeg 7:7.1.5-0+deb13u1 produced 110 English, 114 Tamil and 114 Hindi clips. All paths, manifest digests and MP3 headers matched. The generator checked the duration of the input waveform before encoding.
- `node node_modules/vitest/vitest.mjs run --coverage` with a live `VAZHI_SESSION_TEST_URL` passed 26 tests at 79.58% frontend line coverage and 95.86% speech-synthesis line coverage. jsdom emitted expected messages about its media stubs. The new provider tests use event and playback doubles.
- `node node_modules/@playwright/test/cli.js test` passed 8 tests against Vite and FastAPI. Real Chromium media playback emitted `playing` for each locale at 0.8× with browser voice discovery overridden to return an empty list. This provides media decode and rate evidence.
- `npm run lint`, `npm run format:check` and `npm run build` passed. Build type-checked the frontend and copied bundled clips to production output.
- `ruff check .`, `ruff format --check .`, `mypy src scripts/generate_guidance_audio.py` and `git diff --check` passed. The prior CR-02 backend suite passed 503 tests at 95% coverage. CR-03 adds a generator outside the runtime backend.

Actual Windows audible playback, pacing, intelligibility and pronunciation remain **NOT TESTED**. The production container build and same-origin media smoke are part of deployment validation.
