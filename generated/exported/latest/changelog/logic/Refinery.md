# Refinery

1.22 → 1.23. *1 changed.*

### `FuelCalc`

- **Retuned** `Engine.engine.gameAttributes.DummyText2  ->  save.DummyText2, in 2 places`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.RefineDN0 = 0
cache.DNSM.RefineDN1 = 0
for index in range(6):
    if &quot;Blank&quot; != CustomLists.RefineryInfo[floor(t)][index]:
        if &quot;Refinery&quot; in str(CustomLists.RefineryInfo[floor(t)][index]):
            <i>save.DummyText2</i> = &quot;SaltySpitoon_&quot; + round(t)
        s = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
        cache.DNSM.RefineDN1 = floor(
            s[str(CustomLists.RefineryInfo[floor(t)][index])]
            / max(
                0,
                Refinery(
                    &quot;CostsMulti&quot;,
                    save.Refinery[floor(3 + t)][1]
                )
                * CustomLists.RefineryInfo[floor(t)][index + 6]
            )
        )
        <i>save.DummyText2</i> = &quot;no&quot;
        if cache.DNSM.RefineDN1 &lt; cache.DNSM.RefineDN0
            or index == 0:
            cache.DNSM.RefineDN0 = cache.DNSM.RefineDN1
return cache.DNSM.RefineDN0
    * Refinery(&quot;CycleInitialTime&quot;, floor(t / 3))
</pre>

</details>
