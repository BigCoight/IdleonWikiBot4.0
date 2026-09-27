# Task A96 — One rule in 1,497 is not reproducible

**Measured 2026-09-06 on task A88's branch**, re-deriving 1.20d
(`84cff975ded2`) three times with identical code over the identical archived
bundle, through `changelog 1.20d <new> --rebuild`.

| run | `rules.json` | bytes |
| --- | --- | ---: |
| first | `37a9ca3d67e0d1f6` | 887,995 |
| second | `37a9ca3d67e0d1f6` | 887,995 |
| third | `921f8584781e85df` | 887,995 |

`921f8584…` is also exactly what the main checkout's own cache entry for 1.20d
holds, written weeks earlier by different code. So the two outputs are not a
change anybody made; the same code produces both.

**One rule of 1,497 differs**, and the keys and their order are identical:

```
DungAction.SwitchActivated
```

Two hoisted temporaries of equal length swap which value they take:

```
run A   SceneEvents_n_value  = getValueForScene(save.SceneEvents_n, "_RoomID") == 25
        SceneEvents_n_value2 = getValueForScene(save.SceneEvents_n, "_RoomID") == 14
run B   SceneEvents_n_value  = getValueForScene(save.SceneEvents_n, "_RoomID") == 14
        SceneEvents_n_value2 = getValueForScene(save.SceneEvents_n, "_RoomID") == 25
```

## Why it matters

The archive stores the deciphered logic as **text**, and a changelog counts
differences in that text. A rule that comes out differently from one run to the
next is a rule a comparison can report as changed when the game did not change
it -- which is the distortion re-derivation exists to remove, arriving from
inside re-derivation. It is one rule today; nothing says the ordering that
produces it is confined to one rule.

It is also why a cached re-derivation is worth more than the seconds it saves:
two builds re-derived in the same run agree with each other, and two re-derived
weeks apart may not.

## Where to look

`core/logic/simplify_hoists.py`. `_repeated_reads` ends
`sorted(found, key=len, reverse=True)`, which is **not a total order**: two
units of the same length keep whatever order they arrived in, and these two are
the same length. `_units` and `counted` are both deterministic, so the ordering
that varies is upstream of them -- the statements handed in, or the naming pass
that assigns `_value` and `_value2`. `taken`, `written` and `names` in that
module are all sets, and all three are used for membership rather than
iterated, so none of them is the obvious source.

A first step is to make the sort a total order (`key=(len(one), one)`) and
re-derive 1.20d twice; if the two runs then agree, the ordering was the only
non-determinism reaching the text. That is a renderer change and would need a
`renderer:` bump, which makes every archived capture behind and every next
comparison re-derive both sides once.

## How to reproduce

```bash
python -m idleonwikibot changelog 1.20d 1.21 --rebuild --no-markdown
```

twice, hashing `generated/cache/rederived/84cff975ded2/rules.json` between the
two. It is about five minutes a run.
