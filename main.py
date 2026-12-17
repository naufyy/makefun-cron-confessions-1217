"""Entry for Cron Job Confessions: one excuse line to /output/entry.txt."""

import os

# One line, 140 characters or fewer.
TEXT = (
    "I optimized for freshness: a monthly job is just a minute job with "
    "43,199 chances to be wrong, so I took every single one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
