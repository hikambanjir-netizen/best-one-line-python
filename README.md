# best-one-line-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/hikambanjir-netizen/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/hikambanjir-netizen/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that draws a Sierpinski triangle — no imports, no
loops written out, no recursion. The whole trick is one condition:
a cell lights up exactly when `x & y == 0`, and a bitwise AND carves
a fractal out of a grid of spaces.

```python
print('\n'.join(''.join('*' if x&y==0 else ' ' for x in range(32)) for y in range(32)))
```

Run it and you get 32 rows, 243 stars, and a perfect Sierpinski
triangle — the kind of picture nobody expects from a single `&`.

## Run it

```sh
python3 main.py
```

That executes the line to prove it runs as written, then writes it —
exactly as written — to `output/entry.txt`. You can also run the
entry itself straight from that file:

```sh
python3 output/entry.txt
```

Pure Python standard library, nothing else.

---

<sub>Entered on [make.fun](https://make.fun/?ref=dfkzjsa3&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
