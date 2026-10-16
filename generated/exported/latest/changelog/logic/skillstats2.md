# skillstats2

1.22 → 1.23. *5 changed.*

### `CookingEfficiency`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatSkMAP[e]</i> = SkillStats(&quot;AllEfficiencies&quot;)
    * (
        1
        + (
            TalentCalc(146 = APOCALYPSE CHOW)
            + Talent(1, 85 = BRUTE EFFICIENCY)
            + EtcBonus(&quot;67&quot; = % COOKING EFFICNCY)
        ) / 100
    )
    * (
        250
        + pow(TotalStats(&quot;STR&quot;), 0.6) * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100)
        + (
            StampBonus(&quot;CookingEff&quot;)
            + EtcBonus(&quot;62&quot; = COOKING EFFICNCY)
            + 10 * RiftStuff(&quot;RiftSkillBonus,9&quot;, 1)
            + cache.DNSM.BoxRewards[&quot;19a&quot;]
        )
        + SkillStats(&quot;AllBaseSkillEff&quot;)
    <s>),</s>
    <s>cache.DNSM.TotStatSkMAP[e] = i,</s>
    <s>cache.DNSM.TotStatSkMAP[e]</s>
    )
<b>return cache.DNSM.TotStatSkMAP[e]</b>
</pre>

</details>

### `TrappingEfficiency`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
<i>cache.DNSM.TotStatSkMAP[e]</i> = (10 + (pow(cache.DNSM.SkillStatsDN, 1.3) + <b>(</b>pow(TotalStats(&quot;AGI&quot;) + 1, 0.6) * (1 + Talent(1, 367 = SKILL AMBIDEXTERITY) / 100) + <b>(</b>StampBonus(&quot;TrappingEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;<b>))</b>)) * (1 + save.Lv0[7] / 100) * (1 + cache.DNSM.CalcTalentMAP[43][6] / 100) * SkillStats(&quot;AllEfficiencies&quot;))
    * (
        1
        + (
… 19 unchanged lines
            + TrappingStuffs(&quot;TrapMGbonus&quot;, 1)
            + TrappingStuffs(&quot;TrapMGbonus&quot;, 6)
        ) / 100
    <s>),</s>
    <s>cache.DNSM.TotStatSkMAP[e] = i,</s>
    <s>cache.DNSM.TotStatSkMAP[e]</s>
    )
<b>return cache.DNSM.TotStatSkMAP[e]</b>
</pre>

</details>

### `WorshipChargeMax`

- **Removed** `i = GetBuffBonuses(475, 2) + (StampBonus("WorshipMax") + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10))`
- **Retuned** `i  ->  GetBuffBonuses(475, 2) + (StampBonus("WorshipMax") + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10))`

<details><summary>the whole rule</summary>

