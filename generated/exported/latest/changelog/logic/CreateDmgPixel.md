# CreateDmgPixel

1.22 → 1.23. *1 changed.*

### `CreateDmgPixel`

- **Retuned** `Engine.engine.gameAttributes.dummyCritDmgMulti  ->  save.dummyCritDmgMulti, in 6 places`
- **Retuned** `Engine.engine.gameAttributes.DummyListDMGpixel  ->  save.DummyListDMGpixel`
- **Retuned** `r.gameAttributes.dummyCritDmgMulti  ->  save.dummyCritDmgMulti, in 6 places`
- **Retuned** `r = Engine.engine r.gameAttributes.dummyCritDmgMulti  ->  save.dummyCritDmgMulti, in 6 places`
- **Removed** `r.gameAttributes.dummyDamageDealt =, in 6 places`
- **Added** `=, in 9 places`
- **Retuned** `r.gameAttributes.PlayerMP  ->  save.PlayerMP`
- **Retuned** `r = Engine.engine r.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 9 places`
- **Removed** `l = Engine.engine l.gameAttributes.dummyDamageDealt =`
- **Removed** `l.gameAttributes.dummyDamageDealt =`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 9 places`
- **Retuned** `r.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 9 places`
- **Removed** `r.gameAttributes.BossHP =`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText`

<details><summary>the whole rule</summary>

