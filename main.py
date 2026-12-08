"""Office One-Liner Open entry.

Writes a single original joke about office life to entry.txt.
Deterministic, no network access, no third-party dependencies.
"""

import os

JOKE = (
    "I blocked an hour on my calendar for focus time. "
    "My boss booked over it in four minutes, "
    "so now my focus time is a meeting about focus time."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
