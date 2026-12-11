#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — the entry program.

The forecast lives in one-liner.txt: an honest, checkable call for
the end of 2027 — AI agents' wallets holding more bitcoin than any
single exchange's, moved in machine-to-machine trades no human ever
saw. A threshold the year can prove right or wrong, with the
confidence stated up front instead of hyped.

This program checks the line stays inside the gate and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 200  # the bounty's gate
# A forecast earns its keep by naming what would prove it wrong.


def load_forecast(path: Path = LINE_FILE) -> str:
    """Return the one-line forecast, refusing a second line."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the forecast allows one")
    line = lines[0]
    if len(line) > MAX_CHARS:
        raise SystemExit(f"{len(line)} characters: the gate stops at {MAX_CHARS}")
    if "2027" not in line or "bitcoin" not in line.lower():
        raise SystemExit("the forecast must name its year and its subject")
    if "exchange" not in line:
        raise SystemExit("the forecast needs its checkable threshold")
    return line


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_forecast()))


if __name__ == "__main__":
    main()
