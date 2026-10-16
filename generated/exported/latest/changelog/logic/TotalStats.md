# TotalStats

1.22 → 1.23. *15 changed.*

### `AGI`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if Dungon() != -1<i>:</i>
    i = floor(cache.DNSM.TotalStatsDN)
else<i>:</i>
    i = floor(
        cache.DNSM.AlchBubbles.TotalAGI
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)<s>) + (1 + (Talent(1, 368 = ADAPTATION REVELATION) + EtcBonus(&quot;25&quot; = % AGI) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 1, 0)) + (cache.DNSM.StarSigns.pctAGI + cache.DNSM.AlchBubbles.A9))) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 11 = QUICKNESS BOOTS) + getbonus2(1, 52, -1) + (StampBonus(&quot;BaseAGI&quot;) + EtcBonus(&quot;52&quot; = AGI))) + (Talent(1, 278 = SANIC SPEED) + Talent(1, 428 = UNREAL AGILITY) + save.OptionsListAccount[175] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)) + (cache.DNSM.FamBonusQTYs[38] + (cache.DNSM.StarSigns.AGI + cache.DNSM.BoxRewards[&quot;21b&quot;] + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(7 = +{ Base AGI) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 1, 0) + (Talent(2, 367 = SKILL AMBIDEXTERITY) + (cache.DNSM.AlchBubbles.A4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 7, -1) + (ArcadeBonus(20 = +{ Base AGI) + Summoning(&quot;OwlBonuses&quot;, 5, 0)))))))))))))), t[e] = i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
        )
        <b>+ (1 + (Talent(1, 368 = ADAPTATION REVELATION) + EtcBonus(&quot;25&quot; = % AGI) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 1, 0)) + (cache.DNSM.StarSigns.pctAGI + cache.DNSM.AlchBubbles.A9))) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 11 = QUICKNESS BOOTS) + getbonus2(1, 52, -1) + (StampBonus(&quot;BaseAGI&quot;) + EtcBonus(&quot;52&quot; = AGI))) + (Talent(1, 278 = SANIC SPEED) + Talent(1, 428 = UNREAL AGILITY) + save.OptionsListAccount[175] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)) + (cache.DNSM.FamBonusQTYs[38] + (cache.DNSM.StarSigns.AGI + cache.DNSM.BoxRewards[&quot;21b&quot;] + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(7 = +{ Base AGI) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 1, 0) + (Talent(2, 367 = SKILL AMBIDEXTERITY) + (cache.DNSM.AlchBubbles.A4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 7, -1) + (ArcadeBonus(20 = +{ Base AGI) + Summoning(&quot;OwlBonuses&quot;, 5, 0)))))))))))))</b>
    <b>)</b>
<b>cache.DNSM.TotStatMAP[e] = i</b>
<b>return cache.DNSM.TotStatMAP[e]</b>
</pre>

</details>

### `Accuracy`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = 2 + cache.DNSM.AlchVials.baseACC + (cache.DNSM.BoxRewards.acc + (CardBonus(23 = +{ Base accuracy) + EtcBonus(&quot;28&quot; = ACCURACY) + GoldFoodBonuses(&quot;BaseAcc&quot;)) + <b>(</b>StampBonus(&quot;BaseAcc&quot;) + Summoning(&quot;VaultUpgBonus&quot;, 4, 0))<b>)</b> + cache.DNSM.TotalStatsDN
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i, cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `Catching_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = cache.DNSM.TotalStatsDN + (ArbitraryCode(&quot;StatueBonusGiven9&quot;) + <b>(</b>cache.DNSM.AlchBubbles.A2 + cache.DNSM.AlchBubbles.A8)<i>)</i>
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `Choppin_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = cache.DNSM.TotalStatsDN + (ArbitraryCode(&quot;StatueBonusGiven6&quot;) + <b>(</b>cache.DNSM.AlchBubbles.M2 + cache.DNSM.AlchBubbles.M7)<i>)</i>
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `Defence`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if Dungon() != -1<i>:</i>
    i = cache.DNSM.TotalStatsDN + DungeonStat(&quot;DEF&quot;)
