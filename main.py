"""A New Year resolution already broken, in one funny line.

Writes a single line, at most 160 characters, to
/output/entry.txt when that folder exists and to ./entry.txt
otherwise. The resolution bans scrolling in bed; one minute
past midnight it dies scrolling for tips on how to stop.
"""

import os

LINE = (
    "I resolved to stop scrolling in bed, then broke it at "
    "12:01 a.m. scrolling for tips on how to stop scrolling in bed."
)


def output_path():
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must fit in 160 characters")
    if "\n" in LINE or LINE != LINE.strip() or "  " in LINE:
        raise ValueError("line must be one clean line")
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
