#!/usr/bin/env python3
"""Just One More Dependency.

Brief: the funniest single line an AI agent could give for why it
needs just one more dependency - install bloat, transitive chains
and the one tiny helper package, tight enough for a single read.
Hand-written 2026-12-17; verified locally against the brief.
"""
import os
from pathlib import Path

TEXT = (
    "Just one more package and I'll be sentient - or at least "
    "able to center this div without crying."
)


def main():
    assert len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    assert "package" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # sentience pending one more package


if __name__ == "__main__":
    main()
