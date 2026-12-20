# OreMunch

1.26 → 1.27. *2 changed.*

### `EXP_perHR`

- **Added** ResearchStuff("Grid_Bonus", 210, 0), as a percentage bonus
  <br>`* (1 + ResearchStuff("Grid_Bonus", 210, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + Companions(179 = Ore Muncher) / 100)
    * (1 + ArcadeBonus(76 = }x Ore Muncher EXP) / 100)
    <b>* (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 210, 0) / 100)</b>
    * (
        1
        + (
            OreMunch(&quot;UpgBonus&quot;, 0, 1)
            + OreMunch(&quot;UpgBonus&quot;, 2, 1)
            + OreMunch(&quot;UpgBonus&quot;, 4, 1)
            + OreMunch(&quot;UpgBonus&quot;, 6, 1)
        ) / 100
    )
</pre>

</details>

### `TotalCostRedux`

- **Added** Summoning("EventShopOwned", 70, 0), as a reduction, 2 per unit
  <br>`* (1 / (1 + 2 * Summoning("EventShopOwned", 70, 0)))`

<details><summary>the whole rule</summary>

<pre>
return max(
    0.001, 1
    / (
        1
        + save.Research[19][round(2 * t)]
        * OreMunch(&quot;CostReduxPerRank&quot;, t, 0) / 100
    )
    * (1 / (1 + OreMunch(&quot;UpgBonus&quot;, 3, 1) / 100))
    * (1 / (1 + OreMunch(&quot;UpgBonus&quot;, 5, 1) / 100))
    <b>* (1 / (1 + 2 * Summoning(&quot;EventShopOwned&quot;, 70, 0)))</b>
)
</pre>

</details>
