"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter (max 700 characters) to /output/entry.txt.
Zero dependencies.
"""

import os

LETTER = (
    "Hey. I know that stomach-drop feeling — refreshing the chart "
    "like it might apologise if you look at it enough. Mine cost me "
    "a month of pretending I was fine.\n\n"
    "So here is the only lesson worth keeping: size every bet like "
    "tuition, never like rent. If being wrong would ruin your week, "
    "the amount is too big, whatever the coin does. Small enough to "
    "survive, and a loss becomes a class you paid for once, not a "
    "debt you keep paying in sleep.\n\n"
    "You are not behind, and you are not foolish. You are just early "
    "in the expensive part of learning. Come over Sunday; dinner is "
    "on me, charts stay closed."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(LETTER) <= 700, "entry must be 1-700 characters"
    assert LETTER.strip(), "entry must not be only whitespace"
    assert "tuition" in LETTER, "the one lesson must survive edits"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
