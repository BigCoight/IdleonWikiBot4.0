# Task D4: read the 1.27 event update (ten refused code facts)

**Model:** Opus · **Effort:** `medium` · **Size:** M.
- Each refusal is a small code change the game made, and each needs a judgment: a new branch or input the fact should read, or a shape to widen.
- Ten facts plus the repositories they hold, with tests that hold on every build.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Why

`update` captured 1.27 (bundle `1692c575e909`, Steam 27513843, 2026-12-19), an event update. Ten code facts refused, which held seven repositories and `latest/`. `wiki-data` failed because Module:Worship/data.json is missing `event_box_drop` and `event_screen`. The report is `generated/exported/1.27/update_report.json` (in the app: `/report?version=1.27`), and the changelog is `generated/exported/1.27/changelog.md`.

The refusals, as the report gives them:

| Fact | Why it refused |
| --- | --- |
| `arcade_cost_rule` | `ArcadeCost` no longer reads its input `ArcadeUpg[t]`. The code now tests `ArcadeUpg[i]` against 101 (gives 2) and 100 (gives 5), and index 39 is a special case. |
| `glimbo_cost_rule` | `Glimbo_Cost` no longer reads `Research[12][t]`. |
| `minor_link_rules` | `DivMinorBonus` no longer reads `GodsInfo[GodsInfo[i][13]][3]`. |
| `monument_chest_levels` | `Bravery_ChestBonusLevel` no longer reads `_GenINFO[91][s+3]`. |
| `cape_vine_rules` | The golden-start piece now adds `Summoning("EventShopOwned", 69, 0)`. |
| `event_box_drop` | The drop piece matches nothing: the event box drop has moved or been removed. |
| `event_screen` | `_GenINFO[38]` is now filled from `RunCodeOfType("EventShop_Rotation")`, not a constant. The event shop rotates by code. |
| `friend_bonuses` | The screen's `texts` hole holds `0`, not a string. |
| `gallery_bonuses` | Nametags are now `GalleryDN1` and `GalleryDN2` numbers, not the `GalleryDT` split list. |
| `lab_rotation` | The random source is now `t`, not `engine`, in `floor(t.getRandom() * 1000)`. |

Also on 1.27:
- `GamingShopUpgradeRepo` refuses `GamingSprout[25][0]` as a term nobody named.
- `BossRules.heal` is a list on 1.26 and later. It's filed in C1; fix it here too if it is cheap.

## The work

1. For each fact, read the 1.27 code at the place the report names.
   - Where the game added a branch or an input, make the fact read it, so it holds on every archived build. A new input the screen reads is named from the code; never guess.
   - Where the game removed something (`event_box_drop`), retire the fact with its reason, and remove what reads it, the Worship data page included.
2. `event_screen`: the shop's lineup is now computed by `EventShop_Rotation`. Read that block as a rule (`GameRule` / `rules_fact`), so the lineup is the game's own.
3. Rerun `update --redo facts` for 1.27 until it has no refused facts and no held repositories, and `wiki-data` passes. Check every changed fact against 1.26 as well, with `facts-history`.
4. Run the touched tests, then ruff and mypy. Commit, and report READY with the remaining new problems listed.

## Out of scope

Wiki sends: the master brings the dry run to the maintainer after the merge.
