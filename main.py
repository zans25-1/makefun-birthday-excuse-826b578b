"""One-line excuse for forgetting a birthday.

The joke: a specific, sheepish scene (a card bought months early and
hidden too well) reframed with one twist (the hiding spot is now a
treasure hunt), so the forgetfulness becomes over-preparation.
"""

import os

LINE = (
    "I didn't forget \u2014 I bought your birthday card in March and "
    "hid it so well it's now legally a treasure hunt."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
