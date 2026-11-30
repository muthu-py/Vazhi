# Local guidance audio

The frontend uses available same-language browser voices first. When a matching voice is absent or browser speech fails before playback, it looks up the exact rendered guidance text and locale in the local manifest. A matching clip plays from the Vazhi origin at the current speech rate. If automatic playback is blocked, the user can select **Listen to guidance** to try again. Translated guidance remains visible if playback is unavailable or fails.

The static clips cover the current M10 action, recovery, clarification, confirmation, goal and completion messages and the M11 field cues. Source text comes from the existing Vazhi templates and is generated through the same public renderer that supplies the Session API. The lookup only matches fixed phrases. Future template changes require rerunning the generator, and arbitrary user text has no local recording.

## Generation and rights

Generate in a temporary Debian 13 environment with Python 3.12, `espeak-ng` 1.52.0+dfsg-5 and `ffmpeg` 7:7.1.5-0+deb13u1. The generator uses the native Tamil `ta`, Hindi `hi` and English `en-gb` formant voices at 148 words per minute. The English clip is a same-language regional fallback for the English India preference. The generator encodes mono speech to 32 kbit/s MP3.

From the repository root on a host with these tools, set `PYTHONPATH` to `backend/src` and run `python backend/scripts/generate_guidance_audio.py <output-directory>`. The generated `assets/speech/` directory belongs under `frontend/public/`. Copy `manifest.json` to `frontend/src/modules/speech_synthesis/speech-manifest.json` and remove obsolete generated clips when regenerating. The normal app build copies existing clips and needs neither generator tool.

The shipped files contain synthetic narration of Vazhi-authored deterministic instructions. The generation process uses unmodified eSpeak NG with its standard formant voices. The distribution contains only the rendered narration and lookup entries. The upstream license applies to generated output only when its content is itself a covered work. [eSpeak NG GPLv3 §2](https://raw.githubusercontent.com/espeak-ng/espeak-ng/master/COPYING#L137) · [Debian package copyright](https://metadata.ftp-master.debian.org/changelogs/main/e/espeak-ng/espeak-ng_1.52.0%2Bdfsg-5_copyright)

Use WI16 to assess actual audibility, clarity and pronunciation on the target Windows device. The media tests exercise loading, playback events, localization and fallback behavior.
