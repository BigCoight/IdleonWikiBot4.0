# Summoning2

1.21 → 1.22. *3 changed.*

### `MeritocBonuszMulti`

- **Added** JellyOperation("RoG_BonusQTY", 33, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 33, 0)`

<details><summary>the whole rule</summary>

<pre>
return if save.KillsLeft2Advance[250][0] &lt;= 0
    then (1 + Companions(161 = Poppy) / 100)
    * (
        min(1, max(0.25, 0.25 + Summoning2(&quot;MeritocCanVote&quot;, 0, 0)))
        + (
            5 * Thingies(&quot;ClamWorkBonus&quot;, 3, 0)
            + Companions(39 = Pufferblob)
            + Thingies(&quot;LegendPTS_bonus&quot;, 24, 0)
            + ArcadeBonus(59 = +{% Meritocracy Bonus)
            + 20 * Summoning(&quot;EventShopOwned&quot;, 23, 0)
            + SushiStuff(&quot;RoG_BonusQTY&quot;, 51, 0)
            <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 33, 0)</b>
        ) / 100
    ) else 0
</pre>

</details>

### `PtsLeftCook_P`

- **Added** JellyOperation("RoG_BonusQTY", 13, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 13, 0)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.CookMastDN = 0
for index in range(len(save.CookMaster[2])):
    cache.DNSM.CookMastDN = round(
        cache.DNSM.CookMastDN
        + save.CookMaster[2][index]
    )
return max(
    0,
    round(
        save.CookMaster[1][0]
        + (
            1
            + 5 * Summoning(&quot;EventShopOwned&quot;, 54, 0)
            + 5 * Companions(87 = Rift Spooker)
            <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 13, 0)</b>
        )
        - cache.DNSM.CookMastDN
    )
)
</pre>

</details>

### `PtsLeftCook_Y`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.CookMastDN = 0
for index in range(len(save.CookMaster[0])):
    cache.DNSM.CookMastDN = round(
        cache.DNSM.CookMastDN
        + save.CookMaster[0][index]
    )
return max(
    0,
    round(
        save.CookMaster[1][0]
        + (
            1
            + 5 * Summoning(&quot;EventShopOwned&quot;, 54, 0)
            + 5 * Companions(87 = Rift Spooker)
            <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 5, 0)</b>
        )
        + ResearchStuff(
            &quot;Grid_Bonus&quot;, 190, 1
        ) - cache.DNSM.CookMastDN
    )
)
</pre>

</details>
