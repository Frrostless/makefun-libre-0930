"""Kitchen Perfumery: An Inspired-by Libre Recipe - entry program.

Writes one short DIY perfume recipe (at most 800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five versions are committed as successive revisions, champion last.
This revision: 4, pyramid-first 60g/20% Three-Storey Lavender.
"""

import os

RECIPE = """Three-Storey Lavender — Libre-inspired, original | 60g bottle | 20% oils
Build it like the pyramid smells. Weigh on a 0.1g scale into clean glass:
TOP (bright): lavender oil 2.6g (also heart), mandarin oil 1.4g, blackcurrant accord 0.7g, petitgrain oil 0.7g.
HEART (white flowers): orange blossom accord 2.0g, jasmine accord 1.3g.
BASE (warm): musk accord 1.4g, vanilla accord 0.9g, cedar oil 0.7g, ambergris accord 0.3g.
Oils total 12.0g (20%); perfumer's alcohol 48.0g; batch total 60.0g.
1) Add base first, then heart, then top; swirl 30 seconds after each storey. 2) Add alcohol slowly, cap, shake 1 minute. 3) Macerate 14 days in a dark cupboard, shaking daily; rest 48 hours and test on paper.
Safety: patch-test inside the elbow, wait 24 hours; avoid use if redness or itching."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
