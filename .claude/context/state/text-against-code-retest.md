# The re-test: known bugs, with the rule tool (1.27a)

50 readings: 24 of 21 known rows that were not held back in the pilot, unmarked among 26 others. Two Sonnet readers, one Opus reviewer
with `try-rule` and `bonus-sweep`. 347,000 tokens: 91,000 (12 readings), 150,000 (38), 106,000 (11 claims). The files are in the shared
notes folder, `L4-retest/`; they name the test rows, so no reader is given them.

| Open bugs with evidence (14) | |
| --- | --- |
| found (10) | Amber Supply Swap, Parchment Doubleprint, The Winz Lantern, Emerald Relic, Ashen Urn, PREHISTORIC_SET, reindeer, GIFTS ABOUND, Gambit Grandmaster, Uncanny Ability |
| unsure (1) | StampC24: the page does not list a group's members |
| missed (3) | Bonus 68 (`else 1` for the other bars), Nobisect's scaled efficiency, Deathskull's third slot |

- Three open bugs have no evidence page: Quickpay Fee, Silver Jellyfish: Obol MISC, Lavendar.
- The checks of `update-checklist` report StampC24, Nobisect and Quickpay Fee without a reader.
- Controls (7): 6 agree, 1 unsure (Cove 14, the same missing group), none called a disagreement.
- Others (26): one disagreement, TROLL_SET, real and already judged in `text_effect.toml`. False findings: 0 of 11.
- The reviewer let all 11 stand; no false claim reached it, so its power to refute one is not shown.
- Tobiko Maki was wrong in the known answers: 10% is shown and paid. It is a control now.
- These bugs were known while the instructions were written, which name tiers, caps and fixed numbers: an unseen area may do worse.

## The bad code and the fixed code

The game's code as the logic pages write it, then the same expression changed to do what the text says. The fixes are proposals: none was
run in the game.

### SailingArtifactRepo: The Winz Lantern

The text writes a multiplier (1.25x), but the artifact is one term of a sum with other bonuses, so it is worth less than its figure whenever another term is above 0.
Shown: 2.75x at the verisimilitude tier (1.25x with the bonus seventupled); 1.25x at the first tier. Applied: 2.14x at the verisimilitude tier (1275.43 / 594.941) and 1.16x at the first (692.153 / 594.941), with every other term read as 1; the full figure only when the other terms are 0.

```
bad:   (1 + (…4 other terms… + Sailing("ArtifactBonus", 32, 0)) / 100)
fixed: (1 + (…4 other terms…) / 100) * (1 + Sailing("ArtifactBonus", 32, 0) / 100)
```

### SailingArtifactRepo: Emerald Relic

The tier formula matches the texts for tiers 2 to 4 on odd treasures (1.30x, 1.60x, 1.90x), then gives 1.90x, 2.50x and 2.50x where the texts say 2.50x, 3.20x and 5.00x. On even treasures the tier part is also summed with +150, so it is worth less at every tier.
Shown: 5.00x at the verisimilitude tier. Applied: 2.50x on odd treasures (3.75 / 1.5) and 1.60x on even treasures (6 / 3.75) at tier 7.

```
bad:   (1 + ((i + 1) % 2 * 150 + (30 * floor(save.Sailing[3][7] / 2) + 30 * floor(save.Sailing[3][7] / 3))) / 100)
fixed: (1 + (i + 1) % 2 * 150 / 100) * (1 + max(0, Sailing("ArtifactBonus", 7, 1) - 20) / 100)
```

### SpelunkingUpgradeRepo: Amber Supply Swap

The main drop chance is divided by 10 as the text says. The chance of further Amber on a drop, a separate roll, is divided by 20, which the text does not say.
Shown: 10x less often. Applied: main chance 0.375 to 0.0375 (10x less); extra Amber chance 0.15 to 0.0075 (20x less), at level 1.

```
bad:   1 / (1 + 19 * Spelunk("ShopUpgBonus", 67, 0)) * ((5 + (
fixed: 1 * ((5 + (
```

### EquipmentSetRepo: PREHISTORIC_SET

Spelunking gets the full 2x, but Research, also a World 7 skill, takes at most 50 of the set's 100 and adds it to a sum with other bonuses.
Shown: 2x Research EXP. Applied: 1.5x with every other term 0 (1 to 1.5); 1.20x with every other term read as 1 (6.1251 to 7.37818).

```
bad:   (1 + (…21 other terms… + min(50, GetSetBonus("PREHISTORIC_SET", "Bonus", 0, 0))) / 100)
fixed: (1 + (…21 other terms…) / 100) * (1 + GetSetBonus("PREHISTORIC_SET", "Bonus", 0, 0) / 100)
```

### SpelunkingUpgradeRepo: Uncanny Ability to Find Narrow Passages

The screen writes a multiplier (1 + value/100), but the upgrade shares its sum with the bubble M11, so with that bubble levelled it is worth less than shown. Alone it matches: the average goes from 1 hole to 2.2. The limit of 3 holes cuts it further when both are high.
Shown: 2.20x at level 10. Applied: 1.5x at level 10 with M11 set to 100 as an example (2 holes to 3); 2.20x only while M11 is 0.

