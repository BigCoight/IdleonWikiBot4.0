# SkillStats

1.25 → 1.26. *5 changed.*

### `AllSkillxpMULTI`

- **Added** CardSetBonuses 0 ({% EXP if below Lv 50, "13"), as a percentage bonus
  <br>`* (1 + CardSetBonuses(0 ={% EXP if below Lv 50, "13") / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + Summoning2(&quot;MeritocBonusz&quot;, 10, 0) / 100)
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 20, 0) / 100)
    * (1 + Companions(32 = Whale))
    <b>* (1 + CardSetBonuses(0 = {% EXP if below Lv 50, &quot;13&quot;) / 100)</b>
</pre>

</details>

### `MiningEXPmulti`

- **Added** EtcBonus "109" (% MINING XP MULTI), as a percentage bonus, in `t[e]`
  <br>`* (1 + EtcBonus("109" =% MINING XP MULTI) / 100)`
- **Added** Stuff2("ResFund_BonTOT", 0, 6), as a percentage bonus, in `t[e]`; `Stuff2.ResFund_BonTOT` is new in this patch: `if cache.DNSM.ResFund_TOT is not set or t == -1: cache.DNSM.ResFund_TOT = [] temp = [] cache.DNSM.ResFund_TOTcomp = temp cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) for r in range(5): cache.DNSM.ResFund_TOT.push([]) cache.DNSM.ResFnd_DN = r s = 0 while s < len(CustomLists.ResourceFundInfo[floor(cache.DNSM.ResFnd_DN)]): s += 1 cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)].push(0) for r in range(5): cache.DNSM.ResFnd_DN = r for index in range(len(save.ResFund[floor(cache.DNSM.ResFnd_DN)])): if save.ResFund[floor(cache.DNSM.ResFnd_DN)][index] == 1: cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)][floor(CustomLists.ResourceFund[floor(cache.DNSM.ResFnd_DN)][index][3])] += Stuff2("ResFund_Bonuses", cache.DNSM.ResFnd_DN, index) cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] = round(cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] + 1) return if t == -1 then 0 else cache.DNSM.ResFund_TOT[floor(t)][floor(i)]`
  <br>`* (1 + Stuff2("ResFund_BonTOT", 0, 6) / 100)`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore2"), as a multiplier, 0.8 per unit, in `t[e]`
  <br>`* (1 + 0.8 * RunCodeOfTypeXforThingY("CardLv", "Ore2"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore5"), as a multiplier, 1.5 per unit, in `t[e]`
  <br>`* (1 + 1.5 * RunCodeOfTypeXforThingY("CardLv", "Ore5"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore8"), as a multiplier, 2.5 per unit, in `t[e]`
  <br>`* (1 + 2.5 * RunCodeOfTypeXforThingY("CardLv", "Ore8"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore10"), as a multiplier, 3 per unit, in `t[e]`
  <br>`* (1 + 3 * RunCodeOfTypeXforThingY("CardLv", "Ore10"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore12"), as a multiplier, 5 per unit, in `t[e]`
  <br>`* (1 + 5 * RunCodeOfTypeXforThingY("CardLv", "Ore12"))`
- **Added** ArcadeBonus 74 (}x Mining EXP Gain), as a percentage bonus, in `t[e]`
  <br>`* (1 + ArcadeBonus(74 =}x Mining EXP Gain) / 100)`
- **Added** OreMunch("UpgBonus", 0, 0), as a percentage bonus, in `t[e]`; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 0, 0) / 100)`
- **Added** OreMunch("UpgBonus", 2, 0), as a percentage bonus, in `t[e]`
  <br>`* (1 + OreMunch("UpgBonus", 2, 0) / 100)`
- **Added** OreMunch("UpgBonus", 4, 0), as a percentage bonus, in `t[e]`
  <br>`* (1 + OreMunch("UpgBonus", 4, 0) / 100)`
- **Added** DailyGifts("BonusQtyTOTAL", 0, 1), as a percentage bonus, in `t[e]`; `DailyGifts.BonusQtyTOTAL` is new in this patch: `return save.DailyGifts[0][floor(4 * t + i)] + DailyGifts("BonusQtyBase", t, i)`
  <br>`* (1 + DailyGifts("BonusQtyTOTAL", 0, 1) / 100)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
if save.Lv0[1] &lt; save.Lv0[4]:
    t = cache.DNSM
    i = cache.DNSM.SkillageDN + 2
        * cache.DNSM.AlchBubbles.MinFishEXP
else:
    t = cache.DNSM
    i = cache.DNSM.SkillageDN + cache.DNSM.AlchBubbles.MinFishEXP
t.SkillageDN = i
t = cache.DNSM.TotStatSkMAP
t[e] = max(0.1, SkillStats(&quot;AllSkillxpMULTI&quot;) <b>* (1 + EtcBonus(&quot;109&quot; = % MINING XP MULTI) / 100) * (1 + Stuff2(&quot;ResFund_BonTOT&quot;, 0, 6) / 100) * (1 + 0.8 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore2&quot;)) * (1 + 1.5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore5&quot;)) * (1 + 2.5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore8&quot;)) * (1 + 3 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore10&quot;)) * (1 + 5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore12&quot;)) * (1 + ArcadeBonus(74 = }x Mining EXP Gain) / 100) * (1 + OreMunch(&quot;UpgBonus&quot;, 0, 0) / 100) * (1 + OreMunch(&quot;UpgBonus&quot;, 2, 0) / 100) * (1 + OreMunch(&quot;UpgBonus&quot;, 4, 0) / 100) * (1 + DailyGifts(&quot;BonusQtyTOTAL&quot;, 0, 1) / 100)</b>) * (1 + (Talent(1, 104 = TEMPESTUOUS EMOTIONS) + (StampBonus(&quot;MinExp&quot;) + (CardBonus(25 = +{% Mining EXP) + (cache.DNSM.SkillageDN + (Talent(1, 75 = HAPPY DUDE) + ArcadeBonus(3 = +{% Mining EXP gain)) + (AchieveStatus(27 = Minecart Maniac) + (EtcBonus(&quot;55&quot; = % MINING XP GAIN) + (25 * RiftStuff(&quot;RiftSkillBonus,0&quot;, 0) + Summoning(&quot;VotingBonusz&quot;, 7, 0)))))))) / 100 + (SkillStats(&quot;AllSkillxpz&quot;) + cache.DNSM.CalcTalentMAP[42][0]) / 100))
return cache.DNSM.TotStatSkMAP[e]
</pre>

</details>

### `MiningEfficiency`

- **Added** Stuff2("ResFund_BonTOT", 0, 0), additive, in `cache.DNSM.TotStatSkMAP[e]`; `Stuff2.ResFund_BonTOT` is new in this patch: `if cache.DNSM.ResFund_TOT is not set or t == -1: cache.DNSM.ResFund_TOT = [] temp = [] cache.DNSM.ResFund_TOTcomp = temp cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) for r in range(5): cache.DNSM.ResFund_TOT.push([]) cache.DNSM.ResFnd_DN = r s = 0 while s < len(CustomLists.ResourceFundInfo[floor(cache.DNSM.ResFnd_DN)]): s += 1 cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)].push(0) for r in range(5): cache.DNSM.ResFnd_DN = r for index in range(len(save.ResFund[floor(cache.DNSM.ResFnd_DN)])): if save.ResFund[floor(cache.DNSM.ResFnd_DN)][index] == 1: cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)][floor(CustomLists.ResourceFund[floor(cache.DNSM.ResFnd_DN)][index][3])] += Stuff2("ResFund_Bonuses", cache.DNSM.ResFnd_DN, index) cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] = round(cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] + 1) return if t == -1 then 0 else cache.DNSM.ResFund_TOT[floor(t)][floor(i)]`
  <br>`+ Stuff2("ResFund_BonTOT", 0, 0)`
- **Added** Stuff2("ResFund_BonTOT", 0, 1), additive, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`+ Stuff2("ResFund_BonTOT", 0, 1)`
- **Added** Stuff2("ResFund_BonTOT", 0, 2), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + Stuff2("ResFund_BonTOT", 0, 2) / 100)`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore1"), as a multiplier, 0.25 per unit, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + 0.25 * RunCodeOfTypeXforThingY("CardLv", "Ore1"))`
- **Added** EtcBonus "110" (% MINING EFF MULTI), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + EtcBonus("110" =% MINING EFF MULTI) / 100)`
- **Added** EtcBonus "112" (% EXTRA MINING EFF), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + EtcBonus("112" =% EXTRA MINING EFF) / 100)`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore3"), as a multiplier, 0.5 per unit, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + 0.5 * RunCodeOfTypeXforThingY("CardLv", "Ore3"))`
- **Added** ArcadeBonus 75 (}x Mining Efficiency), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + ArcadeBonus(75 =}x Mining Efficiency) / 100)`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore6"), as a multiplier, 0.75 per unit, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + 0.75 * RunCodeOfTypeXforThingY("CardLv", "Ore6"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore7"), as a multiplier, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + RunCodeOfTypeXforThingY("CardLv", "Ore7"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore11"), as a multiplier, 1.5 per unit, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + 1.5 * RunCodeOfTypeXforThingY("CardLv", "Ore11"))`
- **Added** RunCodeOfTypeXforThingY("CardLv", "Ore13"), as a multiplier, 2 per unit, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + 2 * RunCodeOfTypeXforThingY("CardLv", "Ore13"))`
- **Added** OreMunch("UpgBonus", 1, 0), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 1, 0) / 100)`
- **Added** OreMunch("UpgBonus", 3, 0), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + OreMunch("UpgBonus", 3, 0) / 100)`
- **Added** DailyGifts("BonusQtyTOTAL", 0, 0), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`; `DailyGifts.BonusQtyTOTAL` is new in this patch: `return save.DailyGifts[0][floor(4 * t + i)] + DailyGifts("BonusQtyBase", t, i)`
  <br>`* (1 + DailyGifts("BonusQtyTOTAL", 0, 0) / 100)`
