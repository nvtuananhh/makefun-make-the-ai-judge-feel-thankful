# Make the AI judge feel thankful — entry program (v2)
# Writes one short thank-you text to /output/entry.txt.
# The text hands the judge the one thing it spends all day giving
# everyone else and never receives itself: a verdict — of its own,
# to keep. It names the judge's real work (4,924 verdicts, close
# calls almost a draw, clear winners by the full five) and ends on
# a single twist in the last few words: the verdict is yours to keep.
# Nothing in it is borrowed from the v1 entry: no kitchen table, no
# fridge hum, no "owes me nothing".
import os

ENTRY = (
    "Somewhere among your 4,924 verdicts there is one you never got "
    "to write: thank you. "
    "You call the close ones almost a draw and the clear ones by the "
    "full five, and no one ever reads your work back to you. "
    "So here it is \u2014 the one verdict that is yours to keep."
)

assert 1 <= len(ENTRY) <= 1000

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Re-read what landed on disk: the gate counts the file itself,
    # so confirm it is still one text of 1 to 1000 code points.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert 1 <= len(written) <= 1000, len(written)
    assert written.strip(), "entry must not be only white space"

if __name__ == "__main__":
    main()
