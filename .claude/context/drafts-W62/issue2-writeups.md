## Clamworks: "+10 LV/day for Kattlekruk bubbles" is never applied (1.23)

**What the game says.** The Clamworks promotion rewards (`Spelunky[30]`) list, as the third, `+10_LV/day_for_Kattlekruk_bubbles`. A reward is on once the promotion count passes its number: `Thingies("ClamWorkBonus", n)` is `OptionsListAccount[464] > n ? 1 : 0`.

**What it does.** Every other reward is read where it applies: `ClamWorkBonus` 0, 1, 3, 4, 5, 6, 7, 8, 9, 10 and 11 each appear in a formula. Reward 2 appears in none. The daily Kattlekruk bubble levels are

```
KrukBubblesDaily = floor(Minehead("BonusQTY", 15)
    + (20 + StampBonusOfTypeX("krukd") + Thingies("LegendPTS_bonus", 5) + Thingies("ZenithMarketBonus", 4))
    * (1 + Summoning2("MeritocBonusz", 3) / 100) * (1 + 0.5 * Summoning("EventShopOwned", 31))
    * (1 + (AlchBubbles.Y12 + ArcadeBonus(61) + Spelunk("ShopUpgBonus", 47)) / 100))
```

with no `ClamWorkBonus(2)` term, so the reward adds nothing.

**The fix.** Add `10 * Thingies("ClamWorkBonus", 2, 0)` inside the flat part of `KrukBubblesDaily`, beside the stamp and Zenith terms.

## Average Mana Potion is in no drop table (1.00 to 1.23)

**What the game holds.** `FoodPotMana2` is defined as a consumable (`addNewConsumable("FoodPotMana2", ...)`) with its pictures, and named in the item order list. No monster drop table and no shared drop table names it in any archived build from 1.00 to 1.23; `FoodPotMana1` and `FoodPotMana3` are in drop tables throughout.

**What changed.** The wiki's drop tables are drawn from the game since the World 7 update; before then they were written by hand and listed the potion. The game did not remove it then: it has dropped from nothing in every build checked.

**The fix**, if the potion is meant to drop: add it to the drop tables it belongs in. Otherwise the wiki is right as it now stands.

## Land rank EXP: most listed bonuses are never applied (1.23)

**What the game says.** The farming screen shows a land rank EXP gain, `FarmingStuffs("PlotRankGain")`:

```
(1 + MenagerieStuff("BoostQTY", 19) / 100) * (1 + getbonus2(1, 206, -1) / 100)
* (1 + (BasketUpgQTY(0, 7) + ExoticBonusQTY(9) + ExoticBonusQTY(10) + ExoticBonusQTY(11)) / 100)
* (1 + ExoticBonusQTY(12) / 100) * (1 + ExoticBonusQTY(13) / 100)
```

**What it does.** That value is only displayed. A harvest adds to a plot's rank EXP

```
FarmRank[1][plot] += (1 + BasketUpgQTY(0, 7) / 100) * (1 + LankRankUpgBonus(2) * FarmRank[0][plot - 1] / 100)
    * (FarmPlot[plot][0] + 1) * OGmulti(plot) * (1 + LandRankUpgBonusTOTAL(2) / 100)
    * FarmingStuffs("LandRankEXPmulti")
```

and `LandRankEXPmulti` returns `1`. So the Exotic Market upgrades 9 to 13, the talent (206) and the Menagerie boost (19) shown in the gain do not reach the EXP a harvest gives; only the basket upgrade is in both.

**The fix.** Have `LandRankEXPmulti` return the `PlotRankGain` terms other than the basket (already applied), or multiply the harvest by `PlotRankGain` and drop its own basket term.

## Tobiko Maki: "{% chance" ribbon tier is a fixed 10%, not its 20% (1.23)

**What the game says.** Sushi 14's unlock bonus (`Research[37][14]`, 20) reads `Whenever_you_get_a_new_ribbon,_theres_a_{%_chance_it's_1_tier_higher`, so the screen shows a 20% chance.

**What it does.** The bonus is read once, in the daily ribbons:

```
SushiStuff("RoG_BonusQTY", 14, 0) >= 1 && 0.1 > random.randomFloat() && (DummyNumber = round(DummyNumber + 1))
```

The amount only gates the roll; the chance is the constant 0.1. Owning the sushi gives a 10% chance whatever the shown value.

**The fix.** Roll against the bonus: `SushiStuff("RoG_BonusQTY", 14, 0) / 100 > random.randomFloat()`, or change the text's value to 10.
