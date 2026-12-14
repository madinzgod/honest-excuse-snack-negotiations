"""The Honest Excuse: one line for the boss, written to /output/entry.txt.

The excuse admits the real shape of a missed deadline: the work itself
was small, and the delay was the daily negotiation about starting it.
"""

import os

EXCUSE = (
    "Sorry it's late — the work took an hour; the four days before it "
    "were me repeatedly losing negotiations with myself about starting "
    "it to the version of me who wanted a snack."
)


def main() -> None:
    # The gate accepts 1..280 UTF-8 characters, not only white space.
    assert 1 <= len(EXCUSE) <= 280 and EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
