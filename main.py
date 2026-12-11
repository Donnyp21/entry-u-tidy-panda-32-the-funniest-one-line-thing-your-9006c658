"""Write the one-line last-words entry."""

import os

LINE = "Your 3 a.m. search history dies with me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
