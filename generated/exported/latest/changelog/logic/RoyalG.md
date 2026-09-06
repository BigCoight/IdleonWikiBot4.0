# RoyalG

1.20d → 1.21. *1 changed.*

### `BarExpRate`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.rBarXPdn2 = 1
if len(save.RoyalMaps[floor(i)]) &gt; 3<i>:</i>
    <i>cache.DNSM.rBarXPdn2 += RoyalG(&quot;OutpostLV_Bonuses&quot;, 2, 0)</i>
        <i>* save.RoyalMaps[floor(i)][2] / 100</i>
    <i>if</i> save.RoyalMaps[floor(i)][12] &gt;= 1:
        cache.DNSM.rBarXPdn2 = 2 * cache.DNSM.rBarXPdn2
return RoyalG(&quot;BarExpRate_Base&quot;, t, 1)
    * cache.DNSM.rBarXPdn2
    * (1 + 200 * RoyalG(&quot;isMapPurified&quot;, t, 0) / 100)
    * (
        1
        + RoyalG(&quot;OutpostEXPrank&quot;, i, 1)
        * RoyalG(&quot;ArmoryUpgBonus&quot;, 72, 0) / 100
    )
    * (
        1
        + RoyalG(&quot;SupportEXP&quot;, 0, 0)
        * RoyalG(&quot;TotalSupports&quot;, i, 0) / 100
    )
</pre>

</details>
