# SushiStuff

1.25 → 1.26. *1 changed.*

### `CurrencyMulti`

- **Added** OreMunch("UpgBonus", 3, 2), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 3, 2) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + ArcadeBonus(67 = }x Sushi Bucks) / 100)
    * (1 + 100 * Summoning(&quot;EventShopOwned&quot;, 45, 0) / 100)
    * SushiStuff(&quot;ComboMulti&quot;, 0, 0)
    * pow(1.1, SushiStuff(&quot;UniqueSushi&quot;, 0, 0))
    * (1 + min(1, save.BundlesReceived.bon_v))
    * (
        1
        + (
            SushiStuff(&quot;UpgradeQTY&quot;, 30, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 31, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 32, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 33, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 34, 0)
            + 100 * GamingStatType(&quot;SuperBitType&quot;, 67, 0)
        ) / 100
    )
    * (1 + SushiStuff(&quot;KnowledgeBonusTOT&quot;, 0, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 3, 2) / 100)</b>
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 2, 0) / 100)
    * (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 189, 0) / 100)
    * (1 + SushiStuff(&quot;UpgradeQTY&quot;, 40, 0) / 100)
    * max(1, min(1.25, 1 + Minehead(&quot;BonusQTY&quot;, 11, 0) / 100))
    * (
        1
        + (
            SushiStuff(&quot;UpgradeQTY&quot;, 41, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 43, 0)
        ) / 100
    )
    * (1 + SushiStuff(&quot;OvertunedMulti&quot;, 0, 0) / 100)
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 14, 0) / 100)
    * (1 + 100 * save.Sailing[3][39] / 100)
</pre>

</details>
