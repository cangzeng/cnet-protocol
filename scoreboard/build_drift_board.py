#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derived-only drift board. Reads four local pointer mirrors and renders a
version table. It never writes back to any pillar repo.
"""
import glob
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "scoreboard", "drift-board.md")
# Task-book pointer literal is cnet-protocol@v0.1; definition rows carry
# protocol_version 0.1.0. Accept both vX.Y and vX.Y.Z aliases.
PAT = re.compile(r"^cnet-protocol@v\d+\.\d+(?:\.\d+)?$")


def main():
    files = sorted(glob.glob(os.path.join(BASE, "pointers", "*.txt")))
    if len(files) != 4:
        raise SystemExit("DRIFT_BOARD_REJECT expected 4 pointers, got %d" % len(files))
    lines = ["# cnet-protocol drift board", "", "derived-only; pointers are read from four pillar repos, never written back.", ""]
    for p in files:
        repo = os.path.basename(p)[:-4]
        value = open(p, encoding="utf-8").read().strip()
        if not PAT.match(value):
            raise SystemExit("DRIFT_BOARD_REJECT invalid pointer %s: %s" % (repo, value))
        lines.append("| %s | %s |" % (repo, value))
    lines.insert(4, "| pillar repo | referenced protocol version |")
    lines.insert(5, "|---|---|")
    text = "\n".join(lines) + "\n"
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("DRIFT_BOARD_OK rows=4 derived-only")
    print(text.strip())


if __name__ == "__main__":
    main()
