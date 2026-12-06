#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry program (stdlib only).

Reads entry.txt shipped in this repository, validates it against the
competition gate (RULES.txt: UTF-8 text, 1-280 characters, not only
whitespace) plus the entry's own shape rules, then copies it byte-for-byte
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

No network, no imports beyond the standard library, no reading anything
outside this repository.
"""

import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_PATH = HERE / "entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280
TARGET_MOMENT = "00:00 UTC on 8 December 2026"

# Words that would turn a definite call into a hedge — the judge scores
# a sharp, checkable claim, so any of these is a hard failure.
HEDGE_WORDS = (
    "maybe", "might", "could be", "possibly", "perhaps", "probably",
    "likely", "around", "approximately", "roughly", "about $",
    "or so", "if ", "either", "somewhere",
)

# Exactly one price call, in the first sentence, in this fixed form.
CALL_RE = re.compile(r"Bitcoin will trade at \$[0-9][0-9,]* at 00:00 UTC on 8 December 2026\.")
# A second target or a range would make the call ambiguous.
RANGE_RE = re.compile(r"\$[0-9][0-9,]*\s*[-–—]\s*\$?[0-9]")


def fail(message):
    print(f"main.py: FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    try:
        raw = ENTRY_PATH.read_bytes()
    except OSError as exc:
        fail(f"cannot read entry.txt: {exc}")

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")

    # Gate (RULES.txt): 1-280 characters, not only whitespace.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        fail(f"entry is {len(text)} characters, gate requires 1-280")
    if not text.strip():
        fail("entry is only whitespace")

    # Shape: exactly two sentences — the call, then one sentence of reason.
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) != 2:
        fail(f"entry must be exactly 2 sentences, found {len(sentences)}")
    if not text.endswith("."):
        fail("entry must end with a period")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")

    # Exactly one definite price call, naming the judged moment.
    calls = CALL_RE.findall(text)
    if len(calls) != 1:
        fail(f"expected exactly 1 price call, found {len(calls)}")
    if TARGET_MOMENT not in text:
        fail("entry does not name the judged moment (00:00 UTC on 8 December 2026)")
    if RANGE_RE.search(text):
        fail("entry contains a price range or a second target")

    # No hedging: one number, one reason, stated flat.
    lowered = text.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            fail(f"hedge word found: {word!r}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw)

    # Verify the copy is byte-identical before reporting success.
    if out_path.read_bytes() != raw:
        fail("output differs from entry.txt")
    print(f"main.py: wrote {len(raw)} bytes / {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
