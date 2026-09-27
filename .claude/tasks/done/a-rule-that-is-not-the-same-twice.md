# A rule that is not the same twice

Found while measuring task A102's `renderer` flag, which is what the measurement
is for. **`DungAction` renders differently on two runs of identical code.**

Measured 2026-09-06 on 1.21, `logic --version 1.21 --all`:

| | |
| --- | --- |
| rules rendered | 1,499 |
| rules that differ between two runs of the same code | **1** |
| `PYTHONHASHSEED=0`, two runs | **0 differ** |

So it is the string-hash class, the same one `context/state/structural.md`
already records for the asset-family report -- **not** the seeded-RNG class task
53 fixed in the GIF writer.

## What moves

Two synthesised temporaries swap which is which:

```
-SceneEvents_n_value  = getValueForScene(save.SceneEvents_n, "_RoomID") == 25
-SceneEvents_n_value2 = getValueForScene(save.SceneEvents_n, "_RoomID") == 14
+SceneEvents_n_value  = getValueForScene(save.SceneEvents_n, "_RoomID") == 14
+SceneEvents_n_value2 = getValueForScene(save.SceneEvents_n, "_RoomID") == 25
```

and every use of them follows, so one rule's text moves by 36 lines of diff.

## Where

`core/logic/values.py:212 _candidates` returns a **`set[str]`**, and
`core/logic/values.py:151 _next_value` picks the best of it with `saved >
best[0]` -- a strict comparison, so **a tie is broken by set-iteration order**,
which is string-hash order and differs per process. The two values above are the
same length and save the same number of characters, so they tie exactly.

## Why it matters, and how much

`_rules.json` is what `archive capture` files verbatim and what the logic diff
compares, so **a rule that differs from itself reports as the game changing
it**. It is one rule of 1,499 rather than 590 files of 590, which is why this is
a task and not an emergency -- but it is the same defect as task A53 in a second
place, and the changelog's whole design rests on telling "the game changed" from
"the build differs".

Seeding is not the fix here and neither is `PYTHONHASHSEED`, which reaches every
other caller: **the tie wants a rule.** Ordering the candidates -- by length then
by text, say -- makes the choice a pure function of the rule, and the pick stops
depending on which of two equal names the set happened to yield first.
