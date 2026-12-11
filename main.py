"""Phone Dies at 1%: One-Line Joke Contest (at most 140 characters)."""

import os

LINE = (
    "At 1%, my phone stops being a phone and turns hostage "
    "negotiator: screen dims, apps close, and one 'omw' gets out "
    "alive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
