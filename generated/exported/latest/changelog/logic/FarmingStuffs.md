# FarmingStuffs

1.21 → 1.22. *2 changed.*

### `ExoticPurchasesAllowed`

- **Added** JellyOperation("RoG_BonusQTY", 34, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 34, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    4
    + Minehead(&quot;BonusQTY&quot;, 8, 0)
    + 8 * Summoning(&quot;EventShopOwned&quot;, 43, 0)
    + SushiStuff(&quot;RoG_BonusQTY&quot;, 33, 0)
    + 3 * Dreamstuff(&quot;CloudBonus&quot;, 66)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 34, 0)</b>
)
</pre>

</details>

### `StickerOddsMulti`

- **Added** Companions 109 (Gelatinous Cuboid), as a multiplier
  <br>`* (1 + Companions(109 = Gelatinous Cuboid))`

<details><summary>the whole rule</summary>

<pre>
return max(
    1,
    pow(2, min(12, save.OptionsListAccount[607])) + 1500
    * max(0, save.OptionsListAccount[607] - 11)
)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 67, 2) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 88, 0) / 100)
    * (1 + FarmingStuffs(&quot;StickerBonus&quot;, 5, 0) / 100)
    * (1 + ArcadeBonus(64 = +{% Megacrop Chance) / 100)
    * (
        1 + 0.02
        * GamingStatType(&quot;SuperBitType&quot;, 55, 0)
        * max(0, save.Lv0[16] - 300)
    )
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 55, 0) / 100)
    <b>* (1 + Companions(109 = Gelatinous Cuboid))</b>
</pre>

</details>
