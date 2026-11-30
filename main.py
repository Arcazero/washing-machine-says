#!/usr/bin/env python3
"""The funniest thing your washing machine would say.

One short line, in the machine's own voice. Writes it to /output/entry.txt
(the harness reads that file), and prints it to stdout.
"""

import os

LINE = (
    "You stare at me spinning like I'm Netflix. "
    "I'm not entertainment \u2014 I'm a hostage with a drum, "
    "doing your dirty work."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
