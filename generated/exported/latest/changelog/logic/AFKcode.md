# AFKcode

1.22 → 1.23. *5 changed.*

### `AnvilPA`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
for index in range(len(save.AnvilPAselect)):
    AnvilPAselect_entry = floor(save.AnvilPAselect[index])
    AnvilProductionInfo_entry = CustomLists.AnvilProductionInfo[AnvilPAselect_entry][1]
    if save.AnvilPAselect[index] != -1
        and save.AnvilPA[AnvilPAselect_entry][0] &lt; AnvilProduceStats(&quot;Cap&quot;)<i>:</i>
        save.AnvilPA[AnvilPAselect_entry][2] +<b>=</b> AnvilProduceStats(&quot;ProductionSpeed&quot;) * t
        <i>if</i> save.AnvilPA[AnvilPAselect_entry][2] &gt;= AnvilProductionInfo_entry<s>)</s>:
            cache.DNSM.AFKgetDN1 = min(
                AnvilProduceStats(&quot;Cap&quot;)
                - save.AnvilPA[AnvilPAselect_entry][0],
                floor(save.AnvilPA[AnvilPAselect_entry][2] / AnvilProductionInfo_entry)
            )
            save.AnvilPA[AnvilPAselect_entry][2] = min(save.AnvilPA[AnvilPAselect_entry][2] - AnvilProductionInfo_entry * cache.DNSM.AFKgetDN1, AnvilProductionInfo_entry)
            save.AnvilPA[AnvilPAselect_entry][0] += cache.DNSM.AFKgetDN1
            save.AnvilPA[AnvilPAselect_entry][1] += cache.DNSM.AFKgetDN1
                * AnvilProduceStats(&quot;ProdExpBonus&quot;)
                * CustomLists.AnvilProductionInfo[AnvilPAselect_entry][3]
            save.AnvilPA[AnvilPAselect_entry][3] += cache.DNSM.AFKgetDN1
            if save.MenuType2 == 17
                and save.PixelHelperActor[3].ActorEvents_201._UIinventoryOn4[0] == 1:
                save.PixelHelperActor[3].ActorEvents_201._GenINFO[5] = 1
</pre>

</details>

### `Cauldron`

- **Added** `save.PixelHelperActor[5].ActorEvents_232._GenINFO[49] + = t`
- **Removed** `= save.PixelHelperActor[5].ActorEvents_232._GenINFO[49] + t`

<details><summary>the whole rule</summary>

<pre>
<b>save.PixelHelperActor[5].ActorEvents_232._GenINFO[49] += t</b>
return save.PixelHelperActor[5].ActorEvents_232._GenINFO[49]<s>= save.PixelHelperActor[5].ActorEvents_232._GenINFO[49] + t</s>
</pre>

</details>

### `Construction`

- **Added** `save.PixelHelperActor[8].ActorEvents_481._GenINFO[19] + = t`
- **Removed** `= save.PixelHelperActor[8].ActorEvents_481._GenINFO[19] + t`

<details><summary>the whole rule</summary>

<pre>
<b>save.PixelHelperActor[8].ActorEvents_481._GenINFO[19] += t</b>
return save.PixelHelperActor[8].ActorEvents_481._GenINFO[19]<s>= save.PixelHelperActor[8].ActorEvents_481._GenINFO[19] + t</s>
</pre>

</details>

### `Cooking`

- **Added** `save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] + = t`
- **Removed** `= save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] + t`

<details><summary>the whole rule</summary>

<pre>
<b>save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] += t</b>
return save.PixelHelperActor[21].ActorEvents_510._GenINFO[70]<s>= save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] + t</s>
</pre>

</details>

### `Pets`

- **Added** `save.PixelHelperActor[22].ActorEvents_548._GenINFO[35] + = t`
- **Removed** `= save.PixelHelperActor[22].ActorEvents_548._GenINFO[35] + t`

<details><summary>the whole rule</summary>

<pre>
<b>save.PixelHelperActor[22].ActorEvents_548._GenINFO[35] += t</b>
return save.PixelHelperActor[22].ActorEvents_548._GenINFO[35]<s>= save.PixelHelperActor[22].ActorEvents_548._GenINFO[35] + t</s>
</pre>

</details>
