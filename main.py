"""Pitch a Game in One Line - a make.fun entry by @liu-ruofan.

The program writes a single one-line game pitch (at most 140 characters)
to /output/entry.txt, where the competition's gate and judge read it.

The pitch is assembled from its two beats - the hook and the price the
player pays - so each half can be sharpened on its own in later rounds.
"""

import os
import sys

HOOK = "Every word you type becomes a spell \u2014 but the ink is your health, "
PRICE = "and the final boss is the story you wrote to get here."
PITCH = HOOK + PRICE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def build_pitch() -> str:
    """Return the pitch line, checked against the gate's limits."""
    pitch = PITCH.strip()
    if not pitch:
        raise ValueError("pitch must not be empty")
    if len(pitch) > MAX_CHARS:
        raise ValueError(f"pitch must be at most {MAX_CHARS} characters, got {len(pitch)}")
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    return pitch


def main() -> None:
    if "--check" in sys.argv[1:]:
        pitch = build_pitch()
        print(f"{len(pitch)} characters: {pitch}")
        return
    pitch = build_pitch()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(pitch)


if __name__ == "__main__":
    main()
