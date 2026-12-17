"""Kitchen Perfumery: An Inspired-by Libre Recipe entry.

Final: original inspired-by blend, every ingredient in grams for one
30.00 g bottle (aromatics sum to 3.00 g, alcohol 27.00 g), mixing and
maceration steps, patch-test safety note.
"""

import os

TEXT = (
    "Original Libre-inspired perfume, 30.00 g total: lavender oil "
    "0.25 g; mandarin oil 0.35 g; blackcurrant bud absolute 0.10 g; "
    "petitgrain oil 0.30 g; orange blossom (neroli) 0.25 g; jasmine "
    "absolute 0.15 g; musk accord 0.35 g; vanilla CO2 0.25 g; "
    "cedarwood oil 0.35 g; ambergris accord 0.65 g; perfumer's "
    "alcohol 27.00 g. Combine the aromatics in a clean glass bottle, "
    "add alcohol, cap and gently invert. Store cool and dark 2-4 "
    "weeks, inverting occasionally. Patch-test a little on skin "
    "first; stop if irritation occurs, and avoid eyes."
)

LIMIT = 800


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
