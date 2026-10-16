# organizeCoinTXT

1.22 → 1.23. *1 changed.*

### `organizeCoinTXT`

- **Retuned** `Engine.engine.gameAttributes.DummyNumber  ->  save.DummyNumber`
- **Retuned** `t = Engine.engine t.gameAttributes.DummyList2  ->  save.DummyList2`
- **Retuned** `t = Engine.engine Engine.engine.gameAttributes.DummyList3  ->  save.DummyList3`
- **Removed** `t = Engine.engine t.gameAttributes.DummyNumber =`
- **Added** `=, in 2 places`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber2  ->  save.DummyNumber2`
- **Removed** `t = Engine.engine t.gameAttributes.DummyNumber2 =`
- **Retuned** `t.gameAttributes.DummyText  ->  save.DummyText, in 2 places`
- **Retuned** `i  ->  save.DummyList`
- **Removed** `t = Engine.engine Engine.engine.gameAttributes.DummyList = i`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyNumber</i> = e
<i>save.DummyList2</i> = []
i = []
<i>save.DummyList3</i> = i
cache.DNSM.OrgCdn1 = 0
cache.DNSM.OrgCdn2 = 0
cache.DNSM.OrgCdtz = &quot;&quot;
cache.DNSM.OrgCdtz2 = &quot;&quot;
e = 0
while e &lt; floor(totalcointypes(0))
    and (e++, save.DummyNumber &gt; 10000000000):
    <s>t = Engine.engine</s>
    <s>t.gameAttributes.DummyNumber =</s>save.DummyNumber /<b>=</b> 100
    t = cache.DNSM
    t.OrgCdn1 = cache.DNSM.OrgCdn1 + 1
if save.DummyNumber == 0:
    save.DummyList2.push(CustomLists.CoinStrings[0])
    save.DummyList3.push(&quot;@@0&quot;)
else:
    <i>save.DummyNumber2</i> = 0
    for i in range(5):
        if save.DummyNumber &lt; pow(100, i):
            break
        <s>t = Engine.engine</s>
        <s>t.gameAttributes.DummyNumber2 =</s>save.DummyNumber2 +<b>=</b> 1
    t = cache.DNSM
    t.OrgCdn2 = str(save.DummyNumber).indexOf(&quot;.&quot;)
    if cache.DNSM.OrgCdn2 &lt; 0:
… 6 unchanged lines
        if len(str(cache.DNSM.OrgCdtz2)) - (2 + 2 * i) &gt;= 0
            and &quot;0&quot; != str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2)) - (2 + 2 * i)):
            t = Engine.engine
            <i>save.DummyText</i> = str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2)) - (2 + 2 * i)) + str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2)) - (1 + 2 * i))
        else:
            t = Engine.engine
            <i>save.DummyText</i> = &quot;@@&quot; + str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2)) - (1 + 2 * i))
        save.DummyList3.push(save.DummyText)
<i>save.DummyList</i> = []<s>t = Engine.engine</s>
<s>Engine.engine.gameAttributes.DummyList = i</s>
save.DummyList.push(save.DummyList2)
save.DummyList.push(save.DummyList3)
return save.DummyList
</pre>

</details>
