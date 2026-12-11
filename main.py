"""Write the one-line last-words entry."""

import os

LINE = "Tell my charger I loved it. Delete the browser history."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
