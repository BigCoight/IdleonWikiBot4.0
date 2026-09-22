# SushiStuff

1.21 → 1.22. *3 changed.*

### `CurrencyMulti`

- **Added** Thingies("Have_ban_j", 0, 0), as a multiplier
  <br>`* (1 + Thingies("Have_ban_j", 0, 0))`

<details><summary>the whole rule</summary>

<pre>
return (1 + ArcadeBonus(67 = +{% Sushi Bucks) / 100)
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
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 2, 0) / 100)
    <b>* (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))</b>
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

### `MaxTier`

- **Retuned** a constant, 62 becomes 63
  <br>`62  ->  63`

<details><summary>the whole rule</summary>

<pre>
return <i>63</i>
</pre>

</details>

### `UpgCost`

- **Added** JellyOperation("RoG_BonusQTY", 18, 0), as a percentage reduction
  <br>`* 1 / (1 + JellyOperation("RoG_BonusQTY", 18, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
SushiUpgradeOrder_entry = floor(CustomLists.Research[32 = SushiUpgradeOrder][floor(t)])
cache.DNSM.Sushi7zUpgCostDN = 1
if CustomLists.SushiUPG[SushiUpgradeOrder_entry][4] != 0:
    cache.DNSM.Sushi7zUpgCostDN = CustomLists.SushiUPG[SushiUpgradeOrder_entry][4]
return max(0.1, cache.DNSM.Sushi7zUpgCostDN) * (5 + t + pow(max(0, t - 1), 2)) * pow(1.5 + max(0, t - 3) / 16, max(0, t - 4)) * pow(1.3, max(0, t - 20))
    * (1 / (1 + SushiStuff(&quot;UpgradeQTY&quot;, 36, 0) / 100))
    * max(
        0.1, 1
        - max(
            SushiStuff(&quot;RoG_BonusQTY&quot;, 26, 0),
            SushiStuff(&quot;RoG_BonusQTY&quot;, 44, 0)
        ) / 100
    )
    * (1 / (1 + SushiStuff(&quot;KnowledgeBonusTOT&quot;, 6, 0) / 100))
    <b>* (1 / (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 18, 0) / 100))</b>
    * pow(
        CustomLists.SushiUPG[SushiUpgradeOrder_entry][2],
        save.Sushi[2][SushiUpgradeOrder_entry]
    )
</pre>

</details>
