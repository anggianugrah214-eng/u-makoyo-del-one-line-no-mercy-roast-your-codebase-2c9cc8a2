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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
