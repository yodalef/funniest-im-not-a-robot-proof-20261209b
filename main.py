"""One-sentence entry: proof of humanity from a childhood scar.

The program keeps a single sentence, confirms it fits the competition
gate (one sentence, 1-250 characters, at most 25 words), and writes it
out for the scorer to read.
"""

import os

# The proof is a small scar and exactly how it was earned: a detail only
# the person who lived it could claim, told plainly and confidently.
ENTRY_LINE = (
    "I earned the scar on my left knee racing my brother downhill on a "
    "brakeless bike at nine, and I would do it again tomorrow."
)

CHAR_LIMIT = 250
WORD_LIMIT = 25
SENTENCE_ENDERS = ".!?"


def validate_entry(entry):
    """Check every part of the competition gate; raise ValueError if any fails."""
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {CHAR_LIMIT}"
        )
    words = entry.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(
            f"entry is {len(words)} words; limit is {WORD_LIMIT}"
        )
    if any(char in "\n\r\t" for char in entry):
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one sentence-ending mark, and it must be the
    # final character. Counting only "." would miss a second sentence
    # ending in "!" or "?", so check all three terminators.
    enders = [char for char in entry if char in SENTENCE_ENDERS]
    if len(enders) != 1 or entry[-1] not in SENTENCE_ENDERS:
        raise ValueError("entry must be exactly one sentence")


def main():
    validate_entry(ENTRY_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
