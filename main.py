# SPDX-License-Identifier: MIT
"""One-line excuse entry for the It Works On My Machine bounty.

Stores the sentence, then gates and writes it to the output path.
The local clock is the differing thing: three days of borrowed future.
Production's clock is the real one, and there the token dies young.
The three-day gap is the load-bearing mechanism, not decoration.
"""
import pathlib

OUTPUT_PATH = pathlib.Path("/output/entry.txt")


def entry_line() -> str:
    text = (
        "It works on my machine because my laptop's calendar is three days "
        "braver than prod's, until at 10:15 a.m. Tomas's session expired "
        "before his coffee cooled."
    )
    return text


def main() -> None:
    line = entry_line()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"gate: entry must be 1..200 chars, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("gate: entry must be one trimmed line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
