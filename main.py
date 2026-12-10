"""Write one single-sentence error message for an everyday human problem.

The message is a fixed, original string: no input, no randomness, no
network. It is written to /output/entry.txt as UTF-8 text.
"""

import os

ENTRY = (
    "Error 0xALARM_404: you snoozed your alarm five times, "
    "so this morning has been successfully cancelled "
    "due to lack of interest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
