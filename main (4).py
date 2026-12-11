"""One-line entry for the make.fun bounty "One Line: The Moon's Review of Earth".

The Moon reviews Earth after four billion years: it pulled the oceans,
watched the city lights blink on, and found one species that stares
back at it and calls that staring romance. Funny and quietly
devastating, in the Moon's own voice, in a single line.
"""

import os

LINE = "I pulled your oceans for four billion years; you repaid me with city lights, and one species that stares back and calls it romance."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty allows one line of at most 140 characters: refuse
    # to emit anything longer or multi-line rather than submit it.
    assert len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"
    assert "\n" not in LINE, "line must be a single line"
    # One print, one line: the entrypoint's whole job is to emit
    # the line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
