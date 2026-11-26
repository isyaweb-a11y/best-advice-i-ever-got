"""The Best Advice I Ever Got entry.

Writes a single sentence to /output/entry.txt.

The advice: Dad said to learn the janitors' names before the
managers' — and twenty years on, the janitors still open doors for
him. Specific, earned, true beyond the moment it came from, told in
a real voice recalling a real habit, with a payoff that works
literally and figuratively at once.
"""

import os

ADVICE = "Dad said to learn the janitors' names before the managers'; twenty years on, the janitors still open doors for me."


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    text = ADVICE.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        raise ValueError("entry text fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
