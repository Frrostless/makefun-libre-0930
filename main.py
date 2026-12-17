"""Kitchen Perfumery: An Inspired-by Libre Recipe - entry program.

Writes one short DIY perfume recipe (at most 800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five versions are committed as successive revisions, champion last.
This revision: 2, checklist card 50g/18% Kitchen Checklist No.5.
"""

import os

RECIPE = """Kitchen Checklist No.5 — Libre-inspired, 50g bottle, 18% oils
Original blend, not the proprietary formula. Tick off each weight (0.1g scale, clean glass):
[ ] TOP lavender oil 2.00g (also heart) · mandarin oil 1.00g · blackcurrant accord 0.50g · petitgrain oil 0.50g
[ ] HEART orange blossom accord 1.50g · jasmine accord 1.00g
[ ] BASE musk accord 1.00g · vanilla accord 0.75g · cedar oil 0.50g · ambergris accord 0.25g
[ ] Oils subtotal 9.00g (18%) · perfumer's alcohol 41.00g · batch total 50.00g
1) Weigh base, heart, top in that order; swirl 30 seconds. 2) Add alcohol slowly, cap, shake 1 minute. 3) Macerate 14 days dark/cool, shake daily; rest 48 hours; test on paper before skin.
Safety: patch-test inside the elbow and wait 24 hours; do not use if redness or itching occurs."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
