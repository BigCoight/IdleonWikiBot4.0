# Thingies

1.26 → 1.27. *2 changed.*

### `KrukBubblesDaily`

- **Added** `Thingies("ClamWorkBonus", 2, 0)`, adding 10 when on
  <br>`+ 10 * Thingies("ClamWorkBonus", 2, 0)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    Minehead(&quot;BonusQTY&quot;, 15, 0)
    <b>+ 10 * Thingies(&quot;ClamWorkBonus&quot;, 2, 0)</b>
    + (20 + <b>(</b>StampBonus(&quot;krukd&quot;) + <b>(</b>Thingies(&quot;LegendPTS_bonus&quot;, 5, 0) + Thingies(&quot;ZenithMarketBonus&quot;, 4, 0)<b>))) * (1 + Summoning2(&quot;MeritocBonusz&quot;, 3, 0) / 100) * (1 + 0.5 * Summoning(&quot;EventShopOwned&quot;, 31, 0)) * (1 + (cache.DNSM.AlchBubbles.Y12 + (ArcadeBonus(61 = +{% Kruk Bubble LVs) + Spelunk(&quot;ShopUpgBonus&quot;, 47, 0))) / 100)</b>
)
    <s>* (1 + Summoning2(&quot;MeritocBonusz&quot;, 3, 0) / 100)</s>
    <s>* (1 + 0.5 * Summoning(&quot;EventShopOwned&quot;, 31, 0))</s>
    <s>* (</s>
        <s>1</s>
        <s>+ (</s>
            <s>cache.DNSM.AlchBubbles.Y12</s>
            <s>+ ArcadeBonus(61 = +{% Kruk Bubble LVs)</s>
            <s>+ Spelunk(&quot;ShopUpgBonus&quot;, 47, 0)</s>
        <s>) / 100</s>
    <s>)</s>
<s>)</s>
</pre>

</details>

### `LegendPTS_owned`

- **Retuned** a constant, 6 becomes 8
  <br>`6  ->  8`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.StuffingDN = 0
for index in range(len(save.GetPlayersUsernames)):
    if save.GetPlayersUsernames[index] == save.UserInfo[0]:
        cache.DNSM.StuffingDN += max(0, floor((save.Lv0[0] - 400) / 100))
    else:
        cache.DNSM.StuffingDN += max(
            0,
            floor(
                (
                    save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].Lv0[0] - 400
                ) / 100
            )
        )
return round(
    cache.DNSM.StuffingDN
    + Thingies(&quot;ClamWorkBonus&quot;, 1, 0)
    + Thingies(&quot;ClamWorkBonus&quot;, 4, 0)
    + SushiStuff(&quot;RoG_BonusQTY&quot;, 19, 0)
    + 10 * Companions(37 = Whallamus)
    + save.GemItemsPurchased[42]
    + min(<i>8</i>, round(save.Sailing[3][34]))
    + 2 * Summoning(&quot;EventShopOwned&quot;, 32, 0)
)
</pre>

</details>
