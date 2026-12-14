# Minehead

1.25 → 1.26. *1 changed.*

### `CurrencyGain`

- **Added** OreMunch("UpgBonus", 2, 4), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 2, 4) / 100)`

<details><summary>the whole rule</summary>

<pre>
return ResearchStuff(&quot;Grid_Bonus&quot;, 129, 0)
    * (1 + 100 * Summoning(&quot;EventShopOwned&quot;, 44, 0) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 148, 0) / 100)
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 3, 0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 12, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 2, 4) / 100)</b>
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
            + Thingies(&quot;DancingCoralBonus&quot;, 5, 0)
        ) / 100
    )
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 1, 0) / 100)
    * (1 + ArcadeBonus(62 = }x Minehead Currency) / 100)
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 13, 0) / 100)
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 40, 0) / 100)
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
