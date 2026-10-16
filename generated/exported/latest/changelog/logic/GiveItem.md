# GiveItem

1.22 → 1.23. *1 changed.*

### `GiveItem`

- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 3 places`
- **Retuned** `i = Engine.engine i.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup, in 2 places`
- **Removed** `i = Engine.engine i.gameAttributes.Money =`
- **Added** `=`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber2  ->  save.DummyNumber2, in 4 places`

<details><summary>the whole rule</summary>

<pre>
if &quot;Experience&quot; == e.substring(0, 10):
    giveEXP(
        e.substring(10, len(e)), t
        * ArbitraryCode(&quot;QuestEXP&quot;)
    )
else:
    <i>save.dummyDamageDealt</i> = t
    if not (&quot;SmithingRecipes&quot; not in save.dummyDisplayPopup
        and &quot;TalentBook&quot; not in save.dummyDisplayPopup):
        <i>save.dummyDamageDealt</i> = 1
    <i>save.dummyDisplayPopup</i> = str(save.ItemDefinitionsGET[e].displayName)
    if &quot;YESputInChest8910nocap&quot; != save.DummyText2:
        createRecycledActor(
            getActorType(34), 8, 457, 0
        )
    if &quot;COIN&quot; == e:
        <s>i = Engine.engine</s>
        <s>i.gameAttributes.Money =</s>save.Money +<b>=</b> t
    elif &quot;Obol&quot; == e.substring(0, 4):
        <i>save.dummyDamageDealt</i> = 1
        if &quot;aObolCircle&quot; == save.ItemDefinitionsGET[e].typeGen:
            <i>save.DummyNumber2</i> = 0
        elif &quot;aObolSquare&quot; == save.ItemDefinitionsGET[e].typeGen:
            <i>save.DummyNumber2</i> = 1
        elif &quot;aObolHexagon&quot; == save.ItemDefinitionsGET[e].typeGen:
            <i>save.DummyNumber2</i> = 2
        else:
            <i>save.DummyNumber2</i> = 3
        <i>save.dummyDisplayPopup</i> = str(save.ItemDefinitionsGET[e].displayName)
        for index in range(floor(4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber2)])):
            if &quot;Blank&quot; == save.ObolInventoryOrder[floor(save.DummyNumber2)][index]:
                save.ObolInventoryOrder[floor(save.DummyNumber2)][index] = e
… 147 unchanged lines
</pre>

</details>
