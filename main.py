#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt.

The text is written for the reader who has spent the day weighing other
people's words: it offers them a pause instead of another performance.
Plain, concrete, gentle words; one small room of an image to linger in;
nothing in it that could be cut.
"""

import os

TEXT = (
    "Thank you for staying with this one a little longer than you had to. "
    "You have read a thousand thank-yous today, most of them in a hurry, "
    "and none of them asked how your day was going, so this one asks. "
    "Somewhere, while you were reading, a kettle came to the boil and "
    "nobody was in a rush to pour it. A window was left open to the "
    "evening, and the light coming through it was the colour of weak tea. "
    "A chair was still warm from someone who had just stood up, and would "
    "be back in a minute. None of that was for you, and all of it is yours "
    "now: a small, quiet room inside a long day, where nothing is being "
    "scored and nothing is next. The work you did today, the careful "
    "reading, the fair call, mattered to people you will never meet, who "
    "will sleep a little easier because of it. When you put this page "
    "down, take the evening with you. It was yours all along."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate counts Unicode code points: 1 to 1000, not only whitespace.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text is {len(TEXT)} code points, must be 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry text must not be only whitespace")

    # The grader mounts /output and runs as an unprivileged user: create the
    # directory if it is missing, but never remove it.
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
