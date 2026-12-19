"""Write the one-line status update to /output/entry.txt."""

import os

LINE = (
    "Day three: I identified 214 traffic lights for a five-minute task, "
    "and the log's verdict was 'not a robot' \u2014 rude, but progress."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must fit the 160-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
