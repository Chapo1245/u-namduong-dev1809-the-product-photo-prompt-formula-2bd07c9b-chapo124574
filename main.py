"""Swap-Only-Product 85mm Softbox Catalog Formula.

Writes one reusable product-photo prompt formula (locked photographic
slots with defaults, so a seller swaps only the product) plus one
filled example, to /output/entry.txt.
"""

import os

FORMULA = (
    'FORMULA — swap only [PRODUCT]; defaults stay: "Square 1:1 studio '
    "e-commerce photo of [PRODUCT: material+color+key detail], upright, "
    "centered, filling 80% of frame, BACKGROUND=[seamless matte #F7F7F5, "
    "soft contact shadow], ANGLE=[hero 3/4, eye-level], LENS=[85mm, f/8, "
    "tack-sharp label], LIGHT=[big softbox 45° left, white bounce card "
    "right, no harsh glare], STYLE=[clean catalog, true color, no props, "
    'hands or added text]."'
)

EXAMPLE = (
    'EXAMPLE: "Square 1:1 studio e-commerce photo of a matte sage ceramic '
    "mug, handle fully visible, upright, centered, filling 80% of frame, "
    "seamless matte #F7F7F5, soft contact shadow, hero 3/4 eye-level "
    "angle, 85mm f/8, tack-sharp glaze, big softbox 45° left, white "
    'bounce right, clean catalog style, true color, no props."'
)

ENTRY = FORMULA + " " + EXAMPLE


def main():
    # Gate guard: 1-780 UTF-8 characters and under 120 words.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass  # local copy is only for verification; /output is the entry


if __name__ == "__main__":
    main()
