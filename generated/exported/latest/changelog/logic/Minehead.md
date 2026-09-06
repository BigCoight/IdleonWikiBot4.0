# Minehead

1.20d → 1.21. *1 changed.*

### `CurrencyGain`

- **Added** save.Tasks[2][6][4], as a percentage bonus
  <br>`* (1 + 10 * save.Tasks[2][6][4] / 100)`

<details><summary>the whole rule</summary>

<pre>
return ResearchStuff(&quot;Grid_Bonus&quot;, 129, 0)
    * (1 + 100 * Summoning(&quot;EventShopOwned&quot;, 44, 0) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 148, 0) / 100)
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 3, 0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 12, 0) / 100)
    <b>* (1 + 10 * save.Tasks[2][6][4] / 100)</b>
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
