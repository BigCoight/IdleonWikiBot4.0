# SkillStats

1.26 → 1.27. *1 changed.*

### `MiningEfficiency`

- **Added** Summoning("EventShopOwned", 68, 0), as a multiplier, floored at 1, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* max(1, 1 + Summoning("EventShopOwned", 68, 0))`

<details><summary>the whole rule</summary>

<pre>
… 9 unchanged lines
cache.DNSM.SkillStatsDN += TotalStats(&quot;Mining_Power&quot;)
cache.DNSM.TotStatSkMAP[e] = 12 + (pow(cache.DNSM.SkillStatsDN, 1.3) + (pow(TotalStats(&quot;STR&quot;) + 1, 0.6) * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100) + (StampBonus(&quot;BaseMinEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;) + Stuff2(&quot;ResFund_BonTOT&quot;, 0, 0))))
    * (1 + save.Lv0[1] / 200)
    <b>* max(1, 1 + Summoning(&quot;EventShopOwned&quot;, 68, 0))</b>
    * (
        1
        + (
… 58 unchanged lines
</pre>

</details>
