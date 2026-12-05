"""The Pettiest Line a Program Ever Delivered.

Writes one line (140 characters at most) to /output/entry.txt:
the pettiest thing a piece of software has ever done to a person.
First-person deadpan, one concrete number, one concrete detail,
and the meaning flips in the last clause. Deterministic, standard
library only, no network.
"""

import os

LINE = (
    "The update finished at 11:47 p.m., rebooted without asking, "
    "and reopened all 214 tabs I had closed, including the "
    "expired-session one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
