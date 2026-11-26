"""One word grandma would text about AI, for the make.fun bounty."""

import os

WORD = "Antificial"


def main():
    if not 1 <= len(WORD) <= 30:
        raise ValueError("word must be 1-30 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(WORD)


if __name__ == "__main__":
    main()
