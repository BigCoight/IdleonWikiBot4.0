# Dreamstuff

1.25 → 1.26. *1 changed.*

### `BarFillRate`

- **Added** OreMunch("UpgBonus", 0, 3), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 0, 3) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 10 unchanged lines
    * (1 + ArcaneType(&quot;ArcaneUpgBonus&quot;, 37, 0) / 100)
    * (1 + RoyalG(&quot;ArmoryUpgBonus&quot;, 76, 0) / 100)
    * (1 + 3 * Dreamstuff(&quot;CloudBonus&quot;, 45) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 0, 3) / 100)</b>
    * (1 + 5 * Dreamstuff(&quot;CloudBonus&quot;, 49) / 100)
    * (1 + 6 * Dreamstuff(&quot;CloudBonus&quot;, 52) / 100)
    * (1 + 7 * Dreamstuff(&quot;CloudBonus&quot;, 59) / 100)
… 31 unchanged lines
</pre>

</details>
