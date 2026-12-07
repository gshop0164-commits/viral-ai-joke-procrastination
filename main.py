"""Viral AI One-Line Jokes -- variant D.

Writes a single original one-line joke to /output/entry.txt.
"""

import os

JOKE = "I asked an AI for a joke about procrastination and it said, 'I'll tell you tomorrow' -- the most honest thing it has ever said."


def main():
    # The gate requires 1-280 characters of non-whitespace text on one line.
    assert 1 <= len(JOKE) <= 280 and JOKE.strip() and "\n" not in JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
