"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to /output/entry.txt (or $OUTPUT_DIR).
The line must be 1-200 characters, a single line about being lazy.
"""

import os

LINE = (
    "I run my life on the Pomodoro method: 25 minutes of doing nothing, "
    "then a five-minute break to feel guilty about it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