```
bad:   floor(min(3, max(1, 1 + (randomFloat() + (Spelunk("ShopUpgBonus", 18, 0) + cache.DNSM.AlchBubbles.M11) / 100))))
fixed: floor(min(3, max(1, randomFloat() + (1 + Spelunk("ShopUpgBonus", 18, 0) / 100) * (1 + cache.DNSM.AlchBubbles.M11 / 100))))
```

### SailingArtifactRepo: Ashen Urn

The limit is 200 + 200 * (tier - 1), which matches every tier's text up to transcendent (1200) but gives 1400 at verisimilitude, where the text says 1600.
Shown: up to Lv 1600 at the verisimilitude tier. Applied: up to Lv 1400 at the verisimilitude tier (15x Divinity where 1600 levels would give 17x).

```
bad:   min(cache.DNSM.CalcTalentMAP[620], 200 + 200 * (save.Sailing[3][11] - 1))
fixed: min(cache.DNSM.CalcTalentMAP[620], 200 + Sailing("ArtifactBonus", 11, 1))
```

### EquipmentSetRepo: TROLL_SET

The text writes a multiplier (}x), but the set is added to the Grimoire upgrade's percentage before multiplying, so it is worth less once that upgrade is levelled.
Shown: 1.25x. Applied: 1.17x with the Grimoire upgrade at 50 (231.937 to 270.593); 1.25x only while that upgrade is 0.

```
bad:   1 + (Summoning("GrimoireUpgBonus", 17, 0) + GetSetBonus("TROLL_SET", "Bonus", 0, 0)) / 100
fixed: (1 + Summoning("GrimoireUpgBonus", 17, 0) / 100) * (1 + GetSetBonus("TROLL_SET", "Bonus", 0, 0) / 100)
```

### ArmoryUpgradeRepo: Parchment Doubleprint

The chance is added to 1 and floored with no random draw, so the amount stays 1 until the value reaches 1 at level 100.
Shown: 99% chance of double at level 99. Applied: 0% at level 99: floor(1 + 0.99) = 1; at level 100 always double.

```
bad:   floor(1 + RoyalG("ParchmentDouble", 0, 0))
fixed: floor(1 + randomFloat() + RoyalG("ParchmentDouble", 0, 0))
```

### CompanionRepo: reindeer

**What it says.** The Spirit Reindeer gives 2.00x Gold Ball Shop bonuses, and 2.50x once it is upgraded.

**What the code gives.** The game stores one number for each companion owned: 1 for a plain Spirit Reindeer, 1.5 for an upgraded one. The Gold Ball Shop doubles its bonuses only when that number is exactly 1. A plain Reindeer therefore gives its 2.00x, and an upgraded one fails the test and gives nothing: 1.00x, so upgrading it loses the bonus. The shop screen makes the same test, so it shows the lower figure too. Read in the code, not tried in the game.

```
bad:   if Companions(27 = Spirit Reindeer) == 1:
           cache.DNSM.ArcadBonDNz = 2 * cache.DNSM.ArcadBonDNz
fixed: if Companions(27 = Spirit Reindeer) >= 1:
           cache.DNSM.ArcadBonDNz = (1 + Companions(27 = Spirit Reindeer)) * cache.DNSM.ArcadBonDNz
```

### TesseractUpgradeRepo: Gambit Grandmaster

The screen writes a multiplier (1 + value/100), but the upgrade is one of seven bonuses in a single sum, so it is worth less than shown whenever another is above 0.
Shown: 3.00x at level 200. Applied: 2.85x at level 200 with every other term read as 1 (1.08782 to 3.09772), less as the others grow; 3.00x only while they are all 0.

```
bad:   1 + (…6 other terms… + ArcaneType("ArcaneUpgBonus", 47, 0)) / 100
fixed: (1 + (…6 other terms…) / 100) * (1 + ArcaneType("ArcaneUpgBonus", 47, 0) / 100)
```

### AlchemyBubbleRepo: Kazam Cauldron: GIFTS ABOUND

The bubble's value is 40 * level / (level + 60), which passes 35 above level 420, but the roll uses at most 0.35 and the text names no limit.
Shown: 37.7% at level 1000, towards 40%. Applied: 35% from level 420 on.

```
bad:   min(0.35, cache.DNSM.AlchBubbles.Y4 / 100)
fixed: min(0.40, cache.DNSM.AlchBubbles.Y4 / 100)
```

## Missed by the readers, or found by the sweep

### Ender Pearl

Shown 7% at the last tier, applied 6% (`bonus-sweep`).

```
bad:   min(6, round(save.Sailing[3][36]))
fixed: min(7, round(save.Sailing[3][36]))
```

### Arrowhead

Shown 2.50x at the last tier, applied 1.75x with no captain's bonus.

```
bad:   (1 + (CaptBonusCalc(4, …) + Sailing("ArtifactBonus", 9, 1)) / 200)
fixed: (1 + CaptBonusCalc(4, …) / 200) * (1 + Sailing("ArtifactBonus", 9, 1) / 100)
```

### Bonus 68

