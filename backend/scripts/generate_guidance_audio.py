"""Generate static navigation audio with local eSpeak NG and FFmpeg."""

import argparse
import hashlib
import json
import subprocess
import tempfile
import wave
from collections.abc import Iterator
from pathlib import Path

from vazhi.modules.dictation_assistance.public import DictationAction, DictationField
from vazhi.modules.guidance.public import (
    GuidanceAction,
    GuidanceInstructionKind,
    GuidanceRequest,
    GuidanceVariant,
    LanguageCode,
    render_guidance,
)

VOICES = {"en-IN": "en-gb", "ta-IN": "ta", "hi-IN": "hi"}


def guidance_requests(language: LanguageCode) -> Iterator[GuidanceRequest]:
    for variant in GuidanceVariant:
        for kind in GuidanceInstructionKind:
            if kind in (GuidanceInstructionKind.ACTION, GuidanceInstructionKind.RECOVERY):
                for action in GuidanceAction:
                    yield GuidanceRequest(kind, language, variant, action_id=action)
            elif kind is GuidanceInstructionKind.DICTATION:
                for field in DictationField:
                    for cue in DictationAction:
                        yield GuidanceRequest(
                            kind, language, variant, dictation_field=field, dictation_action=cue
                        )
            else:
                yield GuidanceRequest(kind, language, variant)


def generate(output: Path) -> None:
    manifest: dict[str, dict[str, str]] = {locale: {} for locale in VOICES}
    for language in LanguageCode:
        for request in guidance_requests(language):
            instruction = render_guidance(request)
            locale = instruction.language.value
            digest = hashlib.sha256(f"{locale}\n{instruction.text}".encode()).hexdigest()[:24]
            manifest[locale][instruction.text] = f"{digest}.mp3"

    clips = output / "assets" / "speech"
    clips.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as directory:
        wav = Path(directory) / "guidance.wav"
        for locale, entries in manifest.items():
            for text, filename in entries.items():
                subprocess.run(
                    ["espeak-ng", "-v", VOICES[locale], "-s", "148", "-w", str(wav), "--stdin"],
                    input=text.encode(),
                    check=True,
                )
                with wave.open(str(wav)) as audio:
                    if audio.getnframes() <= audio.getframerate() / 10:
                        raise ValueError(f"Speech clip is empty: {filename}")
                subprocess.run(
                    [
                        "ffmpeg",
                        "-nostdin",
                        "-hide_banner",
                        "-loglevel",
                        "error",
                        "-y",
                        "-i",
                        str(wav),
                        "-map_metadata",
                        "-1",
                        "-c:a",
                        "libmp3lame",
                        "-b:a",
                        "32k",
                        str(clips / filename),
                    ],
                    check=True,
                )
    (output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    generate(parser.parse_args().output)
