# GenerateMonsterDrops

1.22 → 1.23. *1 changed.*

### `GenerateMonsterDrops`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 10 unchanged lines
    if &quot;N/A&quot; == temp[3]
        or save.QuestComplete[str(temp[3])] == 0:
        cache.DNSM.MonsDropNum = 1
    if cache.DNSM.MonsDropNum == 1<i>:</i>
        if &quot;SmithingRecipes&quot; in str(temp[0])
            or &quot;TalentBook&quot; in str(temp[0])<i>:</i>
            i = cache.DNSM
            <i>i.MonsterDropDN</i> = floor(min(DropOdds(e, temp[1]), 1))
        <i>elif</i> &quot;PremiumGem&quot; in str(temp[0])
            or &quot;Timecandy&quot; in str(temp[0])<i>:</i>
            if randomFloat() &lt; temp[1] * pow(TotalStats(&quot;Drop_Rarity&quot;), 0.2)<i>:</i>
                cache.DNSM.MonsterDropDN = 1.271001
            else<b>:</b>
                cache.DNSM.MonsterDropDN = 0
        else<b>:</b>
            i = cache.DNSM
            <i>i.MonsterDropDN</i> = DropOdds(e, temp[1])
        <i>if</i> cache.DNSM.MonsterDropDN != 0<s>)</s>:
            cache.DNSM.MonsDropDL2 = []
            cache.DNSM.MonsDropDL2.push(temp[0])
            cache.DNSM.MonsDropDL2.push(round(temp[2] * cache.DNSM.MonsterDropDN))
… 141 unchanged lines
</pre>

</details>
