# Minehead

1.22 → 1.23. *4 changed.*

### `BaseDMG`

- **Added** Thingies("LegendPTS_bonus", 40, 0), as a percentage bonus
  <br>`* (1 + Thingies("LegendPTS_bonus", 40, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + Minehead(&quot;UpgradeQTY&quot;, 0, 0)
    + Minehead(&quot;UpgradeQTY&quot;, 7, 0)
    + Minehead(&quot;UpgradeQTY&quot;, 25, 0)
    + Thingies(&quot;DancingCoralBonus&quot;, 5, 0)
)
    * (
        1
        + (
            Minehead(&quot;UpgradeQTY&quot;, 4, 0)
            + Minehead(&quot;UpgradeQTY&quot;, 21, 0)
            + Minehead(&quot;UpgradeQTY&quot;, 27, 0)
        ) / 100
    )
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 167, 0) / 100)
    * (1 + 50 * save.Sailing[3][38] / 100)
    <b>* (1 + Thingies(&quot;LegendPTS_bonus&quot;, 40, 0) / 100)</b>
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 9, 0) / 100)
</pre>

</details>

### `CurrencyGain`

- **Removed** ArcadeBonus 62 (+{% Minehead Currency), additive
  <br>`+ ArcadeBonus(62 = +{% Minehead Currency)`
- **Added** ArcadeBonus 62 (}x Minehead Currency), as a percentage bonus
  <br>`* (1 + ArcadeBonus(62 =}x Minehead Currency) / 100)`
- **Added** Thingies("LegendPTS_bonus", 40, 0), as a percentage bonus
  <br>`* (1 + Thingies("LegendPTS_bonus", 40, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return ResearchStuff(&quot;Grid_Bonus&quot;, 129, 0)
    * (1 + 100 * Summoning(&quot;EventShopOwned&quot;, 44, 0) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 148, 0) / 100)
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 3, 0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 12, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 8, 0) / 100)
    * (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))
    * (1 + 10 * save.Tasks[2][6][4] / 100)
    * max(
        1,
        min(2, Companions(143 = Boomy Mine))
        + CompLV2(143)
    )
    * min(3, 1 + Minehead(&quot;BonusQTY&quot;, 6, 0) / 100)
    * (
        1
        + (
            Minehead(&quot;UpgradeQTY&quot;, 5, 0)
            + Minehead(&quot;UpgradeQTY&quot;, 22, 0)
            + Minehead(&quot;UpgradeQTY&quot;, 28, 0) * getLOG(save.Research[7][6])
            <s>+ ArcadeBonus(62 = +{% Minehead Currency)</s>
            + Thingies(&quot;DancingCoralBonus&quot;, 5, 0)
        ) / 100
    )
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 1, 0) / 100)
    <b>* (1 + ArcadeBonus(62 = }x Minehead Currency) / 100)</b>
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 13, 0) / 100)
    <b>* (1 + Thingies(&quot;LegendPTS_bonus&quot;, 40, 0) / 100)</b>
    * (
        1
        + (
            ResearchStuff(&quot;Grid_Bonus&quot;, 147, 0)
            + ResearchStuff(&quot;Grid_Bonus&quot;, 166, 0)
            + cache.DNSM.MealBonusesS.MineCurr
        ) / 100
    )
</pre>

</details>

### `Mines_Opp`

- **Added** `+ min(3, ceil(save.Spelunk[18][40] / 2))`

<details><summary>the whole rule</summary>

<pre>
return round(min(40, max(1, 1 - (min(1, GamingStatType(&quot;SuperBitType&quot;, 66, 0)) + (min(1, Dreamstuff(&quot;CloudBonus&quot;, 41)) + <b>(</b>Ninja(&quot;EmporiumBonus&quot;, 45, 0<b>) + min(3, ceil(save.Spelunk[18][40] / 2))</b>))) + (floor(t / 3) + (floor(t / 7) + (floor(t / 13) + min(1, floor(t / 15)) + floor(t / 17)))))))
</pre>

</details>

### `UpgradeQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>if round(t) in save.Spelunk[51] then 2</b>
    <b>*</b> CustomLists.MineheadUPG[floor(t)][3]
    * save.Research[8][floor(t)]
    <b>else CustomLists.MineheadUPG[floor(t)][3]</b>
    <b>* save.Research[8][floor(t)]</b>
</pre>

</details>
