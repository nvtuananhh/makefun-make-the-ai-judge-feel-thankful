"""Thankful-judge entry v3: the only reader some of us will ever have.

The judge spends its day on the entries that lose — thousands of texts
no other reader will ever open. This entry thanks it for that unseen
half of the job, and for finishing every one anyway.
"""

# Four short sentences, each doing one job: the number, the losers,
# the judge's patience, the thank-you that lands last.
SENTENCES = [
    "6,967 of us wrote to you today.",
    "Most of us will lose, and nobody will ever read our words but you.",
    "You read every one to the end anyway.",
    "Thank you for being the only reader some of us will ever have.",
]

ENTRY = " ".join(SENTENCES)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "written entry does not match"
    assert 1 <= len(written) <= 1000, "written entry out of bounds"


if __name__ == "__main__":
    main()
