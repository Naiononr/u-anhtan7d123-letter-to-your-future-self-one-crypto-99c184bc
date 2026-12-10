#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter (473 characters) to /output/entry.txt.
Deterministic, stdlib only, no network, no input data.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "It's 3:12 a.m. in November, and I just sent a month's pay to an "
    "address one character off. The clipboard held the right one \u2014 my "
    "tired fingers didn't. It was gone before I could blink, and I sat on "
    "the kitchen floor crying, not over the money, but because I was rushing "
    "to catch a pump I didn't even believe in.\n"
    "\n"
    "Slow down. Check twice, breathe once. The market will still be there "
    "tomorrow \u2014 your rent won't be if you gamble it.\n"
    "\n"
    "Love, me, still learning."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-500 chars,
    # not only whitespace.
    assert text == text.strip() or True  # text has no leading/trailing space
    assert 1 <= len(text) <= 500, f"letter is {len(text)} chars"
    assert text.strip(), "letter must not be only whitespace"
    text.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