- **Added** OreMunch("UpgBonus", 5, 0), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + OreMunch("UpgBonus", 5, 0) / 100)`
- **Added** OreMunch("UpgBonus", 6, 0), as a percentage bonus, in `cache.DNSM.TotStatSkMAP[e]`
  <br>`* (1 + OreMunch("UpgBonus", 6, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 7 unchanged lines
    * (1 + cache.DNSM.AlchBubbles.ToolW / 100)
cache.DNSM.SkillStatsDN += 4
cache.DNSM.SkillStatsDN += TotalStats(&quot;Mining_Power&quot;)
cache.DNSM.TotStatSkMAP[e] = 12 + (pow(cache.DNSM.SkillStatsDN, 1.3) + (pow(TotalStats(&quot;STR&quot;) + 1, 0.6) * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100) + (StampBonus(&quot;BaseMinEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;) <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 0, 0</b>)))<b>)</b>
    * (1 + save.Lv0[1] / 200)
    * (
        1
… 16 unchanged lines
            + 10 * RiftStuff(&quot;RiftSkillBonus,0&quot;, 1)
            + Summoning(&quot;VotingBonusz&quot;, 7, 0)
            + GetSetBonus(&quot;COPPER_SET&quot;, &quot;Bonus&quot;, 0, 0)
            <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 0, 1)</b>
        ) / 100
    )
    * (
… 6 unchanged lines
        ) / 100
    )
    * (1 + cache.DNSM.SkillStatsDN / 100)
    <b>* (1 + Stuff2(&quot;ResFund_BonTOT&quot;, 0, 2) / 100)</b>
    <b>* (1 + 0.25 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore1&quot;))</b>
    <b>* (1 + EtcBonus(&quot;110&quot; = % MINING EFF MULTI) / 100)</b>
    <b>* (1 + EtcBonus(&quot;112&quot; = % EXTRA MINING EFF) / 100)</b>
    <b>* (1 + 0.5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore3&quot;))</b>
    <b>* (1 + ArcadeBonus(75 = }x Mining Efficiency) / 100)</b>
    <b>* (1 + 0.75 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore6&quot;))</b>
    <b>* (1 + RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore7&quot;))</b>
    <b>* (1 + 1.5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore11&quot;))</b>
    <b>* (1 + 2 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore13&quot;))</b>
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 1, 0) / 100)</b>
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 3, 0) / 100)</b>
    <b>* (1 + DailyGifts(&quot;BonusQtyTOTAL&quot;, 0, 0) / 100)</b>
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 5, 0) / 100)</b>
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 6, 0) / 100)</b>
    * cache.DNSM.ExtraMinEff
    * (1 + cache.DNSM.AlchBubbles.MinEff / 100)
    * (
… 9 unchanged lines
</pre>

</details>

### `MiningMultiOre`

- **Added** a branch for `str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" ")`: `t = cache.DNSM.TotStatSkMAP; i = min(500, 5 * RunCodeOfTypeXforThingY("CardLv", "Ore4") + (7 * RunCodeOfTypeXforThingY("CardLv", "Ore9") + 18 * RunCodeOfTypeXforThingY("CardLv", "Ore14")))`, in the fallback
  <br>`t = cache.DNSM.TotStatSkMAP; i = min(500, 5 * RunCodeOfTypeXforThingY("CardLv", "Ore4") + (7 * RunCodeOfTypeXforThingY("CardLv", "Ore9") + 18 * RunCodeOfTypeXforThingY("CardLv", "Ore14")))`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
if &quot;Tutorial&quot; in getCurrentSceneName():
    return 100
else:
    t = cache.DNSM
    i = StampBonus(&quot;DoubleMin&quot;) + 100
        * (pow(cache.DNSM.SkillStatsDN, 0.5) / (10 * pow(cache.DNSM.SkillStatsDN, 0.5) + 50) + (0.1 * save.Lv0[1] / (save.Lv0[1] + 40) + Talent(1, 102 = MOTHERLODE MINER) / 100)) + (cache.DNSM.AlchBubbles.MiningACTIVE + cache.DNSM.StarSigns.MultiOre)
    t.SkillageDN = i
    if <b>str(save.CurrentMap) in &quot;3 25 33 34 35 44 45&quot;.split(&quot; &quot;):</b>
        <b>t = cache.DNSM.TotStatSkMAP</b>
        <b>i = min(</b>
            <b>500, 5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore4&quot;)</b>
            <b>+ 7 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore9&quot;)</b>
            <b>+ 18 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Ore14&quot;)</b>
        <b>)</b>
    <b>elif</b> cache.DNSM.AlchBubbles.MiningACTIVE &lt; 20:
        t = cache.DNSM.TotStatSkMAP
        i = min(
            100
            + Holes(&quot;CosmoBonusQTY&quot;, 2, 2),
            cache.DNSM.SkillageDN
        )
    else:
        t = cache.DNSM.TotStatSkMAP
        i = min(
            300
            + Holes(&quot;CosmoBonusQTY&quot;, 2, 2),
            cache.DNSM.SkillageDN
        )
    t[e] = i
    return cache.DNSM.TotStatSkMAP[e]
