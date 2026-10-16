# ArcadeBonus

1.22 → 1.23. *1 changed.*

### `ArcadeBonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.ArcadBonDL = CustomLists.ArcadeShopInfo[floor(e)]
cache.DNSM.ArcadBonDNz = 1
if save.ArcadeUpg[floor(e)] == 101:
    cache.DNSM.ArcadBonDNz = 2 * cache.DNSM.ArcadBonDNz
<b>elif save.ArcadeUpg[floor(e)] == 102:</b>
    <b>cache.DNSM.ArcadBonDNz = 6 * cache.DNSM.ArcadBonDNz</b>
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
