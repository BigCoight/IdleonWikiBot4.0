# Spelunk

1.25 → 1.26. *1 changed.*

### `POW_multi`

- **Added** OreMunch("UpgBonus", 1, 2), as a percentage bonus
  <br>`* (1 + OreMunch("UpgBonus", 1, 2) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 5 unchanged lines
        + 50 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 8 = 1.50X TOTAL SPELUNKING POW, 0) + 1
    )
    * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 22, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 1, 2) / 100)</b>
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 38, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 21, 0) / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 6, 0) / 100)
… 45 unchanged lines
</pre>

</details>
