"""What You'd Do With Your Last $100 — entry program.

Writes a single line (<= 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.

Stdlib only. Deterministic: the same line on every run.

Angle: repay a debt, don't spend it. The last $100 goes back to the
friend who lent it last winter and never asked for it — concrete buy
(the $100 itself), concrete moment (last winter), honest turn (broke
is survivable; broke and owing the one person who trusted you is not).
"""

import os

LINE = (
    "I'd give my last $100 back to the friend who lent it to me "
    "last winter and never once asked for it, because being broke "
    "is survivable but being broke and owing the one person who "
    "trusted you is not."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
