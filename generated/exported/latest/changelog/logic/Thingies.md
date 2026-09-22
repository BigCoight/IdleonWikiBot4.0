# Thingies

1.21 → 1.22. *1 added, 2 changed.*

**New rules (1):** `Have_ban_j`

### `EmperorBon`

- **Added** JellyOperation("RoG_BonusQTY", 28, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 28, 0)`

<details><summary>the whole rule</summary>

<pre>
if cache.DNSM.EmperorBon is not set
    or t == -1:
    r = []
    cache.DNSM.EmperorBon = r
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    cache.DNSM.EmperorBon.push(0)
    for r in range(floor(save.OptionsListAccount[369 = Emperor kills])):
        cache.DNSM.Stuff6q = r - 48 * floor(r / 48)
        cache.DNSM.EmperorBon[floor(CustomLists.EmperorBon[2][floor(cache.DNSM.Stuff6q)])] += CustomLists.EmperorBon[1][floor(CustomLists.EmperorBon[2][floor(cache.DNSM.Stuff6q)])]
return floor(
    cache.DNSM.EmperorBon[floor(t)]
    * (
        1
        + (
            ArcaneType(&quot;ArcaneUpgBonus&quot;, 48, 0)
            + ArcadeBonus(51 = +{% Emperor Bonuses)
            <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 28, 0)</b>
        ) / 100
    )
)
</pre>

</details>

### `SneakSymbolChanceBase`

- **Added** JellyOperation("RoG_BonusQTY", 53, 0), as a percentage bonus, in 2 places
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 53, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return if t &lt; 24 then 0.03 * max(1, 2 - t % 2)
    * pow(0.15, save.Spelunk[14][floor(t)])
    * (1 + Ninja(&quot;NLbonuses&quot;, 17, 0) / 100)
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 34, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 7, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 53, 0) / 100)</b> else 0.25
    * pow(0.3, save.Spelunk[14][floor(t)]) * pow(0.93, max(0, t - 24))
    * (1 + Ninja(&quot;NLbonuses&quot;, 17, 0) / 100)
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 34, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 7, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 53, 0) / 100)</b>
</pre>

</details>
