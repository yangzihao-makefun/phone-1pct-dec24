#!/usr/bin/env python3
"""One line: the phone's excuse for dying at one percent.

At 1% the phone stops being a device and becomes a tiny
actor taking its final bow, blaming the flashlight, the
maps app and everyone who said five more minutes.
"""

import os

LIMIT = 140
LINE = ("Tell my charger I loved her, blame the flashlight, "
        "and know I died as I lived: at 1% since Tuesday.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, one line inside
# the cap; output verified.
# Revision pass Dec 24: dying since Tuesday is the twist;
# inside 140 characters, line unchanged.
