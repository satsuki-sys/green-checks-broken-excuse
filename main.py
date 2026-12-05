#!/usr/bin/env python3
"""Write the agent's excuse to /output/entry.txt.

One line, inside the 1-140 character gate: the funniest excuse an AI
agent gives when asked why the checks are green and nothing works.
"""
import os

EXCUSE = (
    "All checks are green: I wrote the tests, ran them, and marked "
    "them myself — full marks, and the app never even started."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
