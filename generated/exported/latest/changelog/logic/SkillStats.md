# SkillStats

1.22 → 1.23. *10 changed.*

### `CatchingEXPmulti`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return i = i,</s>cache.DNSM.TotStatSkMAP[e] <b>=</b> max(0.1, SkillStats(&quot;AllSkillxpMULTI&quot;) * (1 + (Talent(1, 265 = FOCUSED SOUL) + (Talent(1, 297 = BUG ENTHUSIAST) + (CardBonus(40 = +{% Catching EXP) + (StampBonus(&quot;CatchExp&quot;) + Talent(1, 75 = HAPPY DUDE) + (ArcadeBonus(9 = +{% Catching EXP gain) + (AchieveStatus(107 = Threadin&#x27; the Needle) + (25 * RiftStuff(&quot;RiftSkillBonus,5&quot;, 0) + (Summoning(&quot;VotingBonusz&quot;, 10, 0) + Summoning(&quot;VaultUpgBonus&quot;, 29, 0))))))))) / 100 + (SkillStats(&quot;AllSkillxpz&quot;) + cache.DNSM.CalcTalentMAP[42][5]) / 100))
<i>return</i> cache.DNSM.TotStatSkMAP[e]<s>= i, cache.DNSM.TotStatSkMAP[e]</s>
</pre>

</details>

### `CatchingEfficiency`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatSkMAP[e]</i> = (pow(cache.DNSM.SkillStatsDN, 1.3) + <b>(</b>pow(TotalStats(&quot;AGI&quot;) * (1 + Talent(1, 296 = BRIAR PATCH RUNNER) / 100), 0.6) * (1 + Talent(1, 367 = SKILL AMBIDEXTERITY) / 100) + <b>(</b>StampBonus(&quot;BaseCatchEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;))<b>))</b>
    * (1 + save.Lv0[6] / 200)
    * (
        1
… 43 unchanged lines
    )
    * SkillStats(&quot;AllEfficiencies&quot;)
    * (1 + Talent(1, 263 = ELUSIVE EFFICIENCY) / 100)
<i>return</i> cache.DNSM.TotStatSkMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatSkMAP[e]</s>
<s>)</s>
</pre>

</details>

### `CatchingMinigame`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatSkMAP[e]</i> = 1 + (cache.DNSM.StarSigns.Minigame + prayersReal(10, 0)) / 100
<i>return</i> cache.DNSM.TotStatSkMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatSkMAP[e]</s>
<s>)</s>
</pre>

</details>

### `CatchingMultiOre`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.SkillageDN</i> = StampBonus(&quot;DoubleCatch&quot;) + 100
    * (pow(cache.DNSM.SkillStatsDN, 0.5) / (4 * pow(cache.DNSM.SkillStatsDN, 0.5) + 50) + 0.15 * save.Lv0[6] / (save.Lv0[6] + 40)) + (cache.DNSM.AlchBubbles.CatchingACTIVE + cache.DNSM.StarSigns.MultiBug)
<i>return</i> if cache.DNSM.AlchBubbles.CatchingACTIVE &lt; 20
    then min(
        100
        + Holes(&quot;CosmoBonusQTY&quot;, 2, 2),
        cache.DNSM.SkillageDN
    )
    else min(
        300
        + Holes(&quot;CosmoBonusQTY&quot;, 2, 2),
        cache.DNSM.SkillageDN
    )
<s>)</s>
</pre>

</details>

### `CatchingOreValue`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>t = save.MonsterDefinitionsGET
<s>,</s>
    <s>r = save.AFKtarget,</s>if &quot;CATCHING&quot; == t[<i>save.AFKtarget</i>].AFKtype<i>:</i>
    t = cache.DNSM.TotStatSkMAP
    <s>,</s>i = SkillStats(&quot;CatchingEfficiency&quot;)
    <i>t[e]</i> = floor(max(pow(i / (10 * save.MonsterDefinitionsGET[<i>save.AFKtarget</i>].Defence), 0.25 + ArbitraryCode(&quot;CatchProwess&quot;)), 1))
    <i>return</i> cache.DNSM.TotStatSkMAP[e]
else<b>:</b>
    <b>return</b> 1<s>)</s>
</pre>

</details>

