"""Describe your ex in one word.

Entry for the make.fun bounty
u-puan-describe-your-ex-in-one-word-9fc6ebe7.

The word: "unsubscribed". One word, twelve characters. The
verdict on a former partner, delivered as a service
cancellation: the relationship was a subscription, and the
speaker ended it. The joke lands at a glance — a person
treated like a newsletter — and it is not the obvious pick:
no plain insult, no "toxic", no "liar". Anyone who has had
an ex has unsubscribed from something, so the laugh comes
with a nod. Clean single word, spelled correctly, no
punctuation tricks.

The program writes the single word to /output/entry.txt.
"""

import os

ENTRY = "unsubscribed"


def main() -> None:
    word = ENTRY.strip()
    if not word:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(word) <= 111:
        raise ValueError(f"entry must be 1-111 chars, got {len(word)}")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
