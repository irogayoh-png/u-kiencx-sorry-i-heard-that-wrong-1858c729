"""Sorry, I Heard That Wrong: one-line smart-speaker apology.

Writes exactly one line to <output-dir>/entry.txt. The output directory
defaults to /output and can be overridden with MAKEFUN_OUTPUT_DIR for
local testing, so a local run never touches /output.
"""

import os

LINE = "Sorry \u2014 I heard 'turn it down' as 'burn it down'. The curtains are gone, but the volume is finally right."


def main():
    # Gate: one line, 1-140 characters, no trailing newline.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