<i>elif</i> Summoning(&quot;GrimoireWraith&quot;, 0, 0) == 1<i>:</i>
    i = Summoning(&quot;Grimoire_DEF&quot;, 0, 0)
<i>elif</i> Windwalker(&quot;CompassTempest&quot;, 0, 0) == 1<i>:</i>
    i = Windwalker(&quot;Compass_DEF&quot;, 0, 0)
<i>elif</i> ArcaneType(&quot;TesseractArcanist&quot;, 0, 0) == 1<i>:</i>
    i = ArcaneType(&quot;Arcane_DEF&quot;, 0, 0)
else<i>:</i>
    i = floor(
        cache.DNSM.BoxRewards.def
        + CardBonus(26 = +{ Base Defence)
        + min(
            save.Lv0[0],
            cache.DNSM.AlchBubbles.DefPct<s>) + (StampBonus(&quot;BaseDef&quot;) + EtcBonus(&quot;50&quot; = BASE DEFENCE) + ArcadeBonus(1 = +{ Base Defence) + ArbitraryCode(&quot;StatueBonusGiven7&quot;)) + (cache.DNSM.TotalStatsDN * (1 + (cache.DNSM.AlchBubbles.DefPct + Summoning(&quot;VaultUpgBonus&quot;, 46, 0) + (CardBonus(15 = +{% Defence from Equipment) + Companions(21 = Poisonic Frog) + 3 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w6a2&quot;))) / 100) + (MealBonus(&quot;Def&quot;) + Talent(2, 122 = BRICKY SKIN)))) * (1 + (Shrine(1 = Isaccian Shrine) + GetBribeBonus(&quot;22&quot; = Firewalled Defence)) / 100) * max(0.05, 1 - (prayersReal(15, 1) + prayersReal(16, 1)) / 100) * (1 + (GoldFoodBonuses(&quot;Defence&quot;) + Talent(1, 9 = BUCKLERED UP) + (EtcBonus(&quot;7&quot; = % DEFENCE) + (cache.DNSM.StarSigns.DefPct + (GetBuffBonuses(124, 1) + (CardSetBonuses(0 = {% EXP if below Lv 50, &quot;4&quot;) + (FlurboShop(6 = Milkyway Candies|Talent) + (chipBonuses(&quot;def&quot;) + GetSetBonus(&quot;AMAROK_SET&quot;, &quot;Bonus&quot;, 0, 0)))))))) / 100) * (1 + (Divinity(&quot;Bonus_Minor&quot;, save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) + Summoning(&quot;VotingBonusz&quot;, 3, 0)) / 100) + (Summoning(&quot;RooBonuses&quot;, 1, 0) + Summoning(&quot;VaultUpgBonus&quot;, 5, 0))), t[e] = i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
        )
        <b>+ (</b>
            <b>StampBonus(&quot;BaseDef&quot;)</b>
            <b>+ EtcBonus(&quot;50&quot; = BASE DEFENCE)</b>
            <b>+ ArcadeBonus(1 = +{ Base Defence)</b>
            <b>+ ArbitraryCode(&quot;StatueBonusGiven7&quot;)</b>
        <b>)</b>
        <b>+ cache.DNSM.TotalStatsDN * (</b>
            <b>1</b>
            <b>+ (</b>
                <b>cache.DNSM.AlchBubbles.DefPct</b>
                <b>+ Summoning(&quot;VaultUpgBonus&quot;, 46, 0)</b>
                <b>+ CardBonus(15 = +{% Defence from Equipment)</b>
                <b>+ Companions(21 = Poisonic Frog)</b>
                <b>+ 3 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w6a2&quot;)</b>
            <b>) / 100</b>
        <b>)</b>
        <b>+ MealBonus(&quot;Def&quot;)</b>
        <b>+ Talent(2, 122 = BRICKY SKIN)</b>
    <b>)</b>
        <b>* (</b>
            <b>1</b>
            <b>+ (</b>
                <b>Shrine(1 = Isaccian Shrine)</b>
                <b>+ GetBribeBonus(&quot;22&quot; = Firewalled Defence)</b>
            <b>) / 100</b>
        <b>)</b>
        <b>* max(</b>
            <b>0.05, 1</b>
            <b>- (</b>
                <b>prayersReal(15, 1)</b>
                <b>+ prayersReal(16, 1)</b>
            <b>) / 100</b>
        <b>)</b>
        <b>* (</b>
            <b>1</b>
            <b>+ (</b>
                <b>GoldFoodBonuses(&quot;Defence&quot;)</b>
                <b>+ Talent(1, 9 = BUCKLERED UP)</b>
                <b>+ EtcBonus(&quot;7&quot; = % DEFENCE)</b>
                <b>+ cache.DNSM.StarSigns.DefPct</b>
                <b>+ GetBuffBonuses(124, 1)</b>
                <b>+ CardSetBonuses(0 = {% EXP if below Lv 50, &quot;4&quot;)</b>
                <b>+ FlurboShop(6 = Milkyway Candies|Talent)</b>
                <b>+ chipBonuses(&quot;def&quot;)</b>
                <b>+ GetSetBonus(&quot;AMAROK_SET&quot;, &quot;Bonus&quot;, 0, 0)</b>
            <b>) / 100</b>
        <b>)</b>
        <b>* (1 + (Divinity(&quot;Bonus_Minor&quot;, save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) + Summoning(&quot;VotingBonusz&quot;, 3, 0)) / 100) + (Summoning(&quot;RooBonuses&quot;, 1, 0) + Summoning(&quot;VaultUpgBonus&quot;, 5, 0))</b>
<b>cache.DNSM.TotStatMAP[e] = i</b>
<b>return cache.DNSM.TotStatMAP[e]</b>
</pre>

</details>

### `Drop_Rarity`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
TotStatMAP_entry = cache.DNSM.TotStatMAP[e]
<s>return (</s>t = cache.DNSM
<s>,</s>i = TotalStats(&quot;LUK&quot;)
<s>,</s>t.DropRateLUK = i
<s>,</s>if cache.DNSM.DropRateLUK &lt; 1000<i>:</i>
    t = cache.DNSM<s>,</s>
    i = (pow(cache.DNSM.DropRateLUK + 1, 0.37) - 1) / 40
<s>)</s>else<i>:</i>
    t = cache.DNSM
    <s>,</s>i = (cache.DNSM.DropRateLUK - 1000)
        / (cache.DNSM.DropRateLUK + 2500) * 0.5 + 0.297
<s>),</s>t.DropRateLUK = i
<s>,</s>t = cache.DNSM
<i>t.DropRateLUK2</i> = min(1.5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;mini5a&quot;), 10) + (min(4 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;caveC&quot;) + 6 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;caveD&quot;), 100) + <b>(</b>min(2 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;anni4Event1&quot;), 20) + min(3 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;luckEvent1&quot;), 25))<b>)</b> + (GoldFoodBonuses(&quot;DropRatez&quot;) + <b>(</b>6 * AchieveStatus(377 = Summoning GM) + 4 * AchieveStatus(381 = Big Big Hampter) + <b>(</b>Summoning(&quot;OwlBonuses&quot;, 4, 0) + <b>(</b>FarmingStuffs(&quot;LankRankUpgBonus&quot;, 9, 0) + <b>(</b>Summoning(&quot;VotingBonusz&quot;, 27, 0) + <b>(</b>Holes(&quot;B_UPG&quot;, 46, 0) + <b>(</b>FarmingStuffs(&quot;CropSCbonus&quot;, 7, 0) + <b>(</b>Summoning(&quot;GrimoireUpgBonus&quot;, 44, 0) + <b>(</b>Summoning(&quot;VaultUpgBonus&quot;, 18, 0) + <b>(</b>Holes(&quot;MeasurementBonusTOTAL&quot;, 15, 0) + <b>(</b>Companions(22 = Quenchie) + Companions(158 = Lucky Slug) + <b>(</b>Holes(&quot;B_UPG&quot;, 82, 20) + <b>(</b>Holes(&quot;MonumentROGbonuses&quot;, 2, 6) + <b>(</b>Thingies(&quot;EmperorBon&quot;, 11, 0) + <b>(</b>GetSetBonus(&quot;EFAUNT_SET&quot;, &quot;Bonus&quot;, 0, 0) + <b>(</b>FarmingStuffs(&quot;ExoticBonusQTY&quot;, 59, 0) + <b>(</b>Thingies(&quot;FriendBonusStatz&quot;, 3, 0) + <b>(</b>Thingies(&quot;LegendPTS_bonus&quot;, 1, 0) + <b>(</b>Spelunk(&quot;ShopUpgBonus&quot;, 50, 0) + <b>(</b>Companions(111 = Clammie) + Talent(1, 239 = GRADED RATE) * RoyalG(&quot;TotalStatz&quot;, 0, 0))<i>)))))))))))))))))))</i>
t = cache.DNSM.TotStatMAP
<i>t[e]</i> = 1.4
    * cache.DNSM.DropRateLUK + (
        Talent(1, 279 = ROBBINGHOOD)
        + cache.DNSM.BoxRewards.DropRate
… 22 unchanged lines
        + ResearchStuff(&quot;Grid_Bonus&quot;, 173, 0)
        + Companions(132 = Mama Troll)
    ) / 100 + 1