The Marble and Rubber Ducky bars get nothing.

```
bad:   if t == 0 then (1 + Holes2("Fountain_BonTOT", 0, 9) / 100) * (1 + ArcadeBonus(68) / 100) else 1
fixed: (if t == 0 then 1 + Holes2("Fountain_BonTOT", 0, 9) / 100 else 1) * (1 + ArcadeBonus(68) / 100)
```

### Sailing EXP (from W31)

No Sailing EXP multiplier has any effect.

```
bad:   giveEXP(13, … * min(1, Sailing("SailingExpMulti", 0, 0)))
fixed: giveEXP(13, … * max(1, Sailing("SailingExpMulti", 0, 0)))
```

## The pilot's findings

Quoted from the pilot's evidence; the differences are in `text-against-code-pilot.md`.

### Spelunking elixir 1

Reads elixir 3's amount.

```
bad:   Spelunk("ElixirEffectQTY", 2, 0) / 100
fixed: Spelunk("ElixirEffectQTY", 0, 0) / 100
```

### Overstim Meter

The upgrade's level multiplies the whole bonus again.

```
bad:   (1 + Spelunk("ShopUpgBonus", 6, 0) * Spelunk("OverstimBonus", 0, 0) / 100)
fixed: (1 + min(1, Spelunk("ShopUpgBonus", 6, 0)) * Spelunk("OverstimBonus", 0, 0) / 100)
```

### Grey Hardhat

The part under one drop is rounded away, never rolled.

```
bad:   round(2 + (Thingies("LegendPTS_bonus", 2, 0) + Spelunk("ShopUpgBonus", 48, 0)) / 100)
fixed: floor(randomFloat() + 2 + (Thingies("LegendPTS_bonus", 2, 0) + Spelunk("ShopUpgBonus", 48, 0)) / 100)
```

### Depthing the POW

2x at no Depth, and half the step.

```
bad:   SpelunkyUpgTOT[2] *= (2 + depths / 100)
fixed: SpelunkyUpgTOT[2] *= (1 + 2 * depths / 100)
```

### Research square 31

Each failed roll adds the square's level, not 1.

```
bad:   min(save.OptionsListAccount[514] * ResearchStuff("Grid_Bonus", 31, 1), ResearchStuff("Grid_Bonus", 31, 2))
fixed: min(save.OptionsListAccount[514], ResearchStuff("Grid_Bonus", 31, 2))
```

### Research square 171

Three upgrades get nothing.

```
bad:   if i == 0 or t == 1 and i == 5 then floor(MarketInfo[…][7]) else floor(ResearchStuff("Grid_Bonus", 171, 0) + MarketInfo[…][7])
fixed: floor(ResearchStuff("Grid_Bonus", 171, 0) + MarketInfo[…][7])
```

### Spelunking chapter 3, bonus 0

A percentage added to a flat sum.

```
bad:   (Spelunk("ShopUpgBonus", 5, 0) + Spelunk("ChapterBonus", 3, 0) + getbonus2(1, 236, -1))
fixed: (Spelunk("ShopUpgBonus", 5, 0) + getbonus2(1, 236, -1)) * (1 + Spelunk("ChapterBonus", 3, 0) / 100)
```

### Dancing Coral 5

A percentage added to a flat sum.

```
bad:   (…4 other terms… + Thingies("DancingCoralBonus", 5, 0)) * (…)
fixed: (…4 other terms…) * (1 + Thingies("DancingCoralBonus", 5, 0) / 100) * (…)
```

### Spelunking elixir 5

Divides by 1.2 where the text takes 20%.

```
bad:   5 / pow(1 + Spelunk("ElixirEffectQTY", 4, 0) / 100, descents - 1)
fixed: 5 * pow(1 - Spelunk("ElixirEffectQTY", 4, 0) / 100, descents - 1)
```

### Research square 48

Speeds the cycle up by {%, which cuts its time by less.

```
bad:   time / (1 + v / 100)
fixed: time * (1 - v / 100)
```

### Research squares 130, 131, 132, 152, 169

A multiplier added to a sum.

```
bad:   (1 + (…other terms… + ResearchStuff("Grid_Bonus", 152, 0)) / 100)
fixed: (1 + (…other terms…) / 100) * (1 + ResearchStuff("Grid_Bonus", 152, 0) / 100)
```

### Cell Metabolism

Pays every 100 levels; the screen counts every 10.

```
bad:   JellyOperation("UpgradeQTY", 32, 0) * floor(JellyOperation("CellLV_tot", 0, 0) / 100) / 100
fixed: JellyOperation("UpgradeQTY", 32, 0) * floor(JellyOperation("CellLV_tot", 0, 0) / 10) / 100
```

## Cost of the full run

4,220 readings can be judged. A reader costs about 64,000 tokens to start and 2,250 a reading, the reviewer about 4,000 a claim past the
same start. At 70 readings a file: 60 readers, about 13 million tokens; the reviewer 2 to 5 million more, at 5 to 13% claims.

The readers find caps, tiers, summed multipliers and unsaid effects; the checks find groups, scaled values and unread rows. The page
lists a group's members since this test, which left two readings unsure without them.
