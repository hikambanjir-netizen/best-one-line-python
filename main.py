"""Best One Line of Python — a fractal hiding in a bitwise AND.

The entry is a single line of Python. Run it and it prints a 32-row
Sierpinski triangle: no imports, no loops written out, no recursion —
just the fact that `x & y == 0` carves a fractal out of a grid of
spaces. Running this program writes that one line, exactly as written,
to entry.txt in MAKEFUN_OUTPUT_DIR (default ./output), after first
executing it to prove it runs as written.
"""

import io
import os
from contextlib import redirect_stdout
from pathlib import Path

ONE_LINE = "print('\\n'.join(''.join('*' if x&y==0 else ' ' for x in range(32)) for y in range(32)))"


def the_line() -> str:
    """The entry, gate-checked: exactly one physical line of Python."""
    if "\n" in ONE_LINE or "\r" in ONE_LINE:
        raise SystemExit("entry must be a single line")
    if not ONE_LINE.strip():
        raise SystemExit("entry is empty")
    return ONE_LINE


def main() -> None:
    line = the_line()
    # Prove the line runs as written, and that it really draws the
    # triangle: 32 rows, the first one solid, the last one a single star.
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(compile(line, "<entry>", "exec"), {})
    rows = buf.getvalue().split("\n")
    if len(rows) != 33 or rows[-1] != "":
        raise SystemExit("entry did not print 32 rows")
    if rows[0] != "*" * 32 or rows[-2] != "*" + " " * 31:
        raise SystemExit("entry did not draw the triangle")
    # A 32-row Sierpinski triangle built this way holds exactly 3**5
    # stars, and row 16 is a solid half-row: the fractal's signature.
    if sum(r.count("*") for r in rows) != 3 ** 5:
        raise SystemExit("entry did not draw a Sierpinski triangle")
    if rows[16] != "*" * 16 + " " * 16:
        raise SystemExit("entry's middle row is wrong")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
