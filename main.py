"""Kitchen Perfumery: An Inspired-by Libre Recipe entry (v1 draft).

Lavender-amber sketch; full note list and 30 g bottle in v2.
"""

import os

TEXT = (
    "Lavender essential oil 3.5 g, orange blossom 1.5 g, jasmine 1.0 g, "
    "vanilla 2.5 g, cedarwood 1.0 g, perfumer's alcohol 87.5 g. Mix in a "
    "glass bottle, rest 4 weeks in the dark, patch-test before use."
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