<i>TotStatMAP_entry</i>
<i>if TotStatMAP_entry &lt; 5:</i>
    <i>t = cache.DNSM.TotStatMAP</i>
    t[e] <s>= i, TotStatMAP_entry, TotStatMAP_entry &lt; 5</s>
    <s>and t = cache.DNSM.TotStatMAP, i</s>= min(5, TotStatMAP_entry + chipBonuses(&quot;dr&quot;) / 100)
<i>if</i> Dungon() != -1<i>:</i>
    t = cache.DNSM.TotStatMAP
    <i>t[e]</i> = 1 + (TotalStats(&quot;LUK&quot;) + DungeonStat(&quot;DropRarity&quot;)) / 100
<i>if</i> Dungon() == -1<i>:</i>
    <i>if</i> save.BundlesReceived.bun_v == 1<i>:</i>
        t = cache.DNSM.TotStatMAP
        <s>, i = TotStatMAP_entry + 2,</s>t[e] = <i>TotStatMAP_entry + 2</i>
    t = cache.DNSM.TotStatMAP
    <i>t[e]</i> = TotStatMAP_entry * WorkbenchStuff(&quot;AdditionExtraEXPnDR&quot;, 0, 0)
    <i>if</i> save.OptionsListAccount[232] &gt;= 1<i>:</i>
        t = cache.DNSM.TotStatMAP
        <s>, i = TotStatMAP_entry + 0.3,</s>t[e] = <i>TotStatMAP_entry + 0.3</i>
    <i>if</i> save.BundlesReceived.bun_p == 1<i>:</i>
        t = cache.DNSM.TotStatMAP
        <s>, i = 1.2 * TotStatMAP_entry,</s>t[e] = <i>1.2 * TotStatMAP_entry</i>
    t = cache.DNSM.TotStatMAP
    <i>t[e]</i> = TotStatMAP_entry
        * (1 + ArcaneType(&quot;ArcaneMapMulti_bon&quot;, 0, 0) / 100)
        * (1 + RoyalG(&quot;StatueBon&quot;, 1, 0) / 100)
        <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 24, 0) / 100)</b>
        * (1 + CardBonus(101 = +{% Drop Rate Multi) / 100)
        * (1 + cache.DNSM.FamBonusQTYs[32] / 100)
        * (1 + 0.3 * Companions(168 = Crystal Glunko))
… 14 unchanged lines
        * (1 + EtcBonus(&quot;99&quot; = % BONUS DROP RATE) / 100)
        * (1 + Minehead(&quot;BonusQTY&quot;, 0, 0) / 100)
        * (1 + 5 * Dreamstuff(&quot;CloudBonus&quot;, 69) / 100)
    <i>t = cache.DNSM.TotStatMAP</i>
    t[e] = <s>i,</s>
        <s>t = cache.DNSM.TotStatMAP, i =</s>TotStatMAP_entry
        * (1 + Ninja(&quot;PristineBon&quot;, 3, 0) / 100)
        * (1 + EtcBonus(&quot;91&quot; = % DROP RATE MULTI) / 100)
        * (1 + cache.DNSM.AlchVials[&quot;7drMulto&quot;] / 100)
    <i>t = cache.DNSM.TotStatMAP</i>
    t[e] = <s>i,</s>
        <s>t = cache.DNSM.TotStatMAP, i =</s>TotStatMAP_entry
        * max(
            1,
            min(1.3, 1 + Companions(26 = Mallay))
            * (1 + 0.5 * Companions(160 = Glunko The Massive))
        )
        * max(1, min(1.01, 1 + Companions(50 = Santa Snake) / 2500))
<s>, t[e] = i</s>
    <s>),</s>t = cache.DNSM.TotStatMAP
