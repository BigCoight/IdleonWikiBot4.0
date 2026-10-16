# FishingToolkit

1.22 → 1.23. *1 changed.*

### `D0`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.FishTKdl2</i> = []<s>t = i</s>
<s>cache.DNSM.FishTKdl2 = i</s>
cache.DNSM.FishTKdn3 = 0
<i>cache.DNSM.FishTKdl3</i> = []<s>t = i</s>
<s>cache.DNSM.FishTKdl3 = i</s>
cache.DNSM.FishTKdl2.push(0)
cache.DNSM.FishTKdl2.push(0)
cache.DNSM.FishTKdl2.push(0)
cache.DNSM.FishTKdl2.push(0)
<i>cache.DNSM.FishTKdn3</i> = save.PersonalValuesMap.FishingSpotIndex
if save.CurrentMap == 54<i>:</i>
    if cache.DNSM.FishTKdn3 == 1<i>:</i>
        cache.DNSM.FishTKdl2[0] = <s>40 else CurrentMap_value</s>30
        <s>,</s>cache.DNSM.FishTKdl2[1] = <s>40 else CurrentMap_value</s>5
    <i>elif</i> cache.DNSM.FishTKdn3 == 0<i>:</i>
        cache.DNSM.FishTKdl2[1] = <s>40 else CurrentMap_value</s>25
        <s>,</s>cache.DNSM.FishTKdl2[2] = <s>40 else CurrentMap_value</s>5
<i>elif</i> save.CurrentMap == 55<i>:</i>
    if cache.DNSM.FishTKdn3 == 2<i>:</i>
        cache.DNSM.FishTKdl2[2] = <s>40 else CurrentMap_value</s>35
    <i>elif</i> cache.DNSM.FishTKdn3 == 1<i>:</i>
        cache.DNSM.FishTKdl2[2] = <s>40 else CurrentMap_value</s>15
        <i>cache.DNSM.FishTKdl2[3] = 30</i>
    <i>elif cache.DNSM.FishTKdn3 == 0:</i>
        cache.DNSM.FishTKdl2[3] = 40
<i>elif save.CurrentMap == 61:</i>
    <i>if</i> cache.DNSM.FishTKdn3 == <i>2:</i>
        <i>cache.DNSM.FishTKdl2[2] = 45</i>
    <i>elif cache.DNSM.FishTKdn3 == 1:</i>
        cache.DNSM.FishTKdl2[3] = <i>54</i>
    <i>elif cache.DNSM.FishTKdn3 == 0:</i>
        <i>cache.DNSM.FishTKdl2[3] = 70</i>
return cache.DNSM.FishTKdl[0] + cache.DNSM.FishTKdl2[0]
</pre>

</details>
