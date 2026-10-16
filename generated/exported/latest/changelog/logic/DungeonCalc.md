# DungeonCalc

1.22 → 1.23. *4 changed.*

### `ArcadeCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
StampBonus_value = max(0.6, 1 - StampBonus(&quot;GoldBallz&quot;) / 100)
ArcadeUpg_entry = save.ArcadeUpg[floor(t)]
if <b>ArcadeUpg_entry == 101:</b>
    <b>return 2</b>
<b>elif</b> ArcadeUpg_entry == 100:
    return 5
elif t == 39:
    return round(StampBonus_value * (5 + 3 * ArcadeUpg_entry))
elif t == 51
    or t == 54
    or t == 999:
    return round(StampBonus_value * (10 + (5 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.43))))
elif t &gt;= 70:
    return round(StampBonus_value * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.92))))
elif t &gt;= 62:
    return round(StampBonus_value * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.69))))
elif t &gt;= 55
    and t != 60
    and t != 61:
    return round(StampBonus_value * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.83))))
else:
    return round(StampBonus_value * (5 + (3 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.3))))
</pre>

</details>

### `BonusCalcs`

- **Added** `keys(temp) e =`
- **Removed** `= keys(temp)`
- **Added** `temp = keys(temp)`
- **Removed** `temp = keys`

<details><summary>the whole rule</summary>

<pre>
… 36 unchanged lines
    cache.DNSM.DungeonStatsB.QTYofItemRAR2 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR3 = 0
    temp = save.DungItems
    <s>e = len(</s>t = keys(temp)
    <b>e = len(t</b>)
    o = 0
    while o &lt; e:
        temp = t[o++]
… 10 unchanged lines
        i[r] = s
        if &quot;allGreyDmg&quot; == CustomMaps.DungItems[str(temp)][1]:
            temp = save.DungItems
            <s>i = len(</s>temp = keys(temp)
            <b>i = len(temp</b>)
            r = 0
            while r &lt; i:
                s = temp[r++]
                if &quot;0&quot; != CustomMaps.DungItems[str(s)][3]:
                    cache.DNSM.DungeonStatsB.allGreyDmg = 0
temp = cache.DNSM.DungeonStatsA
<s>e = len(</s>t = keys(temp)
<b>e = len(t</b>)
o = 0
while o &lt; e:
    temp = t[o++]
    i = cache.DNSM.DungeonStats
    i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)] + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
temp = cache.DNSM.DungeonStatsB
<s>e = len(</s>t = keys(temp)
<b>e = len(t</b>)
o = 0
while o &lt; e:
    temp = t[o++]
    i = cache.DNSM.DungeonStats
    i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)] + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
return 1
</pre>

</details>

### `DungeonScoreAdd`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return</s>save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = round(save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] + t)
<b>return save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]</b>
</pre>

</details>

### `DungeonScoreDivide`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return</s>save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = ceil(save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] / max(t, 0.01))
<b>return save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]</b>
</pre>

</details>
