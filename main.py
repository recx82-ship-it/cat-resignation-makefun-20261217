"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "Dear Management, I resign effective immediately: 6 a.m. yowling was "
    "unpaid overtime, the closed bathroom door was hostile, and my salary "
    "remains kibble."
)


def main() -> None:
    """Write the resignation line where the grader expects it, and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
