"""Office One-Liner Open entry.

Writes a single original joke about office life to entry.txt.
Deterministic, no network access, no third-party dependencies.
"""

import os

# Competition gate: the entry joke must be 1-280 characters.
MAX_JOKE_LENGTH = 280

JOKE = (
    "I blocked an hour on my calendar for focus time. "
    "My boss booked over it in four minutes, "
    "so now my focus time is a meeting about focus time."
)


def main():
    if JOKE != JOKE.strip():
        raise ValueError("JOKE must have no leading/trailing whitespace")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("JOKE must be a single line")
    if not 1 <= len(JOKE) <= MAX_JOKE_LENGTH:
        raise ValueError(
            f"JOKE must be 1-{MAX_JOKE_LENGTH} characters, "
            f"got {len(JOKE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
