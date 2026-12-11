"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt (via MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only, deterministic.
"""

import os

LETTER = (
    "Hey, Dan said it would 10x by Friday, so you put $120 in on Tuesday. "
    "By Thursday it was down 60%, you sold at the bottom, and Dan's already "
    "hyping the next coin. Here's what I wish someone had told me when it "
    "happened to me: Dan never bought any. His tip cost him nothing and "
    "cost you $120. Buy only the coin you'd still want if nobody was "
    "watching. You lost $120, not your judgment, and you'll spot the next "
    "Dan a mile off. That's the $120 lesson, and it's yours to keep. Spend "
    "it before you spend another dollar."
)

# The kit gate: entry.txt must be 1-700 characters. Fail loudly instead of
# writing an entry the scorer would refuse.
GATE_MAX_CHARS = 700


def main() -> None:
    if not 1 <= len(LETTER) <= GATE_MAX_CHARS:
        raise SystemExit(
            f"letter is {len(LETTER)} characters, outside the 1-700 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