<pre>
… 6 unchanged lines
if not s:
    if &quot;PartyMemberDmg&quot; in save.DummyList:
        if randomFloat() &lt; 0.15:
            <i>save.dummyCritDmgMulti</i> = 2
        else:
            <i>save.dummyCritDmgMulti</i> = 1
        save.MonsterHP[floor(t.ActorEvents_1._MonsterID)] -= save.dummyDamageDealt
        createRecycledActor(
            getActorType(10), t.getX()
            + t.ActorEvents_1._Monster0ffsetX, t.getY() - t.ActorEvents_1._Monster0ffsetY + 25, 0
        )
    else:
        if &quot;StatusMark&quot; in t.ActorEvents_1._StatusList:
            i.push(1 + Talent(2, 454 = YOU&#x27;RE NEXT) / 100)
        for r in range(floor(e)):
            <i>save.DummyListDMGpixel</i> = []
            save.DummyListDMGpixel.push(r)
            if e == 1:
                save.DummyListDMGpixel.push(1)
… 6 unchanged lines
                        if save.CurrentMap == 160:
                            ProgressStarsign(40, 100)
                        r = Engine.engine
                        <i>save.dummyCritDmgMulti</i> = CritDamage() + max(
                            2,
                            min(6, Talent(2, 640 = MEGA CRIT) / 100)
                        )
                    else:
                        r = Engine.engine
                        <i>save.dummyCritDmgMulti</i> = CritDamage()
                else:
                    <i>save.dummyCritDmgMulti</i> = 1
            elif save.dummyCritDmgMulti == -1:
                <i>save.dummyCritDmgMulti</i> = 1
            if Dungon() != -1:
                if cache.DNSM.blokcritretDUNG == 1:
                    <b>save.dummyCritDmgMulti = CritDamage()</b>
                    r = Engine.engine
                    <i>save.dummyDamageDealt *</i>= <s>CritDamage</s>(<b>cache.DNSM.DungeonStats.retaliate / 100</b>)
                <b>elif cache.DNSM.blokcritretDUNG == -5:</b>
                    <b>save.dummyCritDmgMulti = 1</b>
                    r = Engine.engine
                    <s>r.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> (cache.DNSM.DungeonStats.retaliate / 100)<s>elif cache.DNSM.blokcritretDUNG == -5:</s>
                    <s>Engine.engine.gameAttributes.dummyCritDmgMulti = 1</s>
                r = Engine.engine
                <i>save.PlayerMP</i> = min(
                    PlayerMPmax(),
                    save.PlayerMP
                    + PlayerMPmax()
                    * cache.DNSM.DungeonStats.manaGodU / 100
                )
            <i>save.dummyDamageDealt</i> = DamageDealed(&quot;RNG&quot;)
                * save.dummyCritDmgMulti
            for index in range(len(i)):
                if &quot;Line&quot; in str(i[index]):
                    if &quot;Line&quot; + save.DummyListDMGpixel[0] in str(i[index]):
                        <s>l = Engine.engine</s>
                        <s>l.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> StringTools.replace(str(i[index]), &quot;Line&quot; + save.DummyListDMGpixel[0], &quot;&quot;)
                else:
                    l = Engine.engine
                    <s>l.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> i[index]
            r = save.MonsterDefinitionsGET
            if &quot;a&quot; in str(r[t.ActorEvents_1._MonsterType].SpecialType):
                if Dungon() == -1:
                    r = Engine.engine
                    <s>r.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> DamageMultipliers(&quot;Boss&quot;)[0]
                        * (
                            1
                            + (
… 4 unchanged lines
                        )
                else:
                    r = Engine.engine
                    <s>r.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> (1 + DungeonStat(&quot;BossDMG&quot;) / 100)
            if Dungon() == 3
                and &quot;iceknight&quot; == t.ActorEvents_1._MonsterType:
                r = Engine.engine
                <s>r.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> (1 + 0.5 * save.PixelHelperActor[9].ActorEvents_498._GenINFO[94][2])
                    * (1 + save.PixelHelperActor[9].ActorEvents_498._GenINFO[94][3])
            if Windwalker(&quot;CompassTempest&quot;, 0, 0) == 1:
                r = save.MonsterDefinitionsGET
                if r[t.ActorEvents_1._MonsterType].DeathFrame == -1:
                    if save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][0] &gt; 0
                        and Windwalker(&quot;CurrentEffect&quot;, 0, 0) == Windwalker(&quot;TitanWeakness&quot;, save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][1], 0):
                        r = Engine.engine
                        <s>r.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> (
                            1
                            + Windwalker(
                                &quot;EffectAmount&quot;,
                                Windwalker(&quot;CurrentEffect&quot;, 0, 0), 0
                            ) / 100
                        )
                elif Windwalker(&quot;CurrentEffect&quot;, 0, 0) == save.PixelHelperActor[26].ActorEvents_713._GenINFO[15]:
                    r = Engine.engine
                    <s>r.gameAttributes.dummyDamageDealt =</s>save.dummyDamageDealt *<b>=</b> (
                        1
                        + Windwalker(
                            &quot;EffectAmount&quot;,
… 4 unchanged lines
            temp = save.MonsterDefinitionsGET
            r.arbAcc3 = temp[t.ActorEvents_1._MonsterType].Defence
            if t.ActorEvents_1._IsWorshipMob == 1:
                <i>save.dummyDamageDealt</i> = 1
                if save.DummyText.indexOf(&quot;WorshipTowerDMG&quot;) == 0:
                    r = Engine.engine
                    <i>save.dummyDamageDealt</i> = round(
                        StringTools.replace(save.DummyText, &quot;WorshipTowerDMG&quot;, &quot;&quot;)
                        * save.dummyCritDmgMulti
                    )
… 4 unchanged lines
                        t.ActorEvents_1._PersNum += 1
                        if t.ActorEvents_1._PersNum &gt; 5:
                            t.ActorEvents_1._PersNum = -3
                            <i>save.dummyDamageDealt</i> = 0
                            t.set_alpha(0.5)
                    else:
                        <i>save.dummyDamageDealt</i> = 0
                elif t.ActorEvents_1._WorshipMOD == 5:
                    if t.getXVelocity() &gt; 0:
                        t.setX(round(min(save.NodeLength[floor(t.ActorEvents_1._MonsterNODE)] - 10, t.getX() + 10)))
                    else:
                        t.setX(round(max(save.NodeX[floor(t.ActorEvents_1._MonsterNODE)] + 10, t.getX() - 10)))
            if t.ActorEvents_1._IsWorshipMob == 0
                and ArbitraryCode(&quot;HitChancePCT&quot;) &lt; randomInt(1, 100):
                UnlockHint(0, 9)
                <i>save.dummyDamageDealt</i> = 0
            cache.DNSM.arbAcc3 = 0.444
            if &quot;StatusBlockFull&quot; in t.ActorEvents_1._StatusList:
                if save.CurrentMap == 165:
                    shoutToScene(&quot;_customEvent_HitShieldMob&quot;)
                if Dungon() != -1:
                    <i>save.dummyDamageDealt</i> = 0
                else:
                    <i>save.dummyDamageDealt</i> = 10
            if Dungon() != -1
                and cache.DNSM.DungeonStats.critGodU &gt; 0.5:
                if save.dummyCritDmgMulti &lt;= 1:
                    <i>save.dummyDamageDealt</i> = 0
            r = save.MonsterDefinitionsGET
            temp = t.ActorEvents_1._MonsterType
            if &quot;Monster&quot; == r[temp].Type:
… 12 unchanged lines
                        shoutToScene(&quot;_customEvent_HitShieldMob&quot;)
                    else:
                        r = Engine.engine
                        <s>r.gameAttributes.BossHP =</s>save.BossHP -<b>=</b> save.dummyDamageDealt
                elif &quot;BugNest&quot; in t.ActorEvents_1._MonsterType:
                    r = cache.DNSM
                    temp = save.MonsterDefinitionsGET
… 47 unchanged lines
                    getActorType(10), t.getX()
                    + t.ActorEvents_1._Monster0ffsetX, t.getY() - t.ActorEvents_1._Monster0ffsetY + 25, 0
                )
        <i>save.DummyText</i> = &quot;blah&quot;
return &quot;done&quot;
</pre>

</details>
