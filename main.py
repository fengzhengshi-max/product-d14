"""Reusable product-photo prompt formula for make.fun.

Slot design: every photographic decision a seller would otherwise guess at
is locked as a bracketed slot with a safe default first, then one or two
plain-English alternatives. Product identity (material + colour + size)
prevents generic renders; angle and lens control perspective distortion;
lighting direction plus shadow side prevents flat or harsh results;
background, props, and style keep the listing consistent across a catalogue;
the fixed negative/quality tail (true colour, crisp label, no hands,
clutter, distortion, or extra logos) and the crop/headroom slot protect
marketplace use. A seller fills only the brackets, keeping the rest verbatim
for repeatable, studio-quality images. One filled example follows the formula.
"""

import os

ENTRY = """FORMULA: Studio photo of [product: material+colour+size], hero-centred, [angle: 45° three-quarter / top-down flat-lay / straight-on], [lens: 85mm f/8 sharp / 50mm f/5.6 lifestyle], [lighting: soft window-left, diffused daylight, gentle shadow right], on [background: seamless white #FFFFFF / warm beige / brand colour], [props: none / one scale prop], [finish: matte / glossy-soft-reflection], [style: clean Amazon listing / premium minimal], true colour, crisp label text, no hands, no clutter, no distortion, no extra logos, [crop: 4:5, 10% headroom].

EXAMPLE: Studio photo of matte sage 350ml steel bottle, hero-centred, 45° three-quarter, 85mm f/8, soft window-left diffused daylight, gentle shadow right, seamless warm-beige background, no props, premium minimal, true colour, crisp logo, no hands/clutter/distortion, 4:5, 10% headroom."""


def main():
    words = len(ENTRY.split())
    assert words < 120, f"entry is {words} words, must be under 120"
    print(ENTRY)
    print(f"\n[{words} words]")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