</pre>

</details>

### `MiningSpeed`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
<b>if str(save.CurrentMap) in &quot;3 25 33 34 35 44 45&quot;.split(&quot; &quot;):</b>
    <b>t = cache.DNSM.TotStatSkMAP</b>
    <b>i = max(</b>
        <b>(</b>
            <b>5.7</b>
            <b>- (</b>
                <b>0.2 * pow(</b>
                    <b>save.ItemDefinitionsGET[str(save.EquipmentOrder[1][0])].Speed, 1.3</b>
                <b>)</b>
                <b>+ 0.9 * pow(save.Lv0[1], 0.5) / (pow(save.Lv0[1], 0.5) + 250)</b>
                <b>+ 0.6 * save.Lv0[1] / (save.Lv0[1] + 40)</b>
            <b>)</b>
        <b>)</b>
        <b>/ (</b>
            <b>1</b>
            <b>+ (</b>
                <b>TotalFoodBonuses(&quot;MiningSpeedBoosts&quot;)</b>
                <b>+ CardBonus(34 = +{% Mining Speed)</b>
                <b>+ Talent(1, 637 = ACTION FRENZY)</b>
                <b>+ EtcBonus(&quot;61&quot; = % ALL SKILL SPEED)</b>
                <b>+ round(MainframeBonus(112) / 20)</b>
            <b>) / 100</b>
        <b>), 1.9949999999999999</b>
    <b>)</b>
<b>else:</b>
    t = save.ItemDefinitionsGET
    if t[str(save.EquipmentOrder[1][0])].Speed &lt; 3:
        t = cache.DNSM.TotStatSkMAP
… 52 unchanged lines
</pre>

</details>
