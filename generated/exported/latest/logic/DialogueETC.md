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
save.dummyActor = []
save.dummyActor.push(e)
save.DummyText = t
save.DummyText2 = ""
save.DummyList2 = save.DummyText.split("temp")
if Language() >= 2:
    if Language() == 2:
        for index in range(len(save.DummyList2)):
            if getFont(616).getTextWidth(str(save.DummyText2) + save.DummyList2[index]) / Engine.SCALE < 220:
                if "@" == save.DummyList2[index]:
                    save.dummyActor.push(save.DummyText2)
                    save.DummyText2 = ""
                else:
                    save.DummyText2 += (save.DummyList2[index] + "index")
                    if index + 1 == len(save.DummyList2):
                        save.dummyActor.push(save.DummyText2)
            else:
                save.dummyActor.push(save.DummyText2)
                save.DummyText2 = ""
                s = Engine.engine
                save.DummyText2 += (save.DummyList2[index] + "index")
                if index + 1 == len(save.DummyList2):
                    save.dummyActor.push(save.DummyText2)
    else:
        for index2 in range(len(save.DummyText)):
            if LANGUAGEfont().getTextWidth(save.DummyText2 + save.DummyText.charAt(index2)) / Engine.SCALE < 220:
                if "@" == save.DummyText.charAt(index2):
                    save.dummyActor.push(save.DummyText2)
                    save.DummyText2 = ""
                else:
                    save.DummyText2 += save.DummyText.charAt(index2)
                    if index2 + 1 == len(save.DummyText):
                        save.dummyActor.push(save.DummyText2)
            else:
                save.dummyActor.push(save.DummyText2)
                save.DummyText2 = ""
                s = Engine.engine
                save.DummyText2 += save.DummyText.charAt(index2)
                if index2 + 1 == len(save.DummyText):
                    save.dummyActor.push(save.DummyText2)
else:
    for index3 in range(len(save.DummyList2)):
        if getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE < 216:
            save.DummyNumber4 = floor(
                (
                    216
                    - getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE
                ) / 6.6
            )
            if "@" == save.DummyList2[index3]:
                save.dummyActor.push(save.DummyText2)
                save.DummyText2 = ""
            else:
                if getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE + getFont(75).getTextWidth(str(save.DummyList2[index3])) / Engine.SCALE < 220:
                    s = Engine.engine
                    save.DummyText2 += (save.DummyList2[index3] + "index3")
                elif getFont(75).getTextWidth(save.DummyText2) / Engine.SCALE + getFont(75).getTextWidth(str(save.DummyList2[index3]).substring(0, floor(save.DummyNumber4))) / Engine.SCALE < 216
                    and len(str(save.DummyList2[index3])) > 8
                    and save.DummyNumber4 > 4
                    and len(str(save.DummyList2[index3])) - save.DummyNumber4 > 3:
                    save.DummyText2 += (
                        str(save.DummyList2[index3]).substring(0, floor(save.DummyNumber4))
                          + "-"
                    )
                    save.dummyActor.push(save.DummyText2)
                    save.DummyText2 = ""
                    s = Engine.engine
                    save.DummyText2 += (
                        str(save.DummyList2[index3]).substring(floor(save.DummyNumber4), len(str(save.DummyList2[index3])))
                          + "index3"
                    )
                else:
                    save.dummyActor.push(save.DummyText2)
                    save.DummyText2 = ""
                    s = Engine.engine
                    save.DummyText2 += (save.DummyList2[index3] + "index3")
                if index3 + 1 == len(save.DummyList2):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            save.DummyText2 = ""
            s = Engine.engine
            save.DummyText2 += (save.DummyList2[index3] + "index3")
            if index3 + 1 == len(save.DummyList2):
                save.dummyActor.push(save.DummyText2)
save.DummyList3 = []
save.DummyList3.push(i)
save.DummyList3.push(
    n
    - (16 * (len(save.dummyActor) - 2) + 50 + 10)
)
if "KillDialogueOnClick" == save.DummyText3:
    save.DummyPixelType = 6.03
else:
    save.DummyPixelType = 6.02
createRecycledActor(
    getActorType(38),
    save.DummyList3[0],
    save.DummyList3[1], 0
)
return "done"
```

**Uses:** `LANGUAGEfont`, `Language`, `charAt`, `getTextWidth`, `push`, `split`, `substring`  
**Reads:** `DummyList2`, `DummyList3`, `DummyNumber4`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `dummyActor`  