<i>t.NormzDR_GlunkC</i> = TotStatMAP_entry
<i>if</i> save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17<i>:</i>
    t = cache.DNSM.TotStatMAP
    <i>t[e]</i> = Holes2(&quot;Cglunko_DR&quot;, 0, 0)
<i>return</i> TotStatMAP_entry<s>)</s>
</pre>

</details>

### `Dung_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return</s>cache.DNSM.TotStatMAP[e] = cache.DNSM.TotalStatsDN
<i>return</i> cache.DNSM.TotStatMAP[e]
</pre>

</details>

### `Fishing_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = cache.DNSM.TotalStatsDN + (ArbitraryCode(&quot;StatueBonusGiven8&quot;) + <b>(</b>cache.DNSM.AlchBubbles.W2 + cache.DNSM.AlchBubbles.W7)<i>)</i>
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `LUK`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if Dungon() != -1<i>:</i>
    i = floor(cache.DNSM.TotalStatsDN)
else<i>:</i>
    i = floor(
        cache.DNSM.AlchBubbles.TotalLUK
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)<s>) + (1 + (EtcBonus(&quot;17&quot; = % LUK) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 5, 0)) + cache.DNSM.StarSigns.pctLUK)) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 13 = LUCKY CLOVER) + getbonus2(1, 54, -1) + (StampBonus(&quot;BaseLUK&quot;) + cache.DNSM.BoxRewards[&quot;15c&quot;] + (EtcBonus(&quot;54&quot; = LUK) + save.OptionsListAccount[177] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)))) + (cache.DNSM.BoxRewards.LUK + (cache.DNSM.FamBonusQTYs[4] + cache.DNSM.StarSigns.LUK + (min(ArbitraryCode(&quot;TotalQuestsComplete&quot;), Talent(1, 618 = QUEST CHUNGUS)) + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(2 = +{ Base LUK) + (Talent(1, 23 = LUCKY HORSESHOE) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 3, 0) + (cache.DNSM.AlchBubbles.A4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 9, -1) + (ArcadeBonus(22 = +{ Base LUK) + Summoning(&quot;OwlBonuses&quot;, 5, 0))))))))))))))), t[e] = i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
        )
        <b>+ (1 + (EtcBonus(&quot;17&quot; = % LUK) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 5, 0)) + cache.DNSM.StarSigns.pctLUK)) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 13 = LUCKY CLOVER) + getbonus2(1, 54, -1) + (StampBonus(&quot;BaseLUK&quot;) + cache.DNSM.BoxRewards[&quot;15c&quot;] + (EtcBonus(&quot;54&quot; = LUK) + save.OptionsListAccount[177] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)))) + (cache.DNSM.BoxRewards.LUK + (cache.DNSM.FamBonusQTYs[4] + cache.DNSM.StarSigns.LUK + (min(ArbitraryCode(&quot;TotalQuestsComplete&quot;), Talent(1, 618 = QUEST CHUNGUS)) + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(2 = +{ Base LUK) + (Talent(1, 23 = LUCKY HORSESHOE) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 3, 0) + (cache.DNSM.AlchBubbles.A4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 9, -1) + (ArcadeBonus(22 = +{ Base LUK) + Summoning(&quot;OwlBonuses&quot;, 5, 0))))))))))))))</b>
    <b>)</b>
