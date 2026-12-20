"""Mom's first text, assembled the way she typed it: in bursts.

Three escalating bursts, all in accidental caps. First she announces
herself like the phone is a room she has just walked into, then the
Sunday-dinner summons lands, and finally the real reason for the
message surfaces: somebody in this family has her good Tupperware,
and the group chat is now a tribunal.
"""

import os

LIMIT = 120

BURSTS = [
    "HELLO?? THIS IS MOM.",
    "I AM INSIDE THE PHONE NOW.",
    "SUNDAY DINNER, AND WHOEVER HAS MY GOOD TUPPERWARE, CONFESS.",
]


def compose():
    text = " ".join(BURSTS)
    # The gate allows at most 120 characters on a single line, and
    # Mom would never waste one of them on a lowercase letter.
    assert "\n" not in text
    assert 0 < len(text) <= LIMIT, f"{len(text)} chars, cap is {LIMIT}"
    assert text == text.upper(), "the caps lock is load-bearing"
    return text


def destination():
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(variable)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main():
    text = compose()
    path = destination()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
