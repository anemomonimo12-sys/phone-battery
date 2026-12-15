#!/usr/bin/env python3
"""Write the phone battery's last-words verdict to /output/entry.txt."""

import os

LINE = (
    "At 3%, you're spending me on the flashlight to find "
    "the charger you're sitting on—excellent planning, as always."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
