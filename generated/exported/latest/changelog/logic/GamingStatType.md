# GamingStatType

1.26 → 1.27. *1 changed.*

### `RatCurrencyGain`

- **Removed** GamingStatType("PaletteBonus", 34, 0) and ResearchStuff("Grid_Bonus", 108, 0), as a percentage bonus
  <br>`* (1 + (GamingStatType("PaletteBonus", 34, 0) + ResearchStuff("Grid_Bonus", 108, 0)) / 100)`
- **Added** GamingStatType("PaletteBonus", 36, 0) and ResearchStuff("Grid_Bonus", 108, 0), as a percentage bonus
  <br>`* (1 + (GamingStatType("PaletteBonus", 36, 0) + ResearchStuff("Grid_Bonus", 108, 0)) / 100)`

<details><summary>the whole rule</summary>

<pre>
return if ResearchStuff(&quot;KingRatUnlocked&quot;, 0, 0) == 0 then 0
    else (1 + 0.5 * GamingStatType(&quot;SuperBitType&quot;, 50, 0))
    * (
        1
        + (
            GamingStatType(&quot;PaletteBonus&quot;, <i>36</i>, 0)
            + ResearchStuff(&quot;Grid_Bonus&quot;, 108, 0)
        ) / 100
    )
    * (1 + len(save.Research[11]) / 100)
    * (1 + GamingStatType(&quot;RatShopBonuses&quot;, 0, 0) / 100)
</pre>

</details>
