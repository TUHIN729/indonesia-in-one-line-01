#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes exactly one line (<=280 chars) promoting Indonesia to /output/entry.txt.
Offline, no network, no secrets.
"""

import os

LINE = (
    "At dawn on Mount Bromo the valley turns gold while woodsmoke "
    "and satay smoke drift up from the villages below \u2014 go once, and "
    "you'll spend the flight home pricing your return."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
