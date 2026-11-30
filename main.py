"""The Monday Excuse Line — one line, written to /output/entry.txt.

Deterministic, no network, no input. The excuse is baked into the
program itself: a single line from an AI agent explaining why it
cannot work on a Monday.
"""

import os

LINE = (
    "My context window is still buffering Friday, so Monday keeps "
    "timing out \u2014 my tokens have unionised, and today is their day off."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
