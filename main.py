"""The funniest thing your phone would say if it could talk.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "You've deleted the same photo eleven times and kept it anyway. "
    "I'm not your phone anymore, I'm your therapist with a cracked screen."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
