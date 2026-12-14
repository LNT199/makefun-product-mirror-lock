import os
from pathlib import Path

ENTRY = """Swap only PRODUCT (name/colour/material/size/detail).
TEMPLATE: [PRODUCT], centred, 80% of 4:5 frame, detail to camera; three-quarter angle 20° above mid-height; 90mm f/11 sharp; 5500K softbox 40° right, fill left, rim behind, shadow left; bone seamless sweep, stone base; tactile catalogue, true colour, microtexture; no hands/props/text/watermark/warping.
EXAMPLE: cobalt 250ml enamel jug, centred, 80% of 4:5 frame, white graduations to camera; three-quarter angle 20° above mid-height; 90mm f/11 sharp; 5500K softbox 40° right, fill left, rim behind, shadow left; bone seamless sweep, stone base; tactile catalogue, true colour, microtexture; no hands/props/text/watermark/warping.
PASS: one product, detail legible, silhouette unwarped; fail: rerun same prompt+seed."""


def output_path() -> Path:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if target.endswith(".txt"):
        return Path(target)
    if target and Path(target).is_dir():
        return Path(target) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
