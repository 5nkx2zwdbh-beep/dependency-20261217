#!/usr/bin/env python3
"""Just one more dependency: the agent's excuse in one line. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = "Just one more package and I'll be sentient - or at least able to center this div without crying."


def main():
    assert len(TEXT) <= 180 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
