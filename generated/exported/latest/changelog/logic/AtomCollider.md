# AtomCollider

1.22 → 1.23. *3 changed.*

### `AtomCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AtomCostDN</i> = 1
    / (
        1
        + (
            GamingStatType(&quot;PaletteBonus&quot;, 35, 0)
            + StampBonus(&quot;AtomCost&quot;)
            + AtomCollider(&quot;AtomBonuses&quot;, 9, 0)
            + (
                10 * GamingStatType(&quot;SuperBitType&quot;, 21, 0)
                + Summoning(&quot;GrimoireUpgBonus&quot;, 51, 0)
                + Windwalker(&quot;CompassBonus&quot;, 50, 0)
            )
            + cache.DNSM.AlchBubbles.Y5
            + save.TowerInfo[8] / 10
            + 7 * save.Tasks[2][4][6]
            + Bubbastuff(&quot;BubbaRoG_Bonuses&quot;, 7, 0)
        ) / 100
    )
    * (
        CustomLists.AtomInfo[floor(t)][3]
        + CustomLists.AtomInfo[floor(t)][1]
        * save.Atoms[floor(t)]
    )
    * pow(
        CustomLists.AtomInfo[floor(t)][2],
        save.Atoms[floor(t)]
    )
<i>return</i> if cache.DNSM.AtomCostDN &lt; 1000000
    then floor(cache.DNSM.AtomCostDN)
    else cache.DNSM.AtomCostDN
<s>)</s>
</pre>

</details>

### `AtomMaxLv`

- **Added** MenagerieStuff("BoostQTY", 17, 0), additive
  <br>`+ MenagerieStuff("BoostQTY", 17, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    20
    + 10 * GamingStatType(&quot;SuperBitType&quot;, 23, 0)
    + Windwalker(&quot;CompassBonus&quot;, 53, 0)
    + 20 * Summoning(&quot;EventShopOwned&quot;, 28, 0)
    <b>+ MenagerieStuff(&quot;BoostQTY&quot;, 17, 0)</b>
)
</pre>

</details>

### `AtomsAvailableAtAll`

- **Added** MenagerieStuff("UnlockOwned", 16, 0), additive, capped at 1
  <br>`+ min(1, MenagerieStuff("UnlockOwned", 16, 0))`

<details><summary>the whole rule</summary>

<pre>
return round(
    11
    + min(1, Windwalker(&quot;CompassBonus&quot;, 47, 0))
    + min(1, Windwalker(&quot;CompassBonus&quot;, 58, 0))
    + min(1, JellyOperation(&quot;RoG_BonusQTY&quot;, 17, 0))
    + min(1, Minehead(&quot;BonusQTY&quot;, 7, 0))
    + min(1, SushiStuff(&quot;RoG_BonusQTY&quot;, 22, 0))
    <b>+ min(1, MenagerieStuff(&quot;UnlockOwned&quot;, 16, 0))</b>
)
</pre>

</details>
