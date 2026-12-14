# GamingStatType

1.25 → 1.26. *1 changed.*

### `SproutValueNonPlantMulti`

- **Added** OreMunch("UpgBonus", 0, 4), as a percentage bonus
  <br>`* (1 + OreMunch("UpgBonus", 0, 4) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 7 unchanged lines
    * (1 + Holes(&quot;MonumentROGbonuses&quot;, 0, 4) / 100)
    * (1 + 15 * RiftStuff(&quot;RiftSkillBonus,14&quot;, 1) / 100)
    * (1 + GamingStatType(&quot;MSA_Bonus&quot;, 3, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 0, 4) / 100)</b>
    * max(1, GamingStatType(&quot;SnailStuff&quot;, 2, 0))
    * (1 + 20 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b2&quot;) / 100)
    * max(1, GamingStatType(&quot;AcornShopBonus&quot;, 0, 0))
… 40 unchanged lines
</pre>

</details>
