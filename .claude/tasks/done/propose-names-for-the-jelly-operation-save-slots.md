# Propose names for the Jelly Operation's save slots

**Touches:** `overrides/names/save_indexes/` (a new `Research.toml`)

## What and why

Build 25394689 saves Jelly Operation under `save.Research`, and nothing names a
slot of it. The regenerated developer report lists `Research -- 0-2, 4-5, 7-9,
11-12, 16-18`; **16, 17 and 18 are new on 1.22 and every read of them is a
`JellyOperation` rule.** `save.Research` is the save and `CustomLists.Research`
the shipped table -- the table's 44, 47 and 50 are named; the save's slots are
not.

## Measured on 1.22

| Slot | Read by | What the rule does with it |
| --- | --- | --- |
| `[16][0..8]` | `CellLV_tot`, `CellExpREQ`, `MainAtkDMG` | summed over the nine cells; `20 * 1.3^[16][t]` |
| `[17][e]` | `UpgradeQTY`, `UpgCost`, `CanWeBuyUpg` | multiplies `JellyUPG[e][3]`; compared to `JellyUPG[e][1]` |
| `[18]` | `SlotUnlocked`, `SlotPurchasesLeft` | a list; `s in [18]` over `CustomLists.Research[50]`, and its length is subtracted from purchases |
| `[7][9]` | `RoG_BonusQTY`, `SlotUnlocked` | `> t` gates `CustomLists.Research[47][t]` |
| `[7][11]`, `[7][12]`, `[7][13]`, `[7][14]` | `CanWeBuyUpg`; `DPSmulti`; `FeverBonus`; `BloodcellDaily` | compared to `UpgCost`; logged; compared to the fever index; scaled by upgrade 38 |

`[7][9]` to `[7][14]` are two brackets deep, which the README's path spelling
covers.

## What to build

A `proposed` entry for each slot a rule's arithmetic settles -- the upgrade level
at `[17]` is the clearest -- with the rule quoted as evidence, and nothing for a
slot the arithmetic leaves open. **Proposed, not confirmed**: a rule shows what
the save is used for, which is the route the README ranks below the developer.

## Acceptance

- Each entry quotes the rule it came from.
- `logic --with-proposals --version 1.22 JellyOperation UpgradeQTY` shows the
  proposal marked `?`; default output is unchanged.