<b>cache.DNSM.TotStatMAP[e] = i</b>
<b>return cache.DNSM.TotStatMAP[e]</b>
</pre>

</details>

### `Mining_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = cache.DNSM.TotalStatsDN + (ArbitraryCode(&quot;StatueBonusGiven2&quot;) + <b>(</b>cache.DNSM.AlchBubbles.W2 + cache.DNSM.AlchBubbles.W7)<i>)</i>
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `STR`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if Dungon() != -1<i>:</i>
    i = floor(cache.DNSM.TotalStatsDN)
else<i>:</i>
    i = floor(
        cache.DNSM.AlchBubbles.TotalSTR
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)<s>) + (1 + (Talent(1, 143 = OVERBLOWN TESTOSTERONE) + EtcBonus(&quot;57&quot; = % STR) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 4, 0)) + (cache.DNSM.StarSigns.pctSTR + cache.DNSM.AlchBubbles.W8))) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 10 = FIST OF RAGE) + getbonus2(1, 51, -1) + (StampBonus(&quot;BaseSTR&quot;) + EtcBonus(&quot;51&quot; = STR))) + (Talent(1, 98 = ABSOLUTE UNIT) + Talent(1, 203 = BUILT DIFFERENT) + (GetBuffBonuses(94, 1) + (Talent(2, 142 = SKILL STRENGTHEN) + save.OptionsListAccount[174] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)))) + (cache.DNSM.FamBonusQTYs[14] + (cache.DNSM.StarSigns.STR + cache.DNSM.BoxRewards[&quot;23b&quot;] + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(9 = +{ Base STR) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 0, 0) + (cache.DNSM.AlchBubbles.W4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 6, -1) + (ArcadeBonus(19 = +{ Base STR) + Summoning(&quot;OwlBonuses&quot;, 5, 0))))))))))))), t[e] = i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
        )
        <b>+ (1 + (Talent(1, 143 = OVERBLOWN TESTOSTERONE) + EtcBonus(&quot;57&quot; = % STR) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 4, 0)) + (cache.DNSM.StarSigns.pctSTR + cache.DNSM.AlchBubbles.W8))) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 10 = FIST OF RAGE) + getbonus2(1, 51, -1) + (StampBonus(&quot;BaseSTR&quot;) + EtcBonus(&quot;51&quot; = STR))) + (Talent(1, 98 = ABSOLUTE UNIT) + Talent(1, 203 = BUILT DIFFERENT) + (GetBuffBonuses(94, 1) + (Talent(2, 142 = SKILL STRENGTHEN) + save.OptionsListAccount[174] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)))) + (cache.DNSM.FamBonusQTYs[14] + (cache.DNSM.StarSigns.STR + cache.DNSM.BoxRewards[&quot;23b&quot;] + (TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(9 = +{ Base STR) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 0, 0) + (cache.DNSM.AlchBubbles.W4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 6, -1) + (ArcadeBonus(19 = +{ Base STR) + Summoning(&quot;OwlBonuses&quot;, 5, 0))))))))))))</b>
    <b>)</b>
