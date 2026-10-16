# RiftStuff

1.22 → 1.23. *2 changed.*

### `KillroyDMG`

- **Retuned** `Engine.engine.gameAttributes.DummyNumber3  ->  save.DummyNumber3`

<details><summary>the whole rule</summary>

<pre>
if cache.DNSM.KilRoDmg is not set:
    cache.DNSM.KilRoDmg = 0
    for index in range(len(CustomLists.DeathNoteMobs)):
        <i>save.DummyNumber3</i> = index
        for index2 in range(len(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)])):
            o = cache.DNSM.KilRoDmg
            o += save.KRbest[str(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)][index2])]
            cache.DNSM.KilRoDmg = o
    cache.DNSM.KilRoDmg = floor(pow(cache.DNSM.KilRoDmg, 0.4))
return cache.DNSM.KilRoDmg
</pre>

</details>

### `eclipseSkulls`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i = cache.DNSM
if cache.DNSM.EclipseSk is not set:
    cache.DNSM.EclipseSk = 0
    for index in range(6):
        cache.DNSM[&quot;5secDN&quot;] = index
        for <i>index2</i> in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM[&quot;5secDN&quot;])])):
            <s>i = Engine.engine</s>o = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM[&quot;5secDN&quot;])][<i>index2</i>])
            <i>save.DummyNumber3</i> = o
            <i>save.DummyNumber4</i> = 0
            if save.DummyNumber3 &gt;= 0:
                <i>save.DummyNumber4</i> = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0] - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]<s>i.gameAttributes.DummyNumber4 = o</s>
                i = save.PlayerDATABASE
                <s>u = len(</s>o = keys(i)
                <b>u = len(o</b>)
                r = 0
                while r &lt; u:
                    i = o[r++]
                    if save.UserInfo[0] != i:
                        <s>temp = Engine.engine</s>
                        <s>temp.gameAttributes.DummyNumber4 =</s>save.DummyNumber4 +<b>=</b> (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            if WorkbenchStuff(&quot;DeathNoteRank&quot;, save.DummyNumber4, 0) &gt;= 15:
                i = cache.DNSM
                i.EclipseSk = round(cache.DNSM.EclipseSk + 1)
return 5 * cache.DNSM.EclipseSk
</pre>

</details>
