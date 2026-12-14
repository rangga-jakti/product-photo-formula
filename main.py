"""The Product Photo Prompt Formula entry, second version.

Writes a fixed, reusable product photo prompt formula plus one worked
example to entry.txt in the make.fun output directory. One dominant
promise, proven in the same frame: swap only product, background, and
prop, and the whole set still matches because light, lens, and angle
never move. The focal test is the label, readable at thumbnail size.
"""

import os

ENTRY = """FORMULA: "[PRODUCT+material/color/size], on [BG seamless #hex], [ANGLE 45deg hero], [LENS 85mm f/8], [LIGHT softbox 45deg left, fill right, rim behind], [PROP scale cue], [STYLE premium minimal], sharp readable label, true color, soft shadow, square crop" Neg "blur, warped label, glare, distortion, hands, extra text". Swap only PRODUCT/BG/PROP; light/lens/angle fixed = matching set. Shoot 3: hero, eye-level, top-down. White-balance first; glass/metal: flag softbox vs hot spots. Edit: clean bg, straighten, label clarity. QC: label readable at thumbnail.
EXAMPLE: "matte sage 250ml pump bottle, seamless #F7F3EC, 45deg hero, 85mm f/8, softbox left, fill right, rim behind, eucalyptus sprig, premium minimal, sharp label, true color, soft shadow, square crop" Neg as above."""


def main():
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120
    assert "label readable at thumbnail" in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
