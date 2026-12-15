# Sailing

1.25 → 1.26. *1 changed.*

### `BoatArtiMulti`

- **Added** OreMunch("UpgBonus", 0, 2), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 0, 2) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 44 unchanged lines
    * max(1, Companions(56 = Magni Pufferfin) / 5)
    * (1 + Holes(&quot;MonumentROGbonuses&quot;, 1, 2) / 100)
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 45, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 0, 2) / 100)</b>
    * (1 + GamingStatType(&quot;PaletteBonus&quot;, 5, 0) / 100)
    * max(
        1,
… 4 unchanged lines
</pre>

</details>