<pre>
return <b>floor</b>(<i>max(50, (CardBonus(52</i> = <b>+{% Max Charge) + cache.DNSM.BoxRewards[&quot;18b&quot;]) + ((</b>GetBuffBonuses(475, 2) + (StampBonus(&quot;WorshipMax&quot;) + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10))<s>,</s>
    <s>floor(max(50, (CardBonus(52 = +{% Max Charge</s>) <s>+ cache.DNSM.BoxRewards[&quot;18b&quot;]) + (i</s>+ round(save.ItemDefinitionsGET[str(save.EquipmentOrder[1][5])].lvReqToCraft) * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1))))<s>)</s>
</pre>

</details>

### `WorshipEfficiency`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatSkMAP[e]</i> = 10 + (pow(cache.DNSM.SkillStatsDN, 1.3) + <b>(</b>pow(TotalStats(&quot;WIS&quot;) + 1, 0.6) * (1 + Talent(1, 532 = SKILL WIZ) / 100) + <b>(</b>StampBonus(&quot;WorshipEff&quot;) + SkillStats(&quot;AllBaseSkillEff&quot;))<b>))</b>
    * (1 + save.Lv0[9] / 200)
    * (
        1
        + (
            10 * Talent(1, 445 = SMART EFFICIENCY) * RiftStuff(&quot;RiftSkillBonus,8&quot;, 1)
            + cache.DNSM.BoxRewards[&quot;18a&quot;]
            + cache.DNSM.CalcTalentMAP[43][8]
            + cache.DNSM.StarSigns.WorshEff
        ) / 100
    )
    * SkillStats(&quot;AllEfficiencies&quot;)
    * (
        1
        + Talent(1, 476 = SOOOULS)
        * (
            AtomCollider(&quot;AtomBonuses&quot;, 1, 0)
            + getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Soul1)
        ) / 100
    <s>),</s>
    <s>cache.DNSM.TotStatSkMAP[e] = i,</s>
    <s>cache.DNSM.TotStatSkMAP[e]</s>
    )
<b>return cache.DNSM.TotStatSkMAP[e]</b>
</pre>

</details>

### `WorshipSpeed`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>t = save.ItemDefinitionsGET
<i>if t[</i>str(save.EquipmentOrder[1][5])<s>,</s>
    <s>if t[r</s>].Speed &lt; 3<i>:</i>
    t = cache.DNSM.TotStatSkMAP
    <s>, s = save.ItemDefinitionsGET, r = str(save.EquipmentOrder[1][5]),</s>i = 6
        / max(
            5.7
            + pow(
                4
                - <i>save.ItemDefinitionsGET</i>[<s>r].Speed, 2.2) - (0.9 * pow(save.Lv0[9], 0.5) / (pow(save.Lv0[9], 0.5) + 250) + 0.6 * save.Lv0[9] / (save.Lv0[9] + 40)), 0.57) * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1) * (1 + (CardBonus(54 = +{% Charge Rate) + StampBonus(&quot;WorshipCharge&quot;)) / 100) * max(Talent(1, 478 = NEARBY OUTLET), 1)) else (t = cache.DNSM.TotStatSkMAP, s = save.ItemDefinitionsGET, r =</s>str(save.EquipmentOrder[1][5])<s>, i = 6 / max(5.7 - (0.2 * pow(s[r</s>].Speed, <i>2.2</i>
            )
            <b>- (</b>
                <b>0.9</b>
                <b>* pow(save.Lv0[9], 0.5)</b>
                <b>/ (pow(save.Lv0[9], 0.5) + 250) + 0.6</b>
                <b>* save.Lv0[9]</b>
                <b>/ (save.Lv0[9] + 40)</b>
            <b>), 0.57</b>
        <b>)</b>
        <b>* max(cache.DNSM.AlchBubbles.worshipACTIVE, 1)</b>
        <b>* (</b>
            <b>1</b>
            <b>+ (</b>
                <b>CardBonus(54 = +{% Charge Rate)</b>
                <b>+ StampBonus(&quot;WorshipCharge&quot;)</b>
            <b>) / 100</b>
        <b>)</b>
        <b>* max(Talent(1, 478 = NEARBY OUTLET), 1)</b>
<b>else:</b>
    <b>t = cache.DNSM.TotStatSkMAP</b>
    <b>i = 6</b>
        <b>/ max(</b>
            <b>5.7</b>
            <b>- (</b>
                <b>0.2 * pow(</b>
                    <b>save.ItemDefinitionsGET[str(save.EquipmentOrder[1][5])].Speed, 1.3</b>
                <b>)</b>
                <b>+ 0.9 * pow(save.Lv0[9], 0.5) / (pow(save.Lv0[9], 0.5) + 250)</b>
                <b>+ 0.6 * save.Lv0[9] / (save.Lv0[9] + 40)</b>
            <b>), 0.57</b>
        <b>)</b>
        <b>* max(cache.DNSM.AlchBubbles.worshipACTIVE, 1)</b>
        <b>* (</b>
            <b>1</b>
            <b>+ (</b>
                <b>CardBonus(54 = +{% Charge Rate)</b>
                <b>+ StampBonus(&quot;WorshipCharge&quot;)</b>
            <b>) / 100</b>
        <b>)</b>
        <b>* max(Talent(1, 478 = NEARBY OUTLET), 1)</b>
<b>t[e] = i</b>
<b>return cache.DNSM.TotStatSkMAP[e]</b>
</pre>

</details>
