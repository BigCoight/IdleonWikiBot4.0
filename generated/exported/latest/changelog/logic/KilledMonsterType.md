# KilledMonsterType

1.22 → 1.23. *1 changed.*

### `branch`

- **Retuned** `Engine.engine.gameAttributes.DummyNumber  ->  save.DummyNumber, in 2 places`

<details><summary>the whole rule</summary>

<pre>
if save.QuestComplete.Sprout2 == 0:
    <i>save.DummyNumber</i> = 0
    for index in range(8):
        if &quot;Blank&quot; != save.EquipmentOrder[0][index]
            and index != 1:
            <i>save.DummyNumber</i> = 1
    if save.DummyNumber == 0:
        save.QuestStatus.Sprout2[0] += 1
</pre>

</details>
