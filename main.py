"""Funniest One-Line Performance Review — a make.fun one-liner entry.

The program prints the line and also saves it to /output/entry.txt,
which is what the bounty grader reads. The line is a single line of
at most 140 characters, checked by the assertion below before anything
is written anywhere.
"""

LINE = (
    "Performance review: exceeds expectations at asking vague questions; "
    "needs improvement at reading the answers."
)

MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE, "the line must stay on one line"
    assert 1 <= len(LINE) <= MAX_CHARS, "the line must fit the 140-character cap"
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
