# DamageDealed

1.22 → 1.23. *1 changed.*

### `Max`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 123 unchanged lines
                + (
                    TalentCalc(656 = DREAMER DAMAGE)
                    + getLOG(save.OptionsListAccount[161]) * Talent(1, 649 = FILTHY DAMAGE)
                    + getLOG(save.OptionsListAccount[71 <b>= Dungeon XP</b>]) * Talent(1, 638 = DUNGEONIC DAMAGE)
                    + min(
                        ArbitraryCode(&quot;TotalQuestsComplete&quot;),
                        Talent(1, 658 = QUEST KAPOW!)
… 161 unchanged lines
        * (1 + Minehead(&quot;WepPowDmgPCT&quot;, 0, 0) / 100)
        * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 37, 0) / 100)
        * (1 + RoyalG(&quot;StatueBon&quot;, 0, 0) / 100)
        <b>* pow(</b>
            <b>1</b>
            <b>+ Thingies(&quot;CoralKidUpgBonus&quot;, 11, 0) / 100,</b>
            <b>max(0, save.Divinity[25] - 35)</b>
        <b>)</b>
    t = save.WeeklyBoss
    if &quot;g&quot; in save.WeeklyBoss:
        cache.DNSM.DamageDealtLIST[2] *= (1 + min(150, save.WeeklyBoss.g) / 100)
… 46 unchanged lines
    cache.DNSM.DamageDealtLIST[2] *= (1 + cache.DNSM.FamBonusQTYs[80] / 100)
    if Thingies(&quot;ReliquariumInPosession&quot;, 0, 0) == 1:
        cache.DNSM.DamageDealtLIST[2] = pow(cache.DNSM.DamageDealtLIST[2], 4 / (5 + save.OptionsListAccount[473]))
    <b>if save.CurrentMap == 306:</b>
        <b>cache.DNSM.DamageDealtLIST[2] /= pow(100, save.Menagerie[5][2])</b>
    t = cache.DNSM.TotStatMAP
    t.MaxDmg812 = cache.DNSM.DamageDealtLIST[0]
        * cache.DNSM.DamageDealtLIST[1]
        * cache.DNSM.DamageDealtLIST[2]
return cache.DNSM.TotStatMAP.MaxDmg812
</pre>

</details>
