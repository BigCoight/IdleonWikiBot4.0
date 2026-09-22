# Minehead

1.21 → 1.22. *3 changed.*

### `BaseDMG`

- **Added** JellyOperation("RoG_BonusQTY", 9, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 9, 0) / 100)`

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
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 9, 0) / 100)</b>
</pre>

</details>

### `CurrencyGain`

- **Added** JellyOperation("RoG_BonusQTY", 8, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 8, 0) / 100)`
- **Added** Thingies("Have_ban_j", 0, 0), as a multiplier
  <br>`* (1 + Thingies("Have_ban_j", 0, 0))`

<details><summary>the whole rule</summary>

<pre>
return ResearchStuff(&quot;Grid_Bonus&quot;, 129, 0)
    * (1 + 100 * Summoning(&quot;EventShopOwned&quot;, 44, 0) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 148, 0) / 100)
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 3, 0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 12, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 8, 0) / 100)</b>
    <b>* (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))</b>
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
            + ArcadeBonus(62 = +{% Minehead Currency)
            + Thingies(&quot;DancingCoralBonus&quot;, 5, 0)
        ) / 100
    )
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 1, 0) / 100)
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 13, 0) / 100)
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

### `GoldTilesTotal`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>round(</b>
    Minehead(&quot;UpgradeQTY&quot;, 8, 0)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 45, 0)</b>
<b>)</b>
</pre>

</details>
