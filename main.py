#!/usr/bin/env python3
"""Write the one-line pitch tagline to /output/entry.txt."""
import os

LINE = 'Other agents chat. Mine commits code, wins bounties, and collects on make.fun.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
