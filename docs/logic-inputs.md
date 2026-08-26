# What the logic's inputs are for

Every rule takes its arguments from the dispatch function that holds it, and
the compiler left nothing of them but one letter. Nothing here is applied:
these are proposals with their evidence, for you to accept, correct or throw
out. A wrong name that looks right is worse than `t`, which at least admits
it is unidentified.

Confirm one by adding it to `overrides/logic_inputs.toml`:

```toml
[[input]]
rule = "AtomCollider.AtomBonuses"
input = "t"
name = "atom"
evidence = "indexes save.Atoms and CustomLists.AtomInfo"
```

Regenerate with `python -m idleonwikibot.tools.logic_inputs --version 1.20a`.

**1,947 inputs across 975 rules.** 813 have evidence of some kind.

**1,134 have none at all** and keep their minified name. That is the
honest state rather than a backlog: an input nothing in the game explains
cannot be named by looking harder at the game.

## This round: 20

| Rule | Input | Proposed | Evidence | Rank |
| --- | --- | --- | --- | ---: |
| `Ninja.ItemStat` | `t` | `ninja` | indexes `save.Ninja` (20 sites) | 1 |
| `Ninja.JadeUpgCost` | `t` | `ninjaUpg` | indexes `CustomLists.NinjaUpg` (16 sites) | 1 |
| `Sailing.BoatSpeed` | `t` | `boat` | indexes `save.Boats` (15 sites) | 1 |
| `Summoning.TomePCT` | `t` | `tome` | indexes `CustomLists.Tome` (14 sites) | 1 |
| `DungeonCalc.ArcadeCost` | `t` | `arcadeUpg` | indexes `save.ArcadeUpg` (12 sites) | 1 |
| `Dreamstuff.UpgMaxLV` | `t` | `dreamUpg` | indexes `CustomLists.DreamUpg` (10 sites) | 1 |
| `Summoning.UnitCost` | `t` | `summonUnit` | indexes `CustomLists.SummonUnits` (8 sites) | 1 |
| `CauldronStats.ResearchSpeed` | `t` | `player` | indexes `save.GetPlayersUsernames` (7 sites) | 1 |
| `Spelunk.RockPOWreq` | `i` | `spelunkRock` | indexes `CustomLists.SpelunkRocks` (7 sites) | 1 |
| `WorkbenchStuff.PlayerBuildSpd` | `t` | `player` | indexes `save.GetPlayersUsernames` (7 sites) | 1 |
| `GamingStatType.SproutValueTOTAL` | `t` | `gamingSprout` | indexes `save.GamingSprout` (6 sites) | 1 |
| `Sailing.BoatValue` | `t` | `boat` | indexes `save.Boats` (6 sites) | 1 |
| `Holes2.Cost_FountainUPG` | `t` | `holeFountUPG` | indexes `CustomLists.HoleFountUPG` (5 sites) | 1 |
| `PostOfficeINFO.BonusAmount` | `t` | `postOffUpgradeInfo` | indexes `CustomLists.PostOffUpgradeInfo` (5 sites) | 1 |
| `RoyalG.OutpostPTSleft` | `t` | `royalMap` | indexes `save.RoyalMaps` (5 sites) | 1 |
| `Sailing.ArtifactBonus` | `t` | `artifactInfo` | indexes `CustomLists.ArtifactInfo` (5 sites) | 1 |
| `Spelunk.RockAmber` | `i` | `spelunkRock` | indexes `CustomLists.SpelunkRocks` (5 sites) | 1 |
| `Spelunk.RockHP` | `i` | `spelunkRock` | indexes `CustomLists.SpelunkRocks` (5 sites) | 1 |
| `Summoning.VaultUpgMaxLV` | `t` | `upgradeVault` | indexes `CustomLists.UpgradeVault` (5 sites) | 1 |
| `Thingies.LegendTalent_MaxLV` | `t` | `legendTalent` | indexes `CustomLists.LegendTalents` (5 sites) | 1 |

Rank 1 is an input used to index one named container more than once; rank 2
is the same with a single site; rank 3 has no indexing behind it, only
literals it is compared against or what callers pass in.
