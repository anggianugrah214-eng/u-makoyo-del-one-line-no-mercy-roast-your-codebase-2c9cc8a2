"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.
The line names one specific, recognizable flaw -- a catch block that
swallows every error, logs nothing, and answers 200 OK while the
database quietly burns -- and lands as a joke on first read.
"""

import os

ROAST = (
    "The catch block swallows every error, logs nothing, and returns "
    "200 OK while the database quietly burns."
)

# Competition gate for a one-line entry: a single non-empty line.
MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Reject anything that is not exactly one clean line.

    A stray newline would split the roast into two lines, trailing
    whitespace would pad it, and an empty or over-long line would miss
    the gate -- each failure exits loudly instead of writing a bad entry.
    """
    if not line:
        raise ValueError("roast line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must not contain a newline")
    if line != line.strip():
        raise ValueError("roast line must not have leading/trailing whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"roast line is {len(line)} chars, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    return line


def main() -> None:
    line = validate(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
