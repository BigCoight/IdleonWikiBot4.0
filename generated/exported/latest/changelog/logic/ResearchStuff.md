# ResearchStuff

1.22 → 1.23. *3 changed.*

### `Grid_PTSearned`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return floor(
    save.Lv0[20]
    + 10 * Companions(153 = Rift Stalker)
    + 5 * CompLV2(153)
    + (
        SushiStuff(&quot;RoG_BonusQTY&quot;, 3, 0)
        + SushiStuff(&quot;RoG_BonusQTY&quot;, 13, 0)
        + min(10, round(save.Sailing[3][37]))
        + save.Tasks[2][6][3]
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 4, 0)
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 57, 0)
        <b>+ 5 * Thingies(&quot;Have_ban_k&quot;, 0, 0)</b>
    )
    + floor(save.Lv0[20] / 10) * round(1 + (min(1, floor(save.Lv0[20] / 60)) + ResearchStuff(&quot;Grid_Bonus&quot;, 50, 1)))
)
</pre>

</details>

### `ResearchEXPmulti`

- **Retuned** a constant, 0 becomes 99
  <br>`0  ->  99`
- **Removed** ArcadeBonus 63 (+{% Research XP), additive
  <br>`+ ArcadeBonus(63 = +{% Research XP)`
- **Added** Breeding("PetArenaCrucBonus", "0", 2, 0), additive, 25 per unit
  <br>`+ 25 * Breeding("PetArenaCrucBonus", "0", 2, 0)`
- **Added** Breeding("PetArenaCrucBonus", "0", 8, 0), additive, 35 per unit
  <br>`+ 35 * Breeding("PetArenaCrucBonus", "0", 8, 0)`
- **Added** FarmingStuffs("StickerBonus", 1, 100), as a percentage bonus
  <br>`* (1 + FarmingStuffs("StickerBonus", 1, 100) / 100)`
- **Added** Thingies("ClamWorkBonus", 9, 0), as a multiplier, 0.25 per unit
  <br>`* (1 + 0.25 * Thingies("ClamWorkBonus", 9, 0))`
- **Added** ArcadeBonus 63 (}x Research XP), as a percentage bonus
  <br>`* (1 + ArcadeBonus(63 =}x Research XP) / 100)`
- **Added** MenagerieStuff("BoostQTY", 3, 0), as a percentage bonus
  <br>`* (1 + MenagerieStuff("BoostQTY", 3, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        FarmingStuffs(&quot;StickerBonus&quot;, 1, <i>99</i>)
        + cache.DNSM.MealBonusesS.ResearchXP
        + Thingies(&quot;DancingCoralBonus&quot;, 4, 0)
        + FarmingStuffs(&quot;CropSCbonus&quot;, 9, 0)
… 7 unchanged lines
        + Thingies(&quot;LoreEpiBon&quot;, 7, 0)
        + min(RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b1&quot;), 10)
        + min(2 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b4&quot;), 15)
        <s>+ ArcadeBonus(63 = +{% Research XP)</s>
        + min(50, GetSetBonus(&quot;PREHISTORIC_SET&quot;, &quot;Bonus&quot;, 0, 0))
        + ResearchStuff(&quot;Grid_Bonus&quot;, 94, 2)
        + ResearchStuff(&quot;Grid_Bonus&quot;, 31, 0)
        + ResearchStuff(&quot;Grid_Bonus&quot;, 51, 0)
        + min(RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7a11&quot;), 10)
        + min(3 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b8&quot;), 20)
        + Spelunk(&quot;ShopUpgBonus&quot;, 63, 0)
        <b>+ 25 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 2, 0)</b>
        <b>+ 35 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 8, 0)</b>
    ) / 100
)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 70, 0) / 100)
    <b>* (1 + FarmingStuffs(&quot;StickerBonus&quot;, 1, 100) / 100)</b>
    <b>* (1 + 0.25 * Thingies(&quot;ClamWorkBonus&quot;, 9, 0))</b>
    * (1 + 3 * save.Dream[14] / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 0, 0) / 100)
    <b>* (1 + ArcadeBonus(63 = }x Research XP) / 100)</b>
    * (1 + RandomEvent(&quot;KillroyBonuses&quot;, 5, 0) / 100)
    * max(
        1,
… 12 unchanged lines
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 23, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 46, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 54, 0) / 100)
    <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 3, 0) / 100)</b>
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 1, 0))
</pre>

</details>

### `ShapesOwned`

- **Added** Thingies("Have_ban_m", 0, 0), additive
  <br>`+ Thingies("Have_ban_m", 0, 0)`

<details><summary>the whole rule</summary>

<pre>
return min(
    10,
    round(
        <b>Thingies(&quot;Have_ban_m&quot;, 0, 0)</b>
        <b>+</b> Summoning(&quot;EventShopOwned&quot;, 36, 0)
        + min(
            1,
            max(
                0,
                floor(save.Lv0[20] / 20)
                * Companions(54 = Neonscale)
            )
        )
        + min(
            1,
            floor(save.Lv0[20] / 20)
            * Spelunk(&quot;DoWeHaveLoreN1&quot;, 7, 0)
        )
        + min(1, floor(save.Lv0[20] / 20))
        + min(1, floor(save.Lv0[20] / 30))
        + min(1, floor(save.Lv0[20] / 50))
        + min(1, floor(save.Lv0[20] / 80))
        + min(1, floor(save.Lv0[20] / 110))
    )
)
</pre>

</details>
