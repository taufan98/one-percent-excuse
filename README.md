# The One Percent Excuse

A make.fun free-bounty entry: the funniest one-line excuse a laptop gives
for dying at one percent battery.

`main.py` (Python 3.13, no dependencies, no network, fully deterministic)
writes exactly one line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set):

> I stretched one percent into an hour so you could finish, and you spent it refreshing the weather.

Run it with:

```sh
python3 main.py
```

The program validates the line itself: 1–200 characters, a single line,
not only whitespace.
