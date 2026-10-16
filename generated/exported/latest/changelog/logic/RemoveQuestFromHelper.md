# RemoveQuestFromHelper

1.22 → 1.23. *1 changed.*

### `RemoveQuestFromHelper`

- **Retuned** `i  ->  save.DummyList`
- **Retuned** `Engine.engine i.gameAttributes.DummyList = [] i = Engine.engine i.gameAttributes.DummyList3  ->  save.DummyList3`
- **Retuned** `i  ->  index, in 2 places`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList</i> = []
<i>save.DummyList3</i> = save.DialogueDefGET[len(save.QuestHelperMenu)][1][floor(e)]
for <i>index</i> in range(len(save.QuestHelperMenu)):
    save.DummyList.push(save.QuestHelperMenu[<i>index</i>][0])
if save.DummyList3[8] in save.DummyList:
    save.QuestHelperMenu.splice(
        save.DummyList.indexOf(save.DummyList3[8]), 1
    )
return &quot;cool&quot;
</pre>

</details>
