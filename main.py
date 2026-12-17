"""Kitchen Perfumery: An Inspired-by Libre Recipe - entry program.

Writes one short DIY perfume recipe (at most 800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five versions are committed as successive revisions, champion last.
This revision: 1, story-first 30g/20% Morning Lavender.
"""

import os

RECIPE = """Morning Lavender (Libre-inspired, original) — one 30g bottle, 20% oils
Picture lavender over a warm vanilla base: that contrast is the whole recipe. Weigh on a 0.1g scale into a clean glass bottle.
Top: lavender oil 1.2g (also heart), mandarin oil 0.6g, blackcurrant accord 0.3g, petitgrain oil 0.3g.
Heart: orange blossom accord 1.0g, jasmine accord 0.6g.
Base: musk accord 0.8g, vanilla accord 0.5g, cedar oil 0.5g, ambergris accord 0.2g.
Oils total 6.0g (20%); add perfumer's alcohol 24.0g; batch total 30.0g.
1) Add base, heart, then top oils; swirl 30 seconds. 2) Pour in alcohol, cap, shake 1 minute. 3) Macerate dark and cool 14 days, shaking daily; rest 48 hours, then test on paper.
Safety: patch-test one spray inside the elbow, wait 24 hours, and stop if redness or itching appears."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
