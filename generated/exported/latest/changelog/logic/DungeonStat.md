# DungeonStat

1.22 → 1.23. *2 changed.*

### `CRITCHANCE`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>cache.DNSM.DungCRTch = 0
<i>if</i> cache.DNSM.DungeonStats.sneakCR &gt; 0.5<i>:</i>
    <i>cache.DNSM.DungCRTch</i> = min(
        cache.DNSM.sneakCRVAL
        * cache.DNSM.DungeonStats.sneakCR, 30
    <s>), cache.DNSM.DungCRTch = i, 5</s>
    <s>+ cache.DNSM.DungCRTch</s>
    <s>+ 15 * floor(cache.DNSM.DungeonStats.critGodU / 599)</s>
    <s>+ cache.DNSM.DungeonStats.critChance</s>
    <s>+ cache.DNSM.DungeonStats.dmgCritSpdU * len(cache.DNSM.dmgCritSpdUVAL)</s>
    <s>+ EtcBonus(&quot;31&quot; = % CRIT CHANCE)</s>
    )
<b>return 5 + cache.DNSM.DungCRTch + 15</b>
    <b>* floor(cache.DNSM.DungeonStats.critGodU / 599) + (cache.DNSM.DungeonStats.critChance + (cache.DNSM.DungeonStats.dmgCritSpdU * len(cache.DNSM.dmgCritSpdUVAL) + EtcBonus(&quot;31&quot; = % CRIT CHANCE)))</b>
</pre>

</details>

### `MP`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.PlayerMPmaxDN</i> = 10 + CardBonus(61 = +{ Base Dungeon MP) + 3
    * DungeonCalc(&quot;TraitBonus&quot;, 8)
    * cache.DNSM.DungeonStats.QTYofItemRAR2 + 5
    * DungeonCalc(&quot;TraitBonus&quot;, 2) + TotalStats(&quot;WIS&quot;) + (cache.DNSM.DungeonStats.maxMp + cache.DNSM.DungeonStats.hpMpBloU)
<i>return</i> if DungeonCalc(&quot;TraitBonus&quot;, 26) == 1 then 1
    else (1 + EtcBonus(&quot;38&quot; = % TOTAL MP) / 100)
    * (1 + 100 * floor(cache.DNSM.DungeonStats.manaGodU / 1.9) / 100)
    * cache.DNSM.PlayerMPmaxDN<s>)</s>
</pre>

</details>
