# GamingStatType

1.22 → 1.23. *2 added, 2 changed.*

**New rules (2):** `BlackStarsLEFT`, `CanWeDoubleBlackstar`

### `PaletteBonus`

- **Added** `* max(1, 1 + (save.Spelunk[49][index] + floor(save.Spelunk[49][index] / 2)))`

<details><summary>the whole rule</summary>

<pre>
… 28 unchanged lines
            and index == 12:
            cache.DNSM.PaletteBonz[index] *= (2 + 0.5 * GamingStatType(&quot;SuperBitType&quot;, 59, 0))
        cache.DNSM.PaletteBonz[index] *= (1 + Thingies(&quot;LegendPTS_bonus&quot;, 10, 0) / 100)
            <b>* max(</b>
                <b>1, 1</b>
                <b>+ save.Spelunk[49][index]</b>
                <b>+ floor(save.Spelunk[49][index] / 2)</b>
            <b>)</b>
            * (1 + 0.5 * Spelunk(&quot;DoWeHaveLoreN1&quot;, 8, 0))
    cache.DNSM.PaletteBonz.push(round(cache.DNSM.PaletteDNz))
    if cache.DNSM.PaletteDNz is set:
        deletee.PaletteDNz
return if t == -1 then 0 else cache.DNSM.PaletteBonz[floor(t)]
</pre>

</details>

### `PongScore`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.RallyHitsP</i> = save.PixelHelperActor[23].ActorEvents_577._GenINFO[62]
<i>cache.DNSM.GoalsP</i> = save.PixelHelperActor[23].ActorEvents_577._GenINFO[65]
<s>, e.GoalsP = i,</s>if t == 0<i>:</i>
    <i>return</i> 5 * (1 + cache.DNSM.GoalsP)
<i>elif</i> t == 1<i>:</i>
    <i>return</i> 2 * (1 + cache.DNSM.GoalsP)
<i>elif</i> t == 2
    or t == 2<i>:</i>
    <i>return</i> 50 * (1 + cache.DNSM.GoalsP)
else<b>:</b>
    <b>return</b> 0<s>)</s>
</pre>

</details>
