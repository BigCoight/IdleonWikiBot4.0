# JellyOperation

1.25 → 1.26. *1 changed.*

### `CurrencyMulti`

- **Added** OreMunch("UpgBonus", 4, 3), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 4, 3) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        JellyOperation(&quot;UpgradeQTY&quot;, 23, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 24, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 25, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 33, 0) * JellyOperation(&quot;CellLV_tot&quot;, 0, 0) + 11
    ) / 100
)
    * (1 + ArcadeBonus(72 = }x Jelly Bloodcells) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 187, 0) / 100)
    * (1 + JellyOperation(&quot;FeverBonus&quot;, 2, 0) / 100)
    * (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 4, 3) / 100)</b>
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 24, 0) / 100)
    * JellyOperation(&quot;DPSmulti&quot;, 23, 0)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 26, 0) / 100)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 27, 0) / 100)
    * (1 + Summoning(&quot;EventShopOwned&quot;, 56, 0))
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 15, 0) / 100)
</pre>

</details>
