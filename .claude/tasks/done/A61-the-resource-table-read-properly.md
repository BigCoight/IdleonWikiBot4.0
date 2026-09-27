# Task A61 — The resource table, read properly

`extract/resources.py` finds a record's name by scanning for the first
plain-text run in it and finds a sprite's animations by scanning for a
signature. Both were the right thing to write when nothing knew the format's
layout. **The layout is now read out of the bundle** (`extract/mbs_types.py`,
Task A60), and against it the older reader is measurably wrong.

**Everything below was measured on 1.20d, from `archive/bundles/84cff975ded2.js.gz`
and `archive/paks/84cff975ded2.pak`. Re-take it; do not trust it.**

## What is wrong, with numbers

| | |
| --- | ---: |
| records whose name the two readers agree on | 551 of 691 |
| records whose name they disagree on | **140** |
| **sprites** whose name they disagree on | **63 of 63** |
| animations the scan finds | 675 |
| animations the declarations hold | **855** |
| animations whose *position* the scan will vouch for | 534 |

A sprite record's first plain-text run is its **first animation's name**, so
sprite 2 comes back as `mushG` rather than `Monster`, sprite 54 as `h@`, sprite
84 as `TP_Pete` rather than `NPCs`. The actor-to-sprite id agrees 63 of 63 —
`SPRITE_ID_AT = 61` is exactly the declared address of `MbsActorType.sprite`,
and nothing about it needs changing.

## The ordinal, which is the part that matters

`repos/misc/asset_repo.py:_sheet_animations` matches the *k*th animation the
record lists to the *k*th sheet that **exists**, and stops at `Resource.aligned`
where the scan lost count. Its docstring explains why, and it is a workaround for
a reader that cannot see an animation's own id.

**The declarations carry the id, and the id is the number in the filename.**
`sprite-84-37.png` is animation 37. On 1.20d **the declared ids are exactly the
shipped file numbers for 61 of 63 sprites**; the two that differ ship *more*
files than they have animations — sprite 2 has 238 files to 233 animations,
sprite 673 has 57 to 56 — which is spare art with no animation, not a mismatch.

So the ordinal can go, `aligned` can go with it, and the 130 animations whose
positions nobody could vouch for come back. **Check that claim before acting on
it**: the ordinal and the id agree everywhere both can be computed today, which
is why nothing has gone visibly wrong, and the difference only appears where a
file exists with no animation behind it.

## What this changes downstream, which is the whole risk

- `_resources.json` gains 140 corrected names and 180 more animations.
- `AssetRepo._resource_names` names a sprite after its **actor type**, not after
  the sprite record, so the 63 wrong sprite names may reach nothing. **Measure
  it; do not assume it.**
- `AssetRepo._sheet_animations` is what names sprite sheets, and it is where the
  ordinal lives.
- `store/sprites.py` cuts and files monster animations off those names.
- **Every archived capture holds the old names.** A changelog spanning this
  boundary will read our correction as the game's, which is what the `format`
  flag exists to warn about.

## Already decided

Decisions 22 and 24 stand. Task A60 kept both readers deliberately and recorded
why in `context/decisions/archive.md`: the older reader's names are what the
archive already holds, and changing them is a change to shipped data rather than
a bug fix. **This task is that change, made on purpose.**

`extract/mbs_resources.py` already reads the table through the declarations and
is used by `_maps`, `_gameattributes` and the NPC export. One of the two has to
go or the two have to be one; deciding which is part of the work.

## Acceptance

- **The name and animation disagreements are re-measured**, and the count of
  each is in the report.
- **One reader of `resources.mbs`**, or a stated reason for two.
- **The export diffed before and after, by key**, and every changed name
  accounted for: which record, what it was, what it is, and why the new one is
  right. A name that changes for a reason nobody can state is a name to leave
  alone.
- **The sprite sheets are re-cut and looked at.** 130 animations get their
  position back; that is 130 chances to put a real monster's name on another
  monster's picture if the id rule is wrong anywhere.
- `overrides/sprites/sprite_sheets.toml` is where the hand-worked answers live.
  **Say which of its entries the fix makes unnecessary** — an override that is
  now redundant is a maintenance cost with no reader.
- `format` is measured, not judged. It will be `true`.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/extract/mbs_types.py` and `core/extract/mbs_resources.py` for the declared
layout and what it gives; `core/extract/resources.py` for what is there now and
the docstring on `_animations`, which describes the failure this fixes in the
words of somebody who had already been caught by it once;
`repos/misc/asset_repo.py:_sheet_animations` for the ordinal;
`core/store/sprites.py` for what is cut off the result.
