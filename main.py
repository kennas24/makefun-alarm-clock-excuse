"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Prints the line and writes it to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "I did ring — twice. You snoozed me, called it 'five more minutes,' and now I'm the one on trial?"


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
