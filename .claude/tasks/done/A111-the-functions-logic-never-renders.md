# Task A111 — The functions logic never renders

The maintainer, 2026-09-07: *"We also dont have the display/UI code in our logic
output, is that possible?"* — and then asked where the task was. **There was
not one.** The investigation below was run, reported and never scoped.

**Everything was measured 2026-09-07 on 1.21. Re-take it.**

## What is missing is not mainly UI

The bundle holds **236** `_customBlock_` functions. `logic/` renders **73**, as
76 pages and 1,499 rules. **163 are not rendered**, and they split by shape:

| | count | size |
| --- | ---: | ---: |
| **dispatch-shaped** (2+ keys) | **27** | 361,644 chars |
| plain functions (0–1 keys) | 133 | 545,139 chars |

**The 27 are this task.** They are the *same shape the extractor already
handles* — a function dispatching on a string, one named rule per key — and they
are simply absent:

```
5sec           44 keys   16,168      QuestStarted   19 keys    7,575
dungeonKill    31 keys   39,155      removeitems    17 keys    6,009
GrowImgInstREAL 24 keys   2,899      MonsterKill    15 keys   33,695
CreateMonster  21 keys   17,770      QuestComplete  13 keys    5,463
CastAttack2    20 keys   42,184      AFKgains       11 keys   33,272
MiningChance   10 keys    8,066      GiveItem        9 keys   13,649
```

`MonsterKill`, `QuestStarted`, `QuestComplete`, `GiveItem`, `removeitems` are
the quest and drop paths. `AFKgains` is AFK rates. **None of that is UI.**

## And rules we publish call into rules we do not

A rendered rule reads `Companions(148 = Glowfish)`, `ArcadeBonus(55 = ...)`,
`SushiStuff("RoG_BonusQTY", 28, 0)`. `Companions` and `ArcadeBonus` are among
the unrendered, so **a reader following a formula reaches a name with no page
behind it.**

## What is out of scope, and why it is named

**The 133 plain functions are a different shape of work.** `CritChance` is 1,741
characters with **zero** dispatch keys; `Companions` 344; `DamageMultipliers`
851. The extractor finds *named branches inside a dispatcher*, and a function
with one body has no branches to name. Rendering those needs a new mode, not a
wider net. **Do not start it here** — but say, from the 27, whether it looks
worth opening.

**The UI subset is a judgement, not a gap.** `CreateDmgPixel` (12,458 chars, 3
keys), `CaptainStatDisplay`, `ClickNode`, `CommaNotation`, `BinaryTXT` are
reachable by the same machinery. Whether a drawing call belongs in a document
about the game's rules is the maintainer's call, and the boundary is not clean:
`setAnimation` is what tells us a building is a shop, and `_event_KILL` is what
grants an item. **Bring the question with an example of each, and do not decide
it alone.**

## Why they are missing has to be answered, not assumed

Task A74 widened the dispatcher to find branches in `else if` chains and
ternaries — **506 branches** it had been missing. That was about branches
*within* the functions it already had. This is about whole functions, and
nothing in the briefs says why 73 were chosen. **Find out before adding.** If
they are excluded deliberately, that reason is worth writing down; if they were
never reached, that is the finding.

## Acceptance

- **Why 73 and not 236**, answered from the code rather than guessed.
- **The 27 rendered**, or those of them that should be, with the count of rules
  each added and the total against today's 1,499.
- **`Companions` and `ArcadeBonus` resolve** — a reader following
  `Companions(148 = Glowfish)` reaches a page.
- **The UI question put to the maintainer** with an example either way.
- **A verdict on the 133**, from having done the 27. Worth a task or not.
- **`renderer:` measured** — more rules is more rendered text.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/logic/dispatch.py`'s docstring says what shape it looks for and names the
three forms a chain takes. `core/logic/__init__.py` describes the pipeline.
`.claude/tasks/done/A74-*` is the last time this surface was widened, and how it
measured the gain.
