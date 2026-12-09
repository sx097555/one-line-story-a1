#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt.

Three candidates, compared pairwise in the judge's order (whole story
first, then turn, then ending, then economy, then voice):

  A) "The locksmith charged me $200 to open my own front door, so I
     tipped him — then changed the locks that night and kept the
     receipt for the next locksmith."
  B) "My grandfather planted the oak the day I was born, and when the
     city cut it down for a parking lot, he planted an acorn in the
     fresh concrete and said, 'Your turn.'"
  C) "She rehearsed 'I love you' in the mirror for a week, then
     walked into his office, saw the ring on his finger, and said,
     'I quit' — the truest sentence she ever spoke."

  A vs B: B wins. A is a joke with a shrug — the "turn" is only a
  punchline and nothing in the character changes. B is a real arc:
  birth, loss, defiant rebirth.
  A vs C: C wins by more. A has no real turn and no ending that
  re-reads the line; C has both.
  B vs C: C wins, narrowly. Both are whole stories with a turn and a
  landing, but C's ending re-reads the whole line harder — the week
  of rehearsal was for the wrong sentence, and the unrehearsed one
  was the true one — while B's "passing the torch" ending is a
  familiar trope, and its voice is a warm anecdote anyone could
  tell. C's wry narrator is a specific someone, and every word
  earns its place: "for a week" sets the stakes, "the ring" is the
  whole reversal in two words.

  WINNER: C.
"""

import os

ENTRY = (
    "She rehearsed 'I love you' in the mirror for a week, "
    "then walked into his office, saw the ring on his finger, "
    "and said, 'I quit' \u2014 the truest sentence she ever spoke."
)

MAX_CHARS = 240


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1 to 240 characters, one line."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars (limit {MAX_CHARS})"
    # The story needs its turn: the word that pivots rehearsal into action.
    assert " then " in entry, "entry must contain its turn"
    assert entry.endswith("."), "entry must end on a landed sentence"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry written ({len(ENTRY)} chars, {len(ENTRY.split())} words): {ENTRY}")


if __name__ == "__main__":
    main()
