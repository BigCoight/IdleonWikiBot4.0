# DoActionOnActor

1.22 → 1.23. *1 changed.*

### `Mining`

- **Retuned** `Engine.engine.gameAttributes.DummyNumber2  ->  save.DummyNumber2`
- **Removed** `temp = Engine.engine temp.gameAttributes.DummyNumber2 =`
- **Added** `=`
- **Removed** `temp = Engine.engine, in 2 places`
- **Retuned** `temp.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt`
- **Retuned** `temp.gameAttributes.DummyNumber4  ->  save.DummyNumber4`
- **Retuned** `Engine.engine.gameAttributes.dummyActor  ->  save.dummyActor`
- **Retuned** `s = Engine.engine s.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup`
- **Retuned** `s.gameAttributes.DummyNumber  ->  save.DummyNumber`

<details><summary>the whole rule</summary>

<pre>
if &quot;BigPick&quot; == r:
    cache.DNSM.ExtraMinEff = 1 + i / 100
if randomFloatBetween(0, 1) &lt; RunCodeOfTypeXforThingY(&quot;ChanceToHarvest&quot;, &quot;Mining&quot;)
    and RunCodeOfTypeXforThingY(&quot;ChanceToHarvest&quot;, &quot;Mining&quot;) &gt; 0.05:
    <i>save.DummyNumber2</i> = 0
    if randomInt(8, 8) &lt;= 1:
        save.MonsterHP[floor(t.ActorEvents_1._MonsterID)] = 0
    for s in range(floor(SkillStats(&quot;MiningMaxOre&quot;))):
        if not (randomInt(1, 100) + 100 * max(s - 1, 0) &lt; SkillStats(&quot;MiningMultiOre&quot;)
            or s == 0):
            break
        <s>temp = Engine.engine</s>
        <s>temp.gameAttributes.DummyNumber2 =</s>save.DummyNumber2 +<b>=</b> 1
    for s in range(floor(save.DummyNumber2)):
        <s>temp = Engine.engine</s>
        o = save.MonsterDefinitionsGET
        o = o[t.ActorEvents_1._MonsterType].ExpGiven * ExpMulti(1)
        <i>save.dummyDamageDealt</i> = o<s>temp = Engine.engine</s>
        o = save.MonsterDefinitionsGET
        o = o[t.ActorEvents_1._MonsterType].ExpType
        <i>save.DummyNumber4</i> = o
        giveEXP(
            save.DummyNumber4,
            save.dummyDamageDealt
        )
        <i>save.dummyActor</i> = []
        save.dummyActor.push(s)
        save.dummyActor.push(
            save.DummyNumber2 - 1
        )
        save.dummyActor.push(t.ActorEvents_1._MonsterNODE)
        save.dummyActor.push(0)
        <b>save.dummyDisplayPopup = str(t.getAnimation())</b>
        s = Engine.engine
        <i>save.DummyNumber</i> = round(SkillStats(&quot;MiningOreValue&quot;))
        createRecycledActor(
            getActorType(44),
            t.getX() + t.ActorEvents_1._Monster0ffsetX - 18,
… 4 unchanged lines
</pre>

</details>
