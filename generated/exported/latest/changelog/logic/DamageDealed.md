# DamageDealed

1.21 → 1.22. *1 changed.*

### `Max`

- **Added** JellyOperation("RoG_BonusQTY", 37, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 37, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 289 unchanged lines
    )
    cache.DNSM.DamageDealtLIST[2] *= (1 + Minehead(&quot;BonusQTY&quot;, 0, 0) / 100)
        * (1 + Minehead(&quot;WepPowDmgPCT&quot;, 0, 0) / 100)
        <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 37, 0) / 100)</b>
        * (1 + RoyalG(&quot;StatueBon&quot;, 0, 0) / 100)
    t = save.WeeklyBoss
    if &quot;g&quot; in save.WeeklyBoss:
… 55 unchanged lines
</pre>

</details>
