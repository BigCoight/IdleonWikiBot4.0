"""Stage 3b: the game's compiled formulas, rewritten into something readable.

```
locate ──> dispatch ──> rewrite ──> annotate ──> markdown
           (branches)   (readable)  (names)      (pages + _rules.json)
```

The output is prose-shaped pseudo-code, not JavaScript, and two conventions in it
carry most of the weight.

**`save.` marks a read of the player's own save file.** It is not decoration:
`Research` and `TowerInfo` are each both a shipped table *and* a save attribute,
and without the prefix a player's research levels would be annotated with a
table's meaning.

**A minified name is not a name.** Where the compiler invented an identifier it
is left as unidentified rather than reported, because "entry 35 is N" looks like
an answer and is not one.

`_rules.json` is written alongside the pages, and is what `diff/logic.py`
compares -- an old bundle cannot be re-fetched, so a version's rules have to be
written down while its bundle is still to hand.
"""
