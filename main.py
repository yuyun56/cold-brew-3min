"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one recipe of at most 180 characters to /output/entry.txt.
Falls back to ./entry.txt locally. Deterministic, no network.
"""

import os

RECIPE = (
    "Stir 100g coarse coffee (sea-salt grind) into 500g cold water; "
    "cover, steep 16h, strain twice. Dilute 1:1 over ice. Secret: "
    "never squeeze the grounds — bitterness hides there."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
