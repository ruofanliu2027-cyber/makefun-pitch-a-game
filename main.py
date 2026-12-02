"""Pitch a Game in One Line - a make.fun entry by @liu-ruofan.

The program writes a single one-line game pitch (at most 140 characters)
to /output/entry.txt, where the competition's gate and judge read it.
"""

import os

PITCH = (
    "Every word you type becomes a spell \u2014 but the ink is your health, "
    "and the final boss is the story you wrote to get here."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(PITCH) <= 140, f"pitch must be 1-140 characters, got {len(PITCH)}"
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
