# GetSetBonus

1.22 → 1.23. *1 changed.*

### `Bonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
t = cache.DNSM
if cache.DNSM.SetBonusTOTz is not set
    or n == -1:
    t = cache.DNSM
    t.SetBonusTOTz = new StringMap()
    t = CustomMaps.EquipmentSets
    <s>s = len(</s>i = keys(t)
    <b>s = len(i</b>)
    r = 0
    while r &lt; s:
        temp = i[r++]
        if temp in str(save.OptionsListAccount[379]).split(&quot;,&quot;):
            t = cache.DNSM.SetBonusTOTz
            t[str(temp)] = CustomMaps.EquipmentSets[str(temp)][3][2]
        elif GetSetBonus(str(temp), &quot;PartsOn&quot;, 0, 0) &gt;= GetSetBonus(str(temp), &quot;PartsReq&quot;, 0, 0):
            t = cache.DNSM.SetBonusTOTz
            t[str(temp)] = CustomMaps.EquipmentSets[str(temp)][3][2]
            if GetSetBonus(&quot;N&quot;, &quot;PermaUnlock&quot;, 0, 0) == 1
                and str(temp) not in str(save.OptionsListAccount[379]):
                save.OptionsListAccount[379] += (&quot;,&quot; + temp)
        else:
            cache.DNSM.SetBonusTOTz[str(temp)] = 0
return cache.DNSM.SetBonusTOTz[e]
</pre>

</details>
