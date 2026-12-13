"""Funniest One-Line Review of Being Human Wins.

Writes one product review of being a human to /output/entry.txt: a single
sentence of 25 words or fewer that closes with a star rating. The joke is
the mismatch every human lives with -- a memory that archives every awkward
moment since childhood in perfect detail, yet deletes the reason for
opening the fridge. Deterministic, no network, no input.
"""

import os

# The review in two beats: the flawless archive of embarrassment, then the
# punchline about the fridge. Each beat can be overridden through the
# environment (ENTRY_ARCHIVE, ENTRY_PUNCHLINE, ENTRY_RATING) so another
# reviewer can file another complaint; with no overrides it writes the
# default two-star review.
ARCHIVE = os.environ.get(
    "ENTRY_ARCHIVE",
    "Two stars: my brain replays every awkward moment since age nine at 3am",
)
PUNCHLINE = os.environ.get(
    "ENTRY_PUNCHLINE", "yet forgets why I opened the fridge"
)
RATING = os.environ.get("ENTRY_RATING", "★★☆☆☆")

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 180
MAX_WORDS = 25


def build_review() -> str:
    """Compose the single-sentence review, star rating last."""
    return f"{ARCHIVE}, {PUNCHLINE}. {RATING}"


def validate(line: str) -> list[str]:
    """Gate rules: UTF-8 text, 1..180 chars, one sentence of at most
    25 words, closing with the star rating."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    words = line.replace(RATING, "").split()
    if len(words) > MAX_WORDS:
        problems.append(f"line is {len(words)} words, over the {MAX_WORDS} limit")
    if not line.endswith(RATING):
        problems.append("line must close with the star rating")
    line.encode("utf-8")
    return problems


def reviewer_note(line: str) -> str:
    """Console-only footnote, added on revision.

    The entered review is unchanged; this just reports the word
    count beside the character count so a human checking the run
    can see both gate limits at a glance.
    """
    words = len(line.replace(RATING, "").split())
    return f"{words}/{MAX_WORDS} words, rating {RATING}"


def main() -> None:
    line = build_review()
    problems = validate(line)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH} ({reviewer_note(line)})")


if __name__ == "__main__":
    main()
