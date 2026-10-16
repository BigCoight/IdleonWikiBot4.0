# ColosseumAction

1.22 → 1.23. *1 changed.*

### `score`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if save.CurrentMap == 265<i>:</i>
    cache.DNSM.ColoGenInfo[31] +<b>=</b> e / 300 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2)
    <s>, t = Engine.engine,</s>r = i + &quot;{&quot; + round(e / 100 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2))
<i>elif</i> save.CurrentMap == 215<i>:</i>
    cache.DNSM.ColoGenInfo[31] +<b>=</b> e / 30 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2)
    <s>, t = Engine.engine,</s>r = i + &quot;{&quot; + round(e / 10 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2))
<s>)</s>else<i>:</i>
    cache.DNSM.ColoGenInfo[31] +<b>=</b> 0.2 * e * floor(cache.DNSM.ColoGenInfo[30] / 0.2)
    <s>, t = Engine.engine,</s>r = i + &quot;{&quot; + round(0.2 * e * floor(cache.DNSM.ColoGenInfo[30] / 0.2))
<i>save.dummyDisplayPopup</i> = r
<i>save.DummyText</i> = &quot;etcPixelDropLol&quot;
<i>save.dummyDamageDealt</i> = 0
<i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
<s>,</s>createRecycledActor(
    getActorType(34), 8, 457, 2<s>), Engine.engine.gameAttributes.dummyDisplayEXPTYPE = &quot;Null&quot;</s>
)
<b>return (save.dummyDisplayEXPTYPE = &quot;Null&quot;)</b>
</pre>

</details>
