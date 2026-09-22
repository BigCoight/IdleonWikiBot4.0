# ArbCode2Input

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ArbCode2Input](#arbcode2input)

---

### ArbCode2Input

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
i = Engine.engine
i.gameAttributes.DummyList = []
i = Engine.engine
i.gameAttributes.DummyList3 = save.DialogueDefGET[t][1][floor(e)]
for r in range(len(save.QuestHelperMenu)):
    save.DummyList.push(save.QuestHelperMenu[r][0])
if save.DummyList3[8] not in save.DummyList:
    if save.DummyList3[0] == 4:
        i = Engine.engine
        i.gameAttributes.DummyList2 = save.DummyList3[3]
        Engine.engine.gameAttributes.DummyList3 = []
        save.DummyList3.push(save.DialogueDefGET[t][1][floor(e)][8])
        for index in range(len(save.DummyList2)):
            save.DummyList3.push(save.DummyList2[index][0])
            o = save.QuestStatus
            save.DummyList3.push(o[str(save.DummyList3[0])][index])
            save.DummyList3.push(save.DummyList2[index][1])
    elif save.DummyList3[0] == 1:
        i = Engine.engine
        i.gameAttributes.DummyList2 = save.DummyList3[2]
        Engine.engine.gameAttributes.DummyList3 = []
        save.DummyList3.push(save.DialogueDefGET[t][1][floor(e)][8])
        for index2 in range(len(save.DummyList2)):
            save.DummyList3.push(save.DummyList2[index2])
            o = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
            if str(save.DummyList2[index2]) in save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap:
                o = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                save.DummyList3.push(o[str(save.DummyList2[index2])])
            else:
                save.DummyList3.push(0)
            save.DummyList3.push(save.DialogueDefGET[t][1][floor(e)][3][index2])
    if len(save.QuestHelperMenu) < 5
        and (save.OptionsList[20] == 1 or "burgersonrepeat635" == save.DummyText):
        save.QuestHelperMenu.push(save.DummyList3)
    if "wafflesonrepeat821" == save.DummyText:
        QuestStarted(t, e)
return "Ok"
```

**Uses:** `QuestStarted`, `push`  
**Reads:** `DialogueDefGET`, `DummyList`, `DummyList2`, `DummyList3`, `DummyText`, `OptionsList`, `PixelHelperActor`, `QuestHelperMenu`, `QuestStatus`  

**Engine residue:** `engine-behavior`
