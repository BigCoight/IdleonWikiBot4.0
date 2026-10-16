# ItemUsed

1.22 → 1.23. *2 changed.*

### `DungCredits1`

- **Added** `= Dungeon XP, in 2 places`

<details><summary>the whole rule</summary>

<pre>
save.OptionsListAccount[71 <b>= Dungeon XP</b>] = round(save.OptionsListAccount[71 <b>= Dungeon XP</b>] + t)
save.OptionsListAccount[72 = Dungeon credits] = round(save.OptionsListAccount[72 = Dungeon credits] + t)
</pre>

</details>

### `XP`

- **Removed** `e = Engine.engine, in 6 places`
- **Removed** `Engine.engine i =`
- **Retuned** `e.gameAttributes.DummyNumberSafe  ->  save.DummyNumberSafe`
- **Removed** `e = Engine.engine e.gameAttributes.DummyNumberSafe =`
- **Added** `=`
- **Retuned** `e = Engine.engine e.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayEXPTYPE  ->  save.dummyDisplayEXPTYPE, in 2 places`

<details><summary>the whole rule</summary>

<pre>
if save.Lv0[0] &lt; 30:
    <s>e = Engine.engine</s>
    i = save.ExpReq0[0] * randomFloatBetween(0.2, 0.35)
elif save.Lv0[0] &lt; 50:
    <s>e = Engine.engine</s>
    i = save.ExpReq0[0] * randomFloatBetween(0.1, 0.16)
elif save.Lv0[0] &lt; 70:
    <s>e = Engine.engine</s>
    i = save.ExpReq0[0] * randomFloatBetween(0.05, 0.09)
elif save.Lv0[0] &lt; 90:
    <s>e = Engine.engine</s>
    i = save.ExpReq0[0] * randomFloatBetween(0.025, 0.04)
elif save.Lv0[0] &lt; 120:
    <s>e = Engine.engine</s>
    i = save.ExpReq0[0] * randomFloatBetween(0.01, 0.02)
else:
    <s>e = Engine.engine</s>
    i = save.ExpReq0[0] * randomFloatBetween(0.0035, 0.006)
<i>save.DummyNumberSafe</i> = i
<s>e = Engine.engine</s>
<s>e.gameAttributes.DummyNumberSafe =</s>save.DummyNumberSafe /<b>=</b> 2.5
save.Exp0[0] += save.DummyNumberSafe
<i>save.dummyDamageDealt</i> = save.DummyNumberSafe
<i>save.dummyDisplayPopup</i> = &quot;EXP&quot;
<i>save.dummyDisplayEXPTYPE</i> = &quot;ExpType0&quot;
createRecycledActor(
    getActorType(34), 8, 457, 0
)
<i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
</pre>

</details>
