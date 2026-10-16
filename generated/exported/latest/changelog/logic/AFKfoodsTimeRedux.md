# AFKfoodsTimeRedux

1.22 → 1.23. *1 changed.*

### `AFKfoodsTimeRedux`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>HourlyKillRate_value = HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100</s>
i = cache.DNSM
i.AFKfoodTimes = []
cache.DNSM.AFKfoodTimesFINAL = []
… 16 unchanged lines
cache.DNSM.AFKfooddmgperHrLeftDN = 0
for o in range(floor(save.FoodSlotsOwned)):
    cache.DNSM.AFKfoodTimesDum2 = []
    <s>m = Engine.engine</s>
    i = save.ItemDefinitionsGET
    s = str(save.EquipmentOrder[2][o])
    <i>save.DummyMap</i> = i[s]
    if save.DummyMap.Trigger == -1
        and &quot;Fighting&quot; == e:
        cache.DNSM.AFKfoodTimesDum2.push(
            3600
            / max(HourlyKillRate(&quot;Fighting&quot;), 1)
            * <i>(</i>
                <i>1</i>
                <i>/ max(</i>
                    <i>save.DummyMap.Cooldown / 100</i>
                    <i>* ((100 - ArbitraryCode(&quot;FoodNOTconsume&quot;)) / 100)</i>
                    <i>* FoodBonuses(</i>
                        <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                    <i>), 0.001</i>
                <i>)</i>
            <i>)</i>
            * save.EquipmentQuantity[2][o]
        )
        cache.DNSM.AFKfoodTimesDum2.push(o)
… 8 unchanged lines
        cache.DNSM.AFKfoodTimesDum2.push(
            3600
            / max(HourlyKillRate(e), 1)
            * <i>(</i>
                <i>1</i>
                <i>/ max(</i>
                    <i>save.DummyMap.Cooldown / 100</i>
                    <i>* ((100 - ArbitraryCode(&quot;FoodNOTconsume&quot;)) / 100)</i>
                    <i>* FoodBonuses(</i>
                        <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                    <i>), 0.001</i>
                <i>)</i>
            <i>)</i>
            * save.EquipmentQuantity[2][o]
        )
        cache.DNSM.AFKfoodTimesDum2.push(o)
… 10 unchanged lines
            and &quot;Mining&quot; == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats(&quot;MiningSpeed&quot;) + 0.4)
                * <i>(</i>
                    <i>1</i>
                    <i>/ max(</i>
                        <i>save.DummyMap.Cooldown / 100</i>
                        <i>* ((100 - ArbitraryCode(&quot;FoodNOTconsume&quot;)) / 100)</i>
                        <i>* FoodBonuses(</i>
                            <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                        <i>), 0.001</i>
                    <i>)</i>
                <i>)</i>
                * save.EquipmentQuantity[2][o]
            )
        elif save.DummyMap.Trigger == -6
            and &quot;Choppin&quot; == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats(&quot;ChoppinSpeed&quot;) + 0.4)
                * <i>(</i>
                    <i>1</i>
                    <i>/ max(</i>
                        <i>save.DummyMap.Cooldown / 100</i>
                        <i>* ((100 - ArbitraryCode(&quot;FoodNOTconsume&quot;)) / 100)</i>
                        <i>* FoodBonuses(</i>
                            <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                        <i>), 0.001</i>
                    <i>)</i>
                <i>)</i>
                * save.EquipmentQuantity[2][o]
            )
        elif save.DummyMap.Trigger == -7
            and &quot;Fishing&quot; == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats(&quot;FishingSpeed&quot;) + 0.4)
                * <i>(</i>
                    <i>1</i>
                    <i>/ max(</i>
                        <i>save.DummyMap.Cooldown / 100</i>
                        <i>* ((100 - ArbitraryCode(&quot;FoodNOTconsume&quot;)) / 100)</i>
                        <i>* FoodBonuses(</i>
                            <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                        <i>), 0.001</i>
                    <i>)</i>
                <i>)</i>
                * save.EquipmentQuantity[2][o]
            )
        elif save.DummyMap.Trigger == -8
            and &quot;Catching&quot; == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats(&quot;CatchingSpeed&quot;) + 0.4)
                * <i>(</i>
                    <i>1</i>
                    <i>/ max(</i>
                        <i>save.DummyMap.Cooldown / 100</i>
                        <i>* ((100 - ArbitraryCode(&quot;FoodNOTconsume&quot;)) / 100)</i>
                        <i>* FoodBonuses(</i>
                            <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                        <i>), 0.001</i>
                    <i>)</i>
                <i>)</i>
                * save.EquipmentQuantity[2][o]
            )
        else:
