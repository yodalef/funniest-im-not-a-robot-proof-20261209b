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


def main():
    if not 1 <= len(ENTRY_LINE) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY_LINE)} characters; limit is {CHAR_LIMIT}"
        )
    words = ENTRY_LINE.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(
            f"entry is {len(words)} words; limit is {WORD_LIMIT}"
        )
    if ENTRY_LINE.count(".") != 1 or not ENTRY_LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
