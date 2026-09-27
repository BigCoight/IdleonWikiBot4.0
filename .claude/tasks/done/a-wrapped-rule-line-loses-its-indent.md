# A wrapped rule line loses its indent

Found while reading the rules Task A112 added; **it is not from that task**, and
it is in the console view only.

`logic/report.py:_wrap_line` keeps a line's indentation in the continuations it
writes and drops it from the first one:

```python
indent = " " * (len(line) - len(line.lstrip()))
...
for token in line.split(" "):
    current = f"{current} {token}" if current else token
```

`line.split(" ")` on an indented line yields empty strings for the indent, and
`if current else token` throws every one of them away, so the first piece comes
back at column 0 while the rest are indented by `indent + 4`. The result reads
as a statement that has left its block:

```
    if save.TimeAway.GlobalTime - save.TimeAway.Player > 120:
s = floor(cache.DNSM.AFKrewMapz.Time / 3600 * floor(HourlyKillRate("Mining")))
        i[save.AFKtarget] = s
```

**Reproduced on `main`** at 04fe5f3, with no bundle involved:

```python
from idleonwikibot.core.logic.report import _wrap
_wrap("    " + "save.Thing[0] * " * 12 + "1", 96)
```

## What it does and does not affect

**Not the stored formula and not the markdown pages.** `Deciphered.formula` is
unwrapped, `_rules.json` holds that, and `logic/markdown.py` folds with
`logic.layout.wrap` instead. This is `Deciphered.render()`, which is what
`logic --function X --key Y` prints in a terminal.

It has been invisible because the rules that wrap are the long ones, and the
long ones are the ones nobody reads in a terminal. Task A112 made it visible by
rendering `AFKgains`, whose branches are 33 KB of nested statements.

## What to do

Emit the indent before the loop rather than let the first token stand in for it,
and add a test with an indented line -- there is none, which is why it survived.
`tests/test_layout.py` covers the other folder.
