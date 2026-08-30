# What each entry of a ragged section holds

A shipped table whose rows are different widths has no header, so
`HolesInfo[42]` is a number with no name. Worked out by finding where the game
itself reads the entry: a named rule inside a dispatching function is strong
evidence, the enclosing function alone is weaker.

**One file per section.** `HolesInfo.toml` holds every entry whose
`section = "HolesInfo"`, and no other file may hold one. They are read back as
one list, so nothing above `repos/overrides.py` can tell there is more than one
file. What the split buys is that a regeneration touching `HolesInfo` cannot
rewrite the file holding `RANDOlist`.

**These files are written by code, and the write merges.** A regeneration keeps
every entry already here, including ones it could have named itself, and adds
the ones it found that were missing. It does *not* keep comments between
entries: the writer rebuilds each file from its header and its entries, so a
note you want to survive goes in the header or in `note = "..."` on the entry.

Before the merge existed a run replaced the file outright, and five hand-worked
entries were lost that way the first time it ran after they were added --
silently, which makes "edit freely" a trap rather than an invitation.

```toml
[[entry]]
section = "HolesInfo"
index = 54
name = "JarBonuses"
evidence = "rule"
```

## What the evidence values mean

- `rule` -- a named rule inside a dispatching function reads this entry. The
  strongest of the three: the game's own code has a word for the slot.
- `function` -- only the enclosing function reads it. That says which system the
  entry belongs to and not what it holds.
- `content` -- the entry names itself: a list of 15 place names beside a list of
  15 depths, read by a repository about tunnels, is not a guess in the way a
  size coincidence is. Weaker than `rule` and stronger than nothing, and always
  written with a `note` saying what the contents are.

A size or shape coincidence is none of these and is not evidence at all.

## A name that claims more than one slot is not printed

A label is worked out from the rule that reads the slot, so when one rule reads
five of them the label lands on all five, reads as a name for each and
identifies none. `shared_index_names()` finds those and the annotator leaves
them bare; the slots go to `reports/unknown-indexes.md` instead.

Regenerate with:

```bash
python -m idleonwikibot.core.tools.reports.index_atlas --source <3.0 tree> --version <n>
```
