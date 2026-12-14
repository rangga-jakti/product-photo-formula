"""The Product Photo Prompt Formula entry.

Writes a fixed, reusable product photo prompt formula plus one worked
example to entry.txt in the make.fun output directory. The formula keeps
light, lens, and angle fixed so a whole product set matches, and only the
product, background, and scale prop change between shots.
"""

import os

ENTRY = """FORMULA: "[PRODUCT+material/color], centered on [BG seamless #hex/stone/linen], [ANGLE 45deg hero/eye-level/top-down], [LENS 85mm f/8], [LIGHT softbox 45deg left, white fill right, rim behind], [PROP one scale cue], [STYLE premium minimal], sharp label, true color, soft shadow, square crop" Neg "blur, warped label, glare, distortion, hands, text". Swap only PRODUCT/BG/PROP; keep light/lens/angle fixed for a matching set. White-balance card first; edit: clean bg, straighten, clarity on label only.
EXAMPLE: "matte sage 250ml pump bottle, centered on seamless warm-white #F7F3EC, 45deg hero angle, 85mm f/8, softbox 45deg left, white fill right, rim behind, one eucalyptus sprig for scale, premium minimal, sharp label, true color, soft shadow, square crop" Neg as above."""


def main():
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
