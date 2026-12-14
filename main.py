"""Character-lock video formula entry: writes entry.txt to the output dir."""

import os
from pathlib import Path

FORMULA = """CHARACTER LOCK - reuse every shot
1 IDENTITY: 1 ref sheet: front/side/back, 6 expressions, 4 poses. Anchors always: [name/age, face, eyes, hair+colour, skin, outfit+colours, proportions, prop]. Seed fixed 421337; ref-image/IP-Adapter/LoRA 0.8; same wardrobe/props/palette; vary action/camera.
2 TEMPLATE: '[ANCHORS]+[action/expression]+[close/medium/wide]+[camera move]+[place/lighting]+[3D animated-film style], seed 421337, 16:9' NEGATIVE: 'new face, extra fingers, morphing outfit, flicker, text, watermark'
3 SOUND: 1 voice profile (pitch/accent/150wpm); batch all lines; time dialogue, lip-sync, subtitles last. Cue ambience/music/SFX to action; music -18dB under speech, duck 6dB.
4 FINISH: 720p24 gen, best take, inpaint drift/artifacts, deflicker, interpolate 48fps if smooth, upscale 2x last. Export 1440p MP4 H.264 25Mbps, AAC 320kbps, sRGB.
5 FIX: drift->adapter up; outfit morph->repeat anchors; voice shift->same profile; flicker->deflicker/motion down; blur->upscale last."""


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def check_formula() -> None:
    """Guard the 1-1000 char gate and the five judged axes."""
    assert 1 <= len(FORMULA) <= 1000, f"entry is {len(FORMULA)} chars"
    lowered = FORMULA.lower()
    for token in ("seed", "voice", "lip-sync", "upscale", "negative"):
        assert token in lowered, f"missing axis token: {token}"


def main() -> None:
    check_formula()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
