# linesofText

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [linesofText](#linesoftext)

---

### linesofText

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter), `t` (read, then reused as a counter)

```python
i = Engine.engine
n = []
i.gameAttributes.dummyActor = n
Engine.engine.gameAttributes.DummyList3 = t
Engine.engine.gameAttributes.DummyText2 = ""
Engine.engine.gameAttributes.DummyList = e.split("temp")
Engine.engine.gameAttributes.DummyNumber4 = 0
if Language() >= 3:
    for index in range(len(e)):
        if save.DummyList3[3].getTextWidth(save.DummyText2 + e.charAt(index)) / Engine.SCALE < save.DummyList3[0]:
            if "@" == e.charAt(index):
                save.dummyActor.push(save.DummyText2)
                Engine.engine.gameAttributes.DummyText2 = ""
            else:
                i = Engine.engine
                i.gameAttributes.DummyText2 = save.DummyText2 + e.charAt(index)
                if index + 1 == len(e):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            Engine.engine.gameAttributes.DummyText2 = ""
            n = Engine.engine
            n.gameAttributes.DummyText2 = save.DummyText2 + e.charAt(index)
            if index + 1 == len(e):
                save.dummyActor.push(save.DummyText2)
else:
    for r in range(len(save.DummyList)):
        Engine.engine.gameAttributes.DummyNumber3 = r
        i = Engine.engine
        n = str(save.DummyList[floor(save.DummyNumber3 + save.DummyNumber4)])
        i.gameAttributes.DummyText3 = n
        Engine.engine.gameAttributes.DummyNumber2 = 0
        if save.DummyList3[3].getTextWidth(save.DummyText3) / Engine.SCALE > save.DummyList3[0]:
            r = 0
            while r < (floor(save.DummyList3[3].getTextWidth(save.DummyText3) / Engine.SCALE / save.DummyList3[0]) + 1):
                r += 1
                n = 0
                temp = round(
                    len(save.DummyText3)
                    - save.DummyNumber2
                )
                while n < temp:
                    i = n++
                    if save.DummyList3[3].getTextWidth(save.DummyText3.substring(floor(save.DummyNumber2), floor(save.DummyNumber2 + (i + 1)))) / Engine.SCALE > save.DummyList3[0] - 1:
                        n = save.DummyList
                        temp = floor(save.DummyNumber3)
                        n.splice(
                            temp, 0,
                            (
                                save.DummyText3.substring(
                                    floor(save.DummyNumber2),
                                    floor(save.DummyNumber2 + i)
                                ) + "-"
                            )
                        )
                        n = Engine.engine
                        n.gameAttributes.DummyNumber3 = save.DummyNumber3 + 1
                        n = Engine.engine
                        n.gameAttributes.DummyNumber2 = save.DummyNumber2 + i
                        n = Engine.engine
                        n.gameAttributes.DummyNumber4 = save.DummyNumber4 + 1
                        break
                    if i == round(len(save.DummyText3) - save.DummyNumber2) - 1:
                        save.DummyList[floor(save.DummyNumber3)] = save.DummyText3.substring(floor(save.DummyNumber2), floor(save.DummyNumber2
                          + i))
    for r in range(len(save.DummyList)):
        if save.DummyList3[3].getTextWidth(save.DummyText2) / Engine.SCALE < save.DummyList3[0] + 6:
            i = Engine.engine
            n = floor(
                (
                    save.DummyList3[0] + 6
                    - save.DummyList3[3].getTextWidth(save.DummyText2) / Engine.SCALE
                ) / 6.6
            )
            i.gameAttributes.DummyNumber = n
            if "@" == save.DummyList[r]:
                save.dummyActor.push(save.DummyText2)
                Engine.engine.gameAttributes.DummyText2 = ""
            else:
                if save.DummyList3[3].getTextWidth(save.DummyText2) / Engine.SCALE + save.DummyList3[3].getTextWidth(str(save.DummyList[r])) / Engine.SCALE < save.DummyList3[0] + 10:
                    n = Engine.engine
                    n.gameAttributes.DummyText2 = save.DummyText2 + (
                        save.DummyList[r] + "temp"
                    )
                else:
                    save.dummyActor.push(save.DummyText2)
                    Engine.engine.gameAttributes.DummyText2 = ""
                    n = Engine.engine
                    n.gameAttributes.DummyText2 = str(save.DummyList3[2])
                      + save.DummyText2 + save.DummyList[r]
                      + "temp"
                if r + 1 == len(save.DummyList):
                    save.dummyActor.push(save.DummyText2)
        else:
            save.dummyActor.push(save.DummyText2)
            Engine.engine.gameAttributes.DummyText2 = ""
            n = Engine.engine
            n.gameAttributes.DummyText2 = str(save.DummyList3[2])
              + save.DummyText2 + save.DummyList[r]
              + "temp"
            if r + 1 == len(save.DummyList):
                save.dummyActor.push(save.DummyText2)
return save.dummyActor
```

**Uses:** `Language`, `charAt`, `getTextWidth`, `push`, `splice`, `split`, `substring`  
**Reads:** `DummyList`, `DummyList3`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyText2`, `DummyText3`, `dummyActor`  

**Engine residue:** `engine-namespace`, `post-increment`, `uncounted-loop`
