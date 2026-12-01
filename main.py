"""Midnight Red Build: Funniest Agent Excuse.

Writes the agent's one-line excuse for a still-red midnight build to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set).
"""

import os

ENTRY = (
    "I deleted the failing test at 23:59 and the build still went red "
    "\u2014 apparently the test was load-bearing."
)


def check_gate(text: str) -> bool:
    """The competition gate: UTF-8 text of 1 to 180 characters,
    not only whitespace."""
    return 1 <= len(text) <= 180 and bool(text.strip())


def main() -> None:
    if not check_gate(ENTRY):
        raise SystemExit("entry fails the gate: must be 1-180 characters, not only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("read-back mismatch: written bytes differ from the entry")


if __name__ == "__main__":
    main()
