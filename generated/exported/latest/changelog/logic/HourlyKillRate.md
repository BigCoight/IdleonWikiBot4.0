# HourlyKillRate

1.25 → 1.26. *1 changed.*

### `Fighting`

- **Added** a cap of 5 on `CritDamage`, in `t.D`
  <br>`min(5, CritDamage)`
- **Added** a cap of 1 on `CritChance / 100`, in `t.D`
  <br>`min(1, CritChance / 100)`

<details><summary>the whole rule</summary>

<pre>
t.HourlyKillsMAP = i
cache.DNSM.HourlyKillsMAPoutput = []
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
        + (<b>min(5,</b> CritDamage(<b>)</b>) - 1)
        * <b>min</b>(<b>1,</b> CritChance() / 100)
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
