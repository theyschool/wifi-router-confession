"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession — a single line — to /output/entry.txt.
The joke is built from details only a router owns: a blinking status
light, a closet it was banished to, and a death timed for movie night.
The punchline is saved for the last three words.
"""

import os

LINE = (
    "For three years I've blinked 'get me out of this closet' in Morse "
    "code — dying mid-movie every night is me raising my voice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