<b>cache.DNSM.TotStatMAP[e] = i</b>
<b>return cache.DNSM.TotStatMAP[e]</b>
</pre>

</details>

### `Trapping_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = cache.DNSM.TotalStatsDN + (cache.DNSM.AlchBubbles.A2 + cache.DNSM.AlchBubbles.A8)
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `WIS`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if Dungon() != -1<i>:</i>
    i = floor(cache.DNSM.TotalStatsDN)
else<i>:</i>
    i = floor(
        cache.DNSM.AlchBubbles.TotalWIS
        + (
            Talent(1, 652 = STAT OVERLOAD)
            + Companions(8 = Sandy Pot)<s>) + (1 + (Talent(1, 533 = UTMOST INTELLECT) + EtcBonus(&quot;58&quot; = % WIS) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 10, 0)) + (cache.DNSM.StarSigns.pctWIS + cache.DNSM.AlchBubbles.M9))) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 12 = BOOK OF THE WISE) + getbonus2(1, 53, -1) + (StampBonus(&quot;BaseWIS&quot;) + EtcBonus(&quot;53&quot; = WIS))) + (Talent(1, 459 = INDIVIDUAL INSIGHT) + save.OptionsListAccount[176] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)) + cache.DNSM.FamBonusQTYs[62] + (cache.DNSM.StarSigns.WIS + cache.DNSM.BoxRewards[&quot;22b&quot;] + (Talent(1, 593 = INDIVIDUALITY) + TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(5 = +{ Base WIS) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 2, 0) + (Talent(2, 532 = SKILL WIZ) + (cache.DNSM.AlchBubbles.M4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 8, -1) + (ArcadeBonus(21 = +{ Base WIS) + Summoning(&quot;OwlBonuses&quot;, 5, 0))))))))))))), t[e] = i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
        )
        <b>+ (1 + (Talent(1, 533 = UTMOST INTELLECT) + EtcBonus(&quot;58&quot; = % WIS) + (EtcBonus(&quot;46&quot; = % ALL STATS) + (ArbitraryCode(&quot;AllStatPCT&quot;) + Ninja(&quot;PristineBon&quot;, 10, 0)) + (cache.DNSM.StarSigns.pctWIS + cache.DNSM.AlchBubbles.M9))) / 100) * (cache.DNSM.TotalStatsDN + (Talent(1, 12 = BOOK OF THE WISE) + getbonus2(1, 53, -1) + (StampBonus(&quot;BaseWIS&quot;) + EtcBonus(&quot;53&quot; = WIS))) + (Talent(1, 459 = INDIVIDUAL INSIGHT) + save.OptionsListAccount[176] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0)) + cache.DNSM.FamBonusQTYs[62] + (cache.DNSM.StarSigns.WIS + cache.DNSM.BoxRewards[&quot;22b&quot;] + (Talent(1, 593 = INDIVIDUALITY) + TalentCalc(620 = WILL OF THE ELDEST) + (CardBonus(5 = +{ Base WIS) + (StampBonus(&quot;BaseAllStat&quot;) + (ArbitraryCode(&quot;AllStat&quot;) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 2, 0) + (Talent(2, 532 = SKILL WIZ) + (cache.DNSM.AlchBubbles.M4 + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 8, -1) + (ArcadeBonus(21 = +{ Base WIS) + Summoning(&quot;OwlBonuses&quot;, 5, 0))))))))))))</b>
    <b>)</b>
