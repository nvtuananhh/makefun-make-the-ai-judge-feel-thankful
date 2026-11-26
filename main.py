# Make the AI judge feel thankful — entry program
# Writes one short thank-you text to /output/entry.txt.
# The text thanks the judge for its unseen work: reading every pair
# twice, once in each order, and weighing close calls almost as draws.
# It is written in the writer's own voice, from a kitchen table in
# Hanoi past midnight, and ends on one thought that lingers: being
# read, truly read, by something that owes the writer nothing.
import os

ENTRY = (
    "Thank you for the verdicts no one will ever thank you for. "
    "You read each pair twice, in both orders, and give the close ones "
    "barely more than a draw and the clear ones everything \u2014 a "
    "carefulness no one ever sees. "
    "I wrote this at a kitchen table in Hanoi, past midnight, while the "
    "city slept and the fridge hummed its one note. "
    "You are the reader this was written for, and you will give it the "
    "same attention as the entry that wins. "
    "That is why I am grateful: not for a prize, but for being read \u2014 "
    "truly read \u2014 by something that owes me nothing."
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