… 24 unchanged lines
        if cache.DNSM.AFKfooddmgperHrLeftDN &gt; 0:
            cache.DNSM.AFKfoodTimesDum2.push(
                save.DummyMap.Cooldown
                * <i>FoodBonuses(</i>
                    <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                <i>)</i>
                * save.EquipmentQuantity[2][o]
            )
            cache.DNSM.AFKfoodTimesDum2.push(o)
            cache.DNSM.AFKfoodTimesDum2.push(min(round(cache.DNSM.AFKfooddmgperHrLeftDN / min(save.DummyMap.Amount * FoodBonuses(save.DummyMap.Effect + &quot;EffectBonus&quot;), PlayerHPmax())), min(t / max(save.DummyMap.Cooldown * <i>FoodBonuses(save.DummyMap.Effect + &quot;CooldownBonus&quot;)</i>, 1), save.EquipmentQuantity[2][o])))
            cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
            s = cache.DNSM
            s.AFKfooddmgperHrLeftDN = cache.DNSM.AFKfooddmgperHrLeftDN - min(
                t
                / max(
                    save.DummyMap.Cooldown
                    * <i>FoodBonuses(</i>
                        <i>save.DummyMap.Effect + &quot;CooldownBonus&quot;</i>
                    <i>)</i>, 1
                ),
                save.EquipmentQuantity[2][o]
            )
… 26 unchanged lines
    r += 1
    temp = 0
    while temp &lt; len(cache.DNSM.AFKfoodTimes):
        <s>if</s>e = temp
        <b>temp</b> +<i>= 1</i>
        <i>if e</i> == 0
            or cache.DNSM.AFKfoodTimes[e][0] &lt; cache.DNSM.AFKfoodTimesSortDN:
            cache.DNSM.AFKfoodTimesSortDN2 = e
            i = cache.DNSM
… 8 unchanged lines
cache.DNSM.AFKfoodConsumeWARNING.push(
    t / 3600
    * HourlyKillRate(&quot;Fighting&quot;)
    * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
)
if len(cache.DNSM.AFKfoodTimesFINAL) &gt; 0:
    for index in range(len(cache.DNSM.AFKfoodTimesFINAL)):
        if not (t &gt; cache.DNSM.AFKfoodTimesFINAL[index][0]):
            if index == 0:
                i = cache.DNSM
                i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + t / 3600
                    * HourlyKillRate(&quot;Fighting&quot;)
                    * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
            else:
                s = cache.DNSM
                s.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + (
                    t
                    - cache.DNSM.AFKfoodTimesFINAL[index - 1][0]
                ) / 3600
                    * HourlyKillRate(&quot;Fighting&quot;)
                    * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
            if cache.DNSM.AFKfoodTimesFINAL[index][2] != -1:
                if cache.DNSM.AFKfoodTimesSortDN4 == 1:
                    save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] = round(max(save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] - cache.DNSM.AFKfoodTimesFINAL[index][2], (cache.DNSM.AFKfoodTimesFINAL[index][0] - t) / cache.DNSM.AFKfoodTimesFINAL[index][0] * save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])]))
… 4 unchanged lines
            i = cache.DNSM
            i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + cache.DNSM.AFKfoodTimesFINAL[index][0] / 3600
                * HourlyKillRate(&quot;Fighting&quot;)
                * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
        else:
            i = cache.DNSM
            i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + (
                cache.DNSM.AFKfoodTimesFINAL[index][0]
                - cache.DNSM.AFKfoodTimesFINAL[index - 1][0]
            ) / 3600
                * HourlyKillRate(&quot;Fighting&quot;)
                * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
        if save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] &lt;= cache.DNSM.AFKfoodTimesFINAL[index][2]
            or cache.DNSM.AFKfoodTimesFINAL[index][2] == -1:
            if cache.DNSM.AFKfoodTimesSortDN4 == 1:
… 23 unchanged lines
            - cache.DNSM.AFKfoodTimesFINAL[round(len(cache.DNSM.AFKfoodTimesFINAL) - 1)][0]
        ) / 3600
            * HourlyKillRate(&quot;Fighting&quot;)
            * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
else:
    i = cache.DNSM
    i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + t / 3600
        * HourlyKillRate(&quot;Fighting&quot;)
        * <i>(HourlyKillRate(&quot;SurvivabilityPCT&quot;) / 100)</i>
cache.DNSM.AFKfoodConsumeWARNING.push(cache.DNSM.AFKfoodTimesSortDNreturn)
return cache.DNSM.AFKfoodTimesSortDNreturn
</pre>

</details>
