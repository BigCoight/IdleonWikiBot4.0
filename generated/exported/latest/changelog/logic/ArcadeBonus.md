# ArcadeBonus

1.26 → 1.27. *1 changed.*

### `ArcadeBonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>i</i> = CustomLists.ArcadeShopInfo[floor(e)]
<b>cache.DNSM.ArcadBonDL = i</b>
cache.DNSM.ArcadBonDNz = 1
if save.ArcadeUpg[floor(e)] == 101:
    cache.DNSM.ArcadBonDNz = 2 * cache.DNSM.ArcadBonDNz
elif save.ArcadeUpg[floor(e)] == 102:
    <b>if Companions(178 = Guppy) &gt;= 1:</b>
        <b>i =</b> cache.DNSM.ArcadBonDNz
            <b>* min(10, 6 + Companions(178 = Guppy))</b>
    <b>else:</b>
        <b>i</b> = 6 * cache.DNSM.ArcadBonDNz
    <b>cache.DNSM.ArcadBonDNz = i</b>
if Companions(27 = Spirit Reindeer) == 1:
    cache.DNSM.ArcadBonDNz = 2 * cache.DNSM.ArcadBonDNz
return cache.DNSM.ArcadBonDNz
    * ArbitraryCode5Inputs(
        str(cache.DNSM.ArcadBonDL[3]),
        cache.DNSM.ArcadBonDL[1],
        cache.DNSM.ArcadBonDL[2],
        save.ArcadeUpg[floor(e)], 0, 0
    )
</pre>

</details>