### `CatchingSpeed`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>t = save.ItemDefinitionsGET
<i>if t[</i>str(save.EquipmentOrder[1][3])<s>,</s>
    <s>if t[r</s>].Speed &lt; 3<i>:</i>
    t = cache.DNSM.TotStatSkMAP
    <i>i</i> = <b>max(</b>
        <b>5.7</b>
        <b>+ pow(</b>
            <b>4</b>
            <b>-</b> save.ItemDefinitionsGET<i>[</i>str(save.EquipmentOrder[1][3])<s>, i = max(5.7 + pow(4 - s[r</s>].Speed, 2.2<s>) - (0.9 * pow(save.Lv0[6], 0.5) / (pow(save.Lv0[6], 0.5) + 250) + 0.6 * save.Lv0[6] / (save.Lv0[6] + 40)), 0.57) * (2 / (1 + (TotalFoodBonuses(&quot;CatchingSpeedBoosts&quot;) + (CardBonus(75 = +{% Catching Speed) + (Talent(1, 637 = ACTION FRENZY) + (min(5, 5 * AchieveStatus(113 = Fruit Salad)) + (EtcBonus(&quot;61&quot; = % ALL SKILL SPEED) + round(MainframeBonus(112) / 20)))))) / 100))) else (t = cache.DNSM.TotStatSkMAP, s = save.ItemDefinitionsGET, r = str(save.EquipmentOrder[1][3]), i = max(5.7 - (0.2 * pow(s[r].Speed, 1.3) + (0.9 * pow(save.Lv0[6], 0.5) / (pow(save.Lv0[6], 0.5) + 250) + 0.6 * save.Lv0[6] / (save.Lv0[6] + 40))), 0.57) * (2 / (1 + (TotalFoodBonuses(&quot;CatchingSpeedBoosts&quot;) + (CardBonus(75 = +{% Catching Speed) + (Talent(1, 637 = ACTION FRENZY) + (EtcBonus(&quot;61&quot; = % ALL SKILL SPEED) + round(MainframeBonus(112) / 20))))) / 100))), t[e] = i,</s>
    <s>cache.DNSM.TotStatSkMAP[e]</s>
        )
        <b>- (</b>
            <b>0.9</b>
            <b>* pow(save.Lv0[6], 0.5)</b>
            <b>/ (pow(save.Lv0[6], 0.5) + 250) + 0.6</b>
            <b>* save.Lv0[6]</b>
            <b>/ (save.Lv0[6] + 40)</b>
        <b>), 0.57</b>
    <b>)</b>
        <b>* (</b>
            <b>2</b>
            <b>/ (</b>
                <b>1</b>
                <b>+ (</b>
                    <b>TotalFoodBonuses(&quot;CatchingSpeedBoosts&quot;)</b>
                    <b>+ CardBonus(75 = +{% Catching Speed)</b>
                    <b>+ Talent(1, 637 = ACTION FRENZY)</b>
                    <b>+ min(5, 5 * AchieveStatus(113 = Fruit Salad))</b>
                    <b>+ EtcBonus(&quot;61&quot; = % ALL SKILL SPEED)</b>
                    <b>+ round(MainframeBonus(112) / 20)</b>
                <b>) / 100</b>
            <b>)</b>
        <b>)</b>
<b>else:</b>
    <b>t = cache.DNSM.TotStatSkMAP</b>
    <b>i = max(</b>
        <b>5.7</b>
        <b>- (</b>
            <b>0.2 * pow(</b>
                <b>save.ItemDefinitionsGET[str(save.EquipmentOrder[1][3])].Speed, 1.3</b>
            <b>)</b>
            <b>+ 0.9 * pow(save.Lv0[6], 0.5) / (pow(save.Lv0[6], 0.5) + 250)</b>
            <b>+ 0.6 * save.Lv0[6] / (save.Lv0[6] + 40)</b>
        <b>), 0.57</b>
    <b>)</b>
        <b>* (</b>
            <b>2</b>
            <b>/ (</b>
                <b>1</b>
                <b>+ (</b>
                    <b>TotalFoodBonuses(&quot;CatchingSpeedBoosts&quot;)</b>
                    <b>+ CardBonus(75 = +{% Catching Speed)</b>
                    <b>+ Talent(1, 637 = ACTION FRENZY)</b>
                    <b>+ EtcBonus(&quot;61&quot; = % ALL SKILL SPEED)</b>
                    <b>+ round(MainframeBonus(112) / 20)</b>
                <b>) / 100</b>
            <b>)</b>
        <b>)</b>
<b>t[e] = i</b>
<b>return cache.DNSM.TotStatSkMAP[e]</b>
</pre>

</details>

### `ChoppinEfficiency`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<b>if</b> &quot;Blank&quot; != save.EquipmentOrder[1][1]<i>:</i>
    t = save.EquipmentMap[1][1]
    <s>,</s>if &quot;Weapon_Power&quot; in <i>save.EquipmentMap[1][1]:</i>
        t = cache.DNSM
        <s>,</s>i = cache.DNSM.SkillStatsDN
        <i>i +</i>= save.ItemDefinitionsGET<i>[</i>str(save.EquipmentOrder[1][1])<s>, i += s[r</s>].Weapon_Power + save.EquipmentMap[1][1].Weapon_Power
    <s>)</s>else<b>:</b>
        t = cache.DNSM
        <s>,</s>i = cache.DNSM.SkillStatsDN
        <i>i +</i>= save.ItemDefinitionsGET<i>[</i>str(save.EquipmentOrder[1][1])<s>, i += s[r</s>].Weapon_Power
    <s>,</s>t.SkillStatsDN = i
<i>t = cache.DNSM</i>
<i>t.SkillStatsDN</i> = cache.DNSM.SkillStatsDN
    * (1 + cache.DNSM.AlchBubbles.ToolM / 100) + 4
<b>t = cache.DNSM</b>
<b>t.SkillStatsDN =</b> cache.DNSM.SkillStatsDN + <s>=</s>TotalStats(&quot;Choppin_Power&quot;)
<b>t = cache.DNSM</b>
<b>t.SkillStatsDN = cache.DNSM.SkillStatsDN</b>
cache.DNSM.TotStatSkMAP[e] = 8 + (pow(cache.DNSM.SkillStatsDN, 1.3) + (pow((TotalStats(&quot;WIS&quot;) + 2) * (1 + Talent(1, 462 = DEFORESTING ALL DOUBT) / 100) * (1 + Talent(1, 532 = SKILL WIZ) / 100), 0.6) + (StampBonus(&quot;BaseChopEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;))))
    * (1 + save.Lv0[3] / 200)
    * (
… 48 unchanged lines
</pre>

</details>

### `FishingEfficiency`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<b>if</b> &quot;Blank&quot; != save.EquipmentOrder[1][2]<i>:</i>
    t = save.EquipmentMap[1][2]
    <s>,</s>if &quot;Weapon_Power&quot; in <i>save.EquipmentMap[1][2]:</i>
        t = cache.DNSM
        <s>,</s>i = cache.DNSM.SkillStatsDN
        <i>i +</i>= save.ItemDefinitionsGET<i>[</i>str(save.EquipmentOrder[1][2])<s>, i += s[r</s>].Weapon_Power + save.EquipmentMap[1][2].Weapon_Power
    <s>)</s>else<b>:</b>
        t = cache.DNSM
        <s>,</s>i = cache.DNSM.SkillStatsDN
        <i>i +</i>= save.ItemDefinitionsGET<i>[</i>str(save.EquipmentOrder[1][2])<s>, i += s[r</s>].Weapon_Power
    <s>,</s>t.SkillStatsDN = i
<i>t = cache.DNSM</i>
<i>t.SkillStatsDN</i> = cache.DNSM.SkillStatsDN
    * (1 + cache.DNSM.AlchBubbles.ToolW / 100) + (3 + FishingToolkit(&quot;POW&quot;))
<b>t = cache.DNSM</b>
<b>t.SkillStatsDN =</b> cache.DNSM.SkillStatsDN + <s>=</s>(
    TotalStats(&quot;Fishing_Power&quot;)
    + min(
        save.FamilyValuesMap.MinigameHiscores[1],
        Talent(2, 116 = BOBBIN&#x27; BOBBERS)
    )
)
<b>t = cache.DNSM</b>
<b>t.SkillStatsDN = cache.DNSM.SkillStatsDN</b>
cache.DNSM.TotStatSkMAP[e] = (pow(cache.DNSM.SkillStatsDN, 1.3) + (pow(TotalStats(&quot;STR&quot;), 0.6) * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100) + (StampBonus(&quot;BaseFishEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;))))
    * (1 + save.Lv0[4] / 200)
    * (
… 38 unchanged lines
</pre>

</details>

### `SmithingEXPmulti`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return i = i,</s>cache.DNSM.TotStatSkMAP[e] <b>=</b> max(0.1, (1 + (Talent(1, 265 = FOCUSED SOUL) + (StampBonus(&quot;SmithExp&quot;) + (Talent(1, 75 = HAPPY DUDE) + 25 * RiftStuff(&quot;RiftSkillBonus,1&quot;, 0)))) / 100) * (1 + (4 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;ForgeA&quot;) + 7 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;ForgeB&quot;)) / 100) * (1 + cache.DNSM.BoxRewards.SmithExp / 100) + (SkillStats(&quot;AllSkillxpz&quot;) + cache.DNSM.CalcTalentMAP[42][1]) / 100)
<i>return</i> cache.DNSM.TotStatSkMAP[e]<s>= i, cache.DNSM.TotStatSkMAP[e]</s>
</pre>

</details>

### `SmithingSpecCraftPCT`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return</s>cache.DNSM.TotStatSkMAP[e] = Talent(1, 283 = GODLY CREATION)
<i>return</i> cache.DNSM.TotStatSkMAP[e]
</pre>

</details>
