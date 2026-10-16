# SushiStuff

1.22 → 1.23. *2 changed.*

### `CurrencyMulti`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return (1 + ArcadeBonus(67 = <i>}x</i> Sushi Bucks) / 100)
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

### `UpgradeQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>if round(t) in save.Spelunk[52] then 2</b>
    <b>*</b> CustomLists.SushiUPG[floor(t)][3]
    * save.Sushi[2][floor(t)]
    <b>else CustomLists.SushiUPG[floor(t)][3]</b>
    <b>* save.Sushi[2][floor(t)]</b>
</pre>

</details>
