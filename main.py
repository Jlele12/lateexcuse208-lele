#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse (u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "My alarm and my dignity both failed this morning. Rebooting now — I'll be online by 10 and buying the team coffee as an apology tax."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
