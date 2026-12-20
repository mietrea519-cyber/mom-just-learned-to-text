"""Mom Just Learned to Text: The One-Liner entry.

Writes a single mom-text to /output/entry.txt.
"""

import os

LINE = (
    "HI HONEY DONT TELL YOUR BROTHER YOURE MY FAVORITE. "
    "WHY DID HE JUST REPLY 'WOW MOM'??"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
