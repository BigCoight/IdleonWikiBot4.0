# RemoveQuestFromHelper

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [RemoveQuestFromHelper](#removequestfromhelper)

---

### RemoveQuestFromHelper

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
i = Engine.engine
i.gameAttributes.DummyList = []
i = Engine.engine
i.gameAttributes.DummyList3 = save.DialogueDefGET[len(save.QuestHelperMenu)][1][floor(e)]
for i in range(len(save.QuestHelperMenu)):
    save.DummyList.push(save.QuestHelperMenu[i][0])
if save.DummyList3[8] in save.DummyList:
    save.QuestHelperMenu.splice(
        save.DummyList.indexOf(save.DummyList3[8]), 1
    )
return "cool"
```

**Uses:** `indexOf`, `push`, `splice`  
**Reads:** `DialogueDefGET`, `DummyList`, `DummyList3`, `QuestHelperMenu`  

**Engine residue:** `index-search`
