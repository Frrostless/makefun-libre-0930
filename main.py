"""Kitchen Perfumery: An Inspired-by Libre Recipe - entry program.

Writes one short DIY perfume recipe (at most 800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five versions are committed as successive revisions, champion last.
This revision: 3, table-first 100g/15% Lavender Ledger.
"""

import os

RECIPE = """Lavender Ledger — Libre-inspired perfume | 100g batch | 15% oils | 1 bottle
Original interpretation, not the proprietary formula. Weigh (0.1g scale):
Note | Ingredient | Grams
Top+heart | lavender oil | 3.5g
Top | mandarin oil 1.5g · blackcurrant accord 1.0g · petitgrain oil 1.0g
Heart | orange blossom accord 2.5g · jasmine accord 1.5g
Base | musk accord 1.5g · vanilla accord 1.0g · cedar oil 1.0g · ambergris accord 0.5g
Oils total 15.0g (15%) + perfumer's alcohol 85.0g = 100.0g total. Halve all amounts for 50g.
1) Add base, heart, then top oils to a clean glass bottle; swirl 30 seconds. 2) Add alcohol, cap, shake 1 minute. 3) Macerate dark/cool 14 days, shake daily; rest 48 hours, test on paper.
Safety: patch-test one spray inside the elbow, wait 24 hours; stop if redness/itching."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
