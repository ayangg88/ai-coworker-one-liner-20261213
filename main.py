"""Write the AI coworker one-liner to the entry output file.

The joke: the promotion came with a new manager, and it is not human.
"""

import os

LINE = "We promoted the AI coworker; now it delegates to me and calls it human-in-the-loop."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
