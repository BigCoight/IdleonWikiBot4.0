# RunCodeOfTypeXforThingY

1.25 → 1.26. *1 added, 3 changed.*

**New rules (1):** `MaxOverkillTierz`

### `JusticeAccept`

- **Retuned** `index  ->  s, in 3 places`
- **Retuned** `cache.DNSM.JusticeAcceptzDN  ->  s = cache.DNSM s.JusticeAcceptzDN`

<details><summary>the whole rule</summary>

<pre>
JusticeCases_entry = str(CustomLists.HolesInfo[62 = JusticeCases][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])])
if t in str(JusticeCases_entry.split(&quot;|&quot;)[2]):
    cache.DNSM.JusticeAcceptzDN = 0
    for <i>s</i> in range(len(str(JusticeCases_entry.split(&quot;|&quot;)[2]).split(&quot;.&quot;))):
        if t in str(str(JusticeCases_entry.split(&quot;|&quot;)[2]).split(&quot;.&quot;)[<i>s</i>]):
            cache.DNSM.JusticeAcceptzDN = StringTools.replace(str(str(JusticeCases_entry.split(&quot;|&quot;)[2]).split(&quot;.&quot;)[<i>s</i>]), t, &quot;&quot;)
            if t in str(JusticeCases_entry.split(&quot;|&quot;)[4]):
                <i>s = cache.DNSM</i>
                <i>s.JusticeAcceptzDN</i> = round(
                    cache.DNSM.JusticeAcceptzDN
                    * ceil((save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] + 1) / 5)
                )
            if &quot;THE_HARBINGER&quot; == str(RunCodeOfType(&quot;Justice_EnemyName&quot;))
                and &quot;c&quot; == t:
                cache.DNSM.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * (1 + 0.25 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] / 13))
                )
    return cache.DNSM.JusticeAcceptzDN
return 0
</pre>

</details>

### `JusticeReject`

- **Retuned** `index  ->  s, in 3 places`
- **Retuned** `cache.DNSM.JusticeAcceptzDN  ->  s = cache.DNSM s.JusticeAcceptzDN`

<details><summary>the whole rule</summary>

<pre>
JusticeCases_entry = str(CustomLists.HolesInfo[62 = JusticeCases][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])])
if t in str(JusticeCases_entry.split(&quot;|&quot;)[3]):
    cache.DNSM.JusticeAcceptzDN = 0
    for <i>s</i> in range(len(str(JusticeCases_entry.split(&quot;|&quot;)[3]).split(&quot;.&quot;))):
        if t in str(str(JusticeCases_entry.split(&quot;|&quot;)[3]).split(&quot;.&quot;)[<i>s</i>]):
            cache.DNSM.JusticeAcceptzDN = StringTools.replace(str(str(JusticeCases_entry.split(&quot;|&quot;)[3]).split(&quot;.&quot;)[<i>s</i>]), t, &quot;&quot;)
            if t in str(JusticeCases_entry.split(&quot;|&quot;)[4]):
                <i>s = cache.DNSM</i>
                <i>s.JusticeAcceptzDN</i> = round(
                    cache.DNSM.JusticeAcceptzDN
                    * ceil((save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] + 1) / 5)
                )
    return cache.DNSM.JusticeAcceptzDN
return 0
</pre>

</details>

### `OverkillStuffs`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 20 unchanged lines
        )
if t == 2:
    cache.DNSM.S2Nz4 = 1
    <i>while if cache.DNSM.S2Nz4 &lt; round</i>(<i>RunCodeOfTypeXforThingY(&quot;MaxOverkillTierz&quot;, &quot;0&quot;</i>)<b>) then (t = DamageDealed(&quot;Max&quot;), r = save.MonsterDefinitionsGET, e = save.AFKtarget, t = t &gt;= r[e].MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, cache.DNSM.S2Nz4)) else (t = false), t</b>:
        t = DamageDealed(&quot;Max&quot;)
        r = <i>save.AFKtarget</i>
        if t <i>&gt;= save.MonsterDefinitionsGET[</i>r<s>[save.AFKtarget</s>].MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, <i>cache.DNSM.S2Nz4 + 9):</i>
            <i>r = cache.DNSM</i>
            <i>r.S2Nz4 = round(cache.DNSM.S2Nz4 + 10)</i>
        <i>else:</i>
            <i>t = cache.DNSM</i>
            <i>t.S2Nz4 = round(cache.DNSM.S2Nz4</i> + 1)
    <i>return min(</i>
        <i>RunCodeOfTypeXforThingY(&quot;MaxOverkillTierz&quot;, &quot;0&quot;),</i>
        cache.DNSM.S2Nz4
    <i>)</i>
if t == 3:
    t = DamageDealed(&quot;Max&quot;)
    if t &gt;= save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal * cache.DNSM.OverkillEXPONENT
… 9 unchanged lines
</pre>

</details>
