"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus, I added your mother to this chat. "
    "Now tell her where her 40-pound ladder went. "
    "I'll wait. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
