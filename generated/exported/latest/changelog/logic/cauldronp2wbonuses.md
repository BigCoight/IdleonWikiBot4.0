# cauldronp2wbonuses

1.22 → 1.23. *2 changed.*

### `CauldronBonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if t &lt; 2<i>:</i>
    temp = CustomLists.CauldronP2Wbonuses[floor(t)][floor(s)]
else<i>:</i>
    temp = CustomLists.CauldronP2Wbonuses[floor(t)][floor(i)]
<i>cache.DNSM.Cauldp2wDL1</i> = temp
<s>,</s>if t == 0<i>:</i>
    temp = save.CauldronP2W[0][floor(s + 3 * i)]
<i>elif</i> t == 1<i>:</i>
    temp = save.CauldronP2W[1][floor(s + 2 * i)]
<i>elif</i> t == 2<i>:</i>
    temp = save.CauldronP2W[2][floor(i)]
else<i>:</i>
    temp = save.CauldronP2W[3][floor(i)]
<i>cache.DNSM.Cauldp2wDN1</i> = temp
<i>return</i> max(
    0,
    ArbitraryCode5Inputs(
        str(cache.DNSM.Cauldp2wDL1[2]),
        cache.DNSM.Cauldp2wDL1[0],
        cache.DNSM.Cauldp2wDL1[1],
        cache.DNSM.Cauldp2wDN1, 0, 0
    )
)
<s>)</s>
</pre>

</details>

### `CauldronLvMAX`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if t == 0<i>:</i>
    if s == 0<i>:</i>
        cache.DNSM.Cauldp2wDN1 = 150
    <i>elif</i> s == 1<i>:</i>
        cache.DNSM.Cauldp2wDN1 = 125
    else<b>:</b>
        <b>cache.DNSM.Cauldp2wDN1 = 100</b>
<b>elif t == 1:</b>
    <b>if s == 0:</b>
        cache.DNSM.Cauldp2wDN1 = 100
    else<i>:</i>
        cache.DNSM.Cauldp2wDN1 = 80
<i>elif</i> t == 2<i>:</i>
    cache.DNSM.Cauldp2wDN1 = if i == 0 then 15 else 45
else<b>:</b>
    cache.DNSM.Cauldp2wDN1 = save.PixelHelperActor[5].ActorEvents_232._GenINFO[86]
<i>return</i> cache.DNSM.Cauldp2wDN1<s>)</s>
</pre>

</details>
