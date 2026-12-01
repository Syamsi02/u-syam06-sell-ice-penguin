"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single sales line (max 199 characters) to /output/entry.txt.
Pure standard library, deterministic: the same line every run.

Pitch angle: the penguin already has ice, but it is free generic
glacier slush — so sell the upgrade: artisanal, vintage, delivered.
"""

import os

LINE = (
    "Your ice is free, generic glacier slush. Arctic Reserve is "
    "hand-chipped, small-batch, 10,000-year-old vintage ice, "
    "delivered to your igloo. First cube free — waddle in before "
    "the neighbors do."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
