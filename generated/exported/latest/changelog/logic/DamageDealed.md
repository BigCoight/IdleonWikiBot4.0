# DamageDealed

1.23b → 1.24. *1 changed.*

### `Max`

- **Added** RunCodeOfTypeXforThingY("CardLv", "fallEvent2"), additive
  <br>`+ RunCodeOfTypeXforThingY("CardLv", "fallEvent2")`

<details><summary>the whole rule</summary>

<pre>
… 49 unchanged lines
        + Summoning(&quot;VaultUpgBonus&quot;, 0, 0)
        + Summoning(&quot;VaultUpgBonus&quot;, 20, 0) * Summoning(&quot;VaultKillzTotal&quot;, 5, 0)
    )
    cache.DNSM.DamageDealtLIST[0] += (StampBonus(&quot;BaseDmg&quot;) + EtcBonus(&quot;16&quot; = BASE DAMAGE) + ArbitraryCode(&quot;StatueBonusGiven0&quot;) + (cache.DNSM.BoxRewards.basedmg + (cache.DNSM.AlchBubbles.bdmgHP * getLOG(max(PlayerHPmax() - 250, 1)) + cache.DNSM.AlchBubbles.bdmgSPD * (Log2(max(PlayerSpeedBonus() - 0.1, 0)) / 0.25) + (cache.DNSM.AlchBubbles.bdmgMP * getLOG(max(PlayerMPmax() - 150, 1)) + (CardBonus(4 = +{ Base Damage) + <b>(</b>Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 4, 0) <b>+ RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;fallEvent2&quot;</b>)))))<b>))</b>
    if cache.DNSM.DamageDealtLIST[0] &gt; 4000:
        cache.DNSM.DamageDealtLIST[0] = 4000 + max(pow(cache.DNSM.DamageDealtLIST[0] - 4000, 0.91), 0)
        if cache.DNSM.DamageDealtLIST[0] &gt; 15000:
… 302 unchanged lines
</pre>

</details>
