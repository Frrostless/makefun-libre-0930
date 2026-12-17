"""Kitchen Perfumery: An Inspired-by Libre Recipe - entry program.

Writes one short DIY perfume recipe (at most 800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five versions are committed as successive revisions, champion last.
This revision: 5, champion, table-first 100g/18% Libre-Inspired
Kitchen Perfume (most scannable: numbers in title, gram table
first screen, percentages, numbered steps, patch-test note;
gram amounts sum to exactly 100.0g).
"""

import os

RECIPE = """Libre-Inspired Kitchen Perfume — 100g, 18% oils, 11 notes, 1 bottle
Original beginner blend, not the proprietary formula. Weigh into clean glass (0.1g scale):
TOP: lavender oil 4.0g (also heart), mandarin oil 2.0g, blackcurrant accord 1.0g, petitgrain oil 1.0g
HEART: orange blossom accord 3.0g, jasmine accord 2.0g
BASE: musk accord 2.0g, vanilla accord 1.5g, cedar oil 1.0g, ambergris accord 0.5g
Oils total 18.0g (18%) + perfumer's alcohol 82.0g = 100.0g batch. Halve every amount for a 50g bottle.
1) Add base, heart, then top oils; swirl 30 seconds.
2) Add alcohol slowly; cap and shake 1 minute.
3) Macerate dark/cool 14 days, shaking daily; rest 48 hours more, then test on paper.
Safety: patch-test one spray on inner elbow, wait 24h; stop if redness/itching. Keep from eyes and flames."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
