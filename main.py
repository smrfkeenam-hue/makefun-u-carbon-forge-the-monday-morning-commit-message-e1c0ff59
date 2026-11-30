"""The Monday Morning Commit Message.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python stdlib, no network, deterministic.
"""

import os
from pathlib import Path

ENTRY = "fix: prod down after I merged my own PR at 8:58am to quickly fix the thing I broke at 8:57am"


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)

    # Sealed gate: 1-200 UTF-8 characters, not only whitespace.
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.strip(), "entry is only whitespace"
    # The brief asks for one single sentence: no line breaks inside.
    assert "\n" not in text and "\r" not in text, "entry must be one line"

    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")

    # Round-trip check: what landed on disk must be byte-identical.
    written = out_path.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert not written.endswith("\n"), "no trailing newline"
    print(f"wrote {len(text)} chars to {out_path}: {text}")


if __name__ == "__main__":
    main()
