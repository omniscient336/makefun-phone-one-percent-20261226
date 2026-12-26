"""One funny line about a phone at one percent.
The entry is a single excuse, kept under 160 characters.
"""

import os

LINE = "At 1%, my phone becomes honest: every app suddenly remembers it can wait until tomorrow."


def main():
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
