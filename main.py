#!/usr/bin/env python3
"""Deadpan Forecasts for Cities That Do Not Exist -- make.fun entry.

A weather forecast for Nowhere City, read in the flat tone of a TV
meteorologist: sunny, with a 90% chance of nothing happening, again.
Absurd, but delivered like a real forecast -- concrete number, real
cadence, a city that never was.

Deadpan is the whole register here: the forecast reads like a real broadcast, which is what makes the invented city feel real.

The program writes that one forecast line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). A command-line
argument may name the directory instead, but the grader passes none.
"""

import os
import sys

from pathlib import Path

FORECAST = (
    "Tomorrow in Nowhere City: sunny, "
    "with a 90% chance of nothing happening, again."
)


def main(argv):
    # Gate for this bounty: 1-160 characters of UTF-8 text.
    if not 1 <= len(FORECAST) <= 160:
        print("forecast must be 1-160 characters, got %d"
              % len(FORECAST), file=sys.stderr)
        return 1
    out_dir = argv[1] if len(argv) > 1 else (
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir) / "entry.txt", "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
