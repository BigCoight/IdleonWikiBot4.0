# Dreamstuff

1.22 → 1.23. *1 changed.*

### `BarFillRate`

- **Added** Thingies("LegendPTS_bonus", 35, 0), as a percentage bonus
  <br>`* (1 + Thingies("LegendPTS_bonus", 35, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 5 unchanged lines
    * (1 + Companions(15 = Leek Spirit))
    * (1 + Holes(&quot;CosmoBonusQTY&quot;, 2, 5) / 100)
    * (1 + 0.5 * Summoning(&quot;EventShopOwned&quot;, 3, 0))
    <b>* (1 + Thingies(&quot;LegendPTS_bonus&quot;, 35, 0) / 100)</b>
    * (1 + save.OptionsListAccount[320] / 10)
    * (1 + ArcaneType(&quot;ArcaneUpgBonus&quot;, 37, 0) / 100)
    * (1 + RoyalG(&quot;ArmoryUpgBonus&quot;, 76, 0) / 100)
… 35 unchanged lines
</pre>

</details>
