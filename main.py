"""One-line review of my own life in 2026, written like a film critic.

Entry for the make.fun competition "Funniest One-Line Review of Your
Own Life in 2026". Writes a single line to /output/entry.txt.
"""

import os

# Revised for a sharper turn: the January resolution curdles into
# eleven months of generously sponsoring strangers' fitness.
LINE = (
    "★★☆☆☆ — He bought a gym membership in January, then spent "
    "eleven months generously funding strangers' fitness from his couch."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        # Local run without permission to create /output.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
