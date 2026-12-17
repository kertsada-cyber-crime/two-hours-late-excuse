"""Two Hours Late, One Perfect Excuse.

Writes one short text message — the excuse a person fires off to
their boss after waking up two hours late — to /output/entry.txt.

Stdlib only. Deterministic: the same single line on every run.
"""

import os

EXCUSE = (
    "Sorry, two hours late \u2014 I woke up sure it was Saturday, "
    "made pancakes, and only realised when my laptop asked for a password."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
