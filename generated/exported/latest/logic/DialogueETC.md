# DialogueETC

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DialogueETC](#dialogueetc)

---

### DialogueETC

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter), `t` (read, then reused as a counter), `i`, `n`

```python
s = Engine.engine
s.gameAttributes.dummyActor = []
save.dummyActor.push(e)
Engine.engine.gameAttributes.DummyText = t
Engine.engine.gameAttributes.DummyText2 = ""
s = Engine.engine
s.gameAttributes.DummyList2 = save.DummyText.split("temp")
if Language() >= 2:
    if Language() == 2:
        for index in range(len(save.DummyList2)):
            if getFont(616).getTextWidth(str(save.DummyText2) + save.DummyList2[index]) / Engine.SCALE < 220:
                if "@" == save.DummyList2[index]:
                    save.dummyActor.push(save.DummyText2)
                    Engine.engine.gameAttributes.DummyText2 = ""
                else:
                    s = Engine.engine
                    s.gameAttributes.DummyText2 = save.DummyText2 + (
                        save.DummyList2[index] + "index"
                    )
                    if index + 1 == len(save.DummyList2):
                        save.dummyActor.push(save.DummyText2)
            else:
                save.dummyActor.push(save.DummyText2)
                Engine.engine.gameAttributes.DummyText2 = ""
                s = Engine.engine
                s.gameAttributes.DummyText2 = save.DummyText2 + (
                    save.DummyList2[index] + "index"
                )
                if index + 1 == len(save.DummyList2):
                    save.dummyActor.push(save.DummyText2)
    else:
        for index2 in range(len(save.DummyText)):
            if LANGUAGEfont().getTextWidth(save.DummyText2 + save.DummyText.charAt(index2)) / Engine.SCALE < 220:
                if "@" == save.DummyText.charAt(index2):
                    save.dummyActor.push(save.DummyText2)
                    Engine.engine.gameAttributes.DummyText2 = ""
                else:
                    s = Engine.engine
                    s.gameAttributes.DummyText2 = save.DummyText2
                      + save.DummyText.charAt(index2)
                    if index2 + 1 == len(save.DummyText):
                        save.dummyActor.push(save.DummyText2)
            else:
                save.dummyActor.push(save.DummyText2)
                Engine.engine.gameAttributes.DummyText2 = ""
                s = Engine.engine
                s.gameAttributes.DummyText2 = save.DummyText2
                  + save.DummyText.charAt(index2)
                if index2 + 1 == len(save.DummyText):
                    save.dummyActor.push(save.DummyText2)
else:
    for index3 in range(len(save.DummyList2)):
        DummyText2_value = getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE
        DummyList2_entry = str(save.DummyList2[index3])
        if DummyText2_value < 216:
            s = Engine.engine
            s.gameAttributes.DummyNumber4 = floor((216 - DummyText2_value) / 6.6)
            if "@" == save.DummyList2[index3]:
                save.dummyActor.push(save.DummyText2)
                Engine.engine.gameAttributes.DummyText2 = ""
            else:
                if DummyText2_value + getFont(75).getTextWidth(DummyList2_entry) / Engine.SCALE < 220:
                    s = Engine.engine
                    s.gameAttributes.DummyText2 = save.DummyText2 + (
                        save.DummyList2[index3] + "index3"
                    )
                elif DummyText2_value + getFont(75).getTextWidth(DummyList2_entry.substring(0, floor(save.DummyNumber4))) / Engine.SCALE < 216
                    and len(DummyList2_entry) > 8
                    and save.DummyNumber4 > 4
                    and len(DummyList2_entry) - save.DummyNumber4 > 3:
                    s = Engine.engine
                    s.gameAttributes.DummyText2 = save.DummyText2 + (
                        DummyList2_entry.substring(0, floor(save.DummyNumber4)) + "-"
                    )
                    save.dummyActor.push(save.DummyText2)
                    Engine.engine.gameAttributes.DummyText2 = ""
                    s = Engine.engine
                    s.gameAttributes.DummyText2 = save.DummyText2 + (
                        DummyList2_entry.substring(floor(save.DummyNumber4), len(DummyList2_entry))
                          + "index3"
                    )
                else:
                    save.dummyActor.push(save.DummyText2)
                    Engine.engine.gameAttributes.DummyText2 = ""
                    s = Engine.engine
                    s.gameAttributes.DummyText2 = save.DummyText2 + (
                        save.DummyList2[index3] + "index3"
                    )
                if index3 + 1 == len(save.DummyList2):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            Engine.engine.gameAttributes.DummyText2 = ""
            s = Engine.engine
            s.gameAttributes.DummyText2 = save.DummyText2 + (
                save.DummyList2[index3] + "index3"
            )
            if index3 + 1 == len(save.DummyList2):
                save.dummyActor.push(save.DummyText2)
r = []
s = Engine.engine
Engine.engine.gameAttributes.DummyList3 = r
save.DummyList3.push(i)
save.DummyList3.push(
    n
    - (16 * (len(save.dummyActor) - 2) + 50 + 10)
)
if "KillDialogueOnClick" == save.DummyText3:
    Engine.engine.gameAttributes.DummyPixelType = 6.03
else:
    Engine.engine.gameAttributes.DummyPixelType = 6.02
createRecycledActor(
    getActorType(38),
    save.DummyList3[0],
    save.DummyList3[1], 0
)
return "done"
```

**Uses:** `LANGUAGEfont`, `Language`, `charAt`, `getTextWidth`, `push`, `split`, `substring`  
**Reads:** `DummyList2`, `DummyList3`, `DummyNumber4`, `DummyText`, `DummyText2`, `DummyText3`, `dummyActor`  
