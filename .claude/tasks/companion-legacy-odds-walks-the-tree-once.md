# The legacy companion odds reader walks the bundle once

**Touches:** `facts/misc/companion_legacy_odds.py`

`companion_legacy_odds` is the slowest fact on 1.22: **17.4 s** of a 262 s facts
pass (`.claude/context/state/typed-facts.md`). It reads the whole file
(`at=WHOLE_FILE`) and walks the root in Python with `walk(body)` at four places
(lines 81, 97, 122 and 131); one Python walk of the 1.22 bundle is 8.1 s over
10.7 M nodes (`.claude/context/state/facts-pass-timing.md`). The pass-wide
`remembered` shares tree-sitter queries, not Python walks, and holding a 10.7 M
node list for the whole pass is not an option.

Read the nodes the reader needs in one walk, or as tree-sitter queries through
`code_literals.matches`, which a pass shares.

Acceptance: the `companion_legacy_odds` record equal as parsed on 1.22 and
1.00; its time in the pass before and after.
