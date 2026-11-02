# Summoning

1.24 → 1.25. *1 changed.*

### `AllMasterclassDropz`

- **Retuned** RandomEvent("KillroyBonuses", 4, 0), no longer as a percentage bonus; now as a multiplier, floored at 1
  <br>`1 + RandomEvent("KillroyBonuses", 4, 0) / 100  ->  max(1, RandomEvent("KillroyBonuses", 4, 0))`

<details><summary>the whole rule</summary>

<pre>
return <b>max</b>(1<i>,</i> RandomEvent(&quot;KillroyBonuses&quot;, 4, 0)<s>/ 100</s>)
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 49, 0) / 100)
    * (1 + cache.DNSM.AlchVials[&quot;7masta&quot;] / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 4, 0) / 100)
    * (1 + Companions(38 = Balloonfish))
    * (1 + EtcBonus(&quot;101&quot; = % MASTERCLASS DROPS) / 100)
    * (1 + EtcBonus(&quot;106&quot; = % BONUS MC DROPS) / 100)
    * (1 + min(RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;fm_rat&quot;), 25) / 100)
</pre>

</details>