<b>cache.DNSM.TotStatMAP[e] = i</b>
<b>return cache.DNSM.TotStatMAP[e]</b>
</pre>

</details>

### `Weapon_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = 5 + cache.DNSM.BoxRewards[&quot;12a&quot;] + FlurboShop(0 = Mini Keychain) + TotalFoodBonuses(&quot;WeaponPowerBoosts&quot;) + (CardBonus(18 = +{ Weapon Power) + RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w5b2&quot;) + <b>(</b>GuildBonuses(3 = Power of Pow) + Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 17, 0<b>)</b>)) + (cache.DNSM.TotalStatsDN * (1 + (chipBonuses(&quot;weppow&quot;) + (cache.DNSM.AlchBubbles.W1 + (cache.DNSM.AlchBubbles.A1 + cache.DNSM.AlchBubbles.M1))) / 100) + TalentCalc(616 = BEGINNER BEST CLASS) + (cache.DNSM.AlchVials.WeaponPOW + (cache.DNSM.FamBonusQTYs[16] + (cache.DNSM.StarSigns.WepPow + (ArcadeBonus(17 = +{ Weapon Power) + (Talent(1, 140 = TOUGH STEAKS) * floor(save.Lv0[10] / 10) + (Talent(1, 170 = GAMER STRENGTH) * floor(save.Lv0[15] / 10) + (Talent(1, 320 = CREW ROWING STRENGTH) * floor(save.Lv0[13] / 10) + Talent(1, 500 = BELIEVER STRENGTH) * floor(save.Lv0[14] / 10))) + (Talent(1, 365 = ANIMALISTIC FEROCITY) * getLOG(save.PetsStored[0][2]) + Talent(1, 530 = WIRED IN POWER) * floor(save.Lv0[12] / 10))))))))
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i, cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>

### `Worship_Power`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.TotStatMAP[e]</i> = cache.DNSM.TotalStatsDN + (cache.DNSM.AlchBubbles.M2 + cache.DNSM.AlchBubbles.M7)
<i>return</i> cache.DNSM.TotStatMAP[e]<s>= i,</s>
    <s>cache.DNSM.TotStatMAP[e]</s>
<s>)</s>
</pre>

</details>
