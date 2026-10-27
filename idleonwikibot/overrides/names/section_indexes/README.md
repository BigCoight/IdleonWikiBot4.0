# What each entry of a ragged section holds

CHECKED BY: `core.wiki.override_claims.index_claims` on every update: each entry a repository reads by name is still where its `first` says; an entry a rule names is claimed only on the builds whose code names the rule.

A shipped table whose rows are different widths has no header, so
`HolesInfo[42]` is a number with no name. Worked out by finding where the game
itself reads the entry: a named rule inside a dispatching function is strong
evidence, the enclosing function alone is weaker.

**One file per section.** `HolesInfo.toml` holds every entry whose
`section = "HolesInfo"`, and no other file may hold one. They are read back as
one list, so nothing above `repos/_core/overrides/` can tell there is more than one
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
- `developer` -- the game's author said so, in `docs/developer-notes.md`.
  **The only one that outranks `rule`, and the only one that may correct it.**
  A rule's name is the game's word for what *reads* the entry, which is not
  always what the entry is: `Research[32]` was `UpgCost` from the rule that
  reads it, and the author says it is the order the sushi upgrades are listed
  in -- which its 45 entries, a permutation of 0 to 44 against a `SushiUPG` of
  45 rows, bear out. Always written with a `note` quoting them.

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
