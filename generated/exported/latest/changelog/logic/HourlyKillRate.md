# HourlyKillRate

1.22 → 1.23. *2 changed.*

### `Fighting`

- **Removed** `= i i = [] t`
- **Removed** `i`

<details><summary>the whole rule</summary>

<pre>
t.HourlyKillsMAP = i
<i>cache.DNSM.HourlyKillsMAPoutput</i> = []<s>t = i</s>
<s>cache.DNSM.HourlyKillsMAPoutput = i</s>
cache.DNSM.HourlyKillsHealsHRdn = 0
t = cache.DNSM.HourlyKillsMAP
t.H = save.MapMonstersList[0].ActorEvents_1._MonsterHPtot
t = cache.DNSM.HourlyKillsMAP
t.D = DamageDealed(&quot;Max&quot;)
    * (
        DamageDealed(&quot;Mastery&quot;)
        + (1 - DamageDealed(&quot;Mastery&quot;)) / 2
    )
    * (
        1
        + (CritDamage() - 1)
        * (CritChance() / 100)
    )
    * (ArbitraryCode(&quot;HitChancePCT&quot;) / 100)
    * max(afkAttackBonses(&quot;D&quot;, 0), 1)
t = cache.DNSM.HourlyKillsMAP
t.N = save.MonstersOnScreen[floor(save.CurrentMap)]
t = cache.DNSM.HourlyKillsMAP
t.d = CustomLists.MapDetails[floor(save.CurrentMap)][1][1]
cache.DNSM.HourlyKillsMAP.R = save.MonsterDefinitionsGET[save.MapMonstersList[0].ActorEvents_1._MonsterType].RespawnTime
t = cache.DNSM.HourlyKillsMAP
t.K = min(max(afkAttackBonses(&quot;K&quot;, 0), 1), 2.2)
t = cache.DNSM.HourlyKillsMAP
t.m = PlayerSpeedBonus()
t = cache.DNSM.HourlyKillsMAP
t.r = ActionWaitTime(&quot;AFK&quot;)
t = cache.DNSM.HourlyKillsMAP
t.A = ArbitraryCode(&quot;HitChancePCT&quot;)
t = cache.DNSM
t.HourlyKillsMAPoutput = CalcAwayKills(
    cache.DNSM.HourlyKillsMAP, &quot;Killing&quot;
)
return floor(3600 * cache.DNSM.HourlyKillsMAPoutput[0])
</pre>

</details>

### `SurvivabilityPCT`

- **Removed** `Engine.engine t =`
- **Retuned** `i.gameAttributes.DummyMap  ->  save.DummyMap`

<details><summary>the whole rule</summary>

<pre>
… 54 unchanged lines
    i = CustomLists.MapDetails[floor(save.CurrentMap)][1][2]
t.r = i
for temp in range(floor(save.FoodSlotsOwned)):
    <s>i = Engine.engine</s>
    t = save.ItemDefinitionsGET
    <i>save.DummyMap</i> = t[str(save.EquipmentOrder[2][temp])]
    if save.DummyMap.Trigger &gt; 0:
        s = cache.DNSM
        s.HourlyKillsHealsHRdn = cache.DNSM.HourlyKillsHealsHRdn + save.DummyMap.Amount
… 33 unchanged lines
</pre>

</details>
