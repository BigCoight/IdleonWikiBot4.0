# CauldronStats

1.22 → 1.23. *1 changed.*

### `LiquidCap`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 10 unchanged lines
        cache.DNSM.CauldStatDN1bb = SaltLick(5 = +{% Liquid rate and Capacity for all liqu…) / 100 + 2
cache.DNSM.CauldStatDNh20 = cache.DNSM.AlchBubbles.LqdCap
    * max(pow(save.PixelHelperActor[5].ActorEvents_232._GenINFO[87] / 25, 0.3), 0)
<s>CauldStatDNh20_value = cache.DNSM.CauldStatDNh20 + (</s>
    <s>StampBonus(&quot;LiquidCap&quot;)</s>
    <s>+ ceil(ArcadeBonus(7 = +{ Cap for all Liquids))</s>
<s>)</s>
if t == 0:
    return (
        1
… 6 unchanged lines
            + cache.DNSM.CauldStatDN1
            + cache.DNSM.AlchVials.Liquid1Cap
            + cauldronp2wbonuses(&quot;CauldronBonus&quot;, 1, 0, &quot;1&quot;)
            + <i>cache.DNSM.CauldStatDNh20</i>
            <i>+ StampBonus(&quot;LiquidCap&quot;)</i>
            <i>+ ceil(ArcadeBonus(7 = +{ Cap for all Liquids))</i>
        )
elif t == 1:
    return if save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] &gt;= 2
… 8 unchanged lines
            + cache.DNSM.CauldStatDN1
            + cache.DNSM.AlchVials.Liquid2Cap
            + cauldronp2wbonuses(&quot;CauldronBonus&quot;, 1, 1, &quot;1&quot;)
            + <i>cache.DNSM.CauldStatDNh20</i>
            <i>+ StampBonus(&quot;LiquidCap&quot;)</i>
            <i>+ ceil(ArcadeBonus(7 = +{ Cap for all Liquids))</i>
        ) else 0
elif t == 2:
    return if save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] &gt;= 3
… 23 unchanged lines
            10
            + cache.DNSM.CauldStatDN1
            + cauldronp2wbonuses(&quot;CauldronBonus&quot;, 1, 3, &quot;1&quot;)
            + <i>cache.DNSM.CauldStatDNh20</i>
            <i>+ StampBonus(&quot;LiquidCap&quot;)</i>
            <i>+ ceil(ArcadeBonus(7 = +{ Cap for all Liquids))</i>
        )
else:
    return 0
</pre>

</details>
