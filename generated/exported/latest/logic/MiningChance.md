# MiningChance

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MiningChance](#miningchance)

---

### MiningChance

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
PixelHelperActor_entry = save.PixelHelperActor[19]
save.OptionsList[7] = 0
if len(save.PixelHelperActor[14]) != 0:
    for index in range(len(save.PixelHelperActor[14])):
        PixelHelperActor_entry = save.PixelHelperActor[14][index]
        if getMouseX() + getScreenX() + 10 > PixelHelperActor_entry.getX() - PixelHelperActor_entry.getWidth() / 2
            and getMouseX() + getScreenX() - 10 < PixelHelperActor_entry.getX() + PixelHelperActor_entry.getWidth() / 2 * 3
            and getMouseY() + getScreenY() + 10 > PixelHelperActor_entry.getY() - PixelHelperActor_entry.getHeight()
            and getMouseY() + getScreenY() - 10 < PixelHelperActor_entry.getY() + PixelHelperActor_entry.getHeight():
            if not ("Mr_Pigibank" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Mr_Pigibank >= 9999
                or "Grasslands_Gary" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Grasslands_Gary >= 9999
                or "Desert_Davey" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Desert_Davey >= 9999
                or "Telescope" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Telescope >= 9999
                or "Iceland_Irwin" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Iceland_Irwin >= 9999
                or "Postboy_Pablob" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Postboy_Pablob >= 9999
                or "Clown" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Clown >= 9999
                or "Nebula_Neddy" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Nebula_Neddy >= 9999
                or "Lava_Larry" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Lava_Larry >= 9999
                or "Zenelith" == PixelHelperActor_entry.getAnimation()
                and save.NPCdialogue.Zenelith >= 9999):
                save.OptionsList[7] = 1
if save.OptionsList[9] != -1
    and getMouseX() + getScreenX() > save.PixelHelperActor[12].getX() - 4
    and getMouseX() + getScreenX() < save.PixelHelperActor[12].getX() + 253
    and getMouseY() + getScreenY() > save.PixelHelperActor[12].getY() - 17:
    if save.OptionsList[9] == 0
        and getMouseY() + getScreenY() < save.PixelHelperActor[12].getY() + 45:
        save.OptionsList[7] = 2
    elif save.OptionsList[9] == 1
        and getMouseY() + getScreenY() < save.PixelHelperActor[12].getY() + 197:
        if len(save.QuestHelperMenu) <= 1:
            if getMouseY() + getScreenY() < save.PixelHelperActor[12].getY() + 82:
                save.OptionsList[7] = 2
        elif len(save.QuestHelperMenu) <= 2:
            if getMouseY() + getScreenY() < save.PixelHelperActor[12].getY() + 130:
                save.OptionsList[7] = 2
        else:
            save.OptionsList[7] = 2
if save.CurrentMap == 50
    and save.PixelHelperActor[12].ActorEvents_122._Qinfo[2] != 1
    and IsXYmouseWithinBounds(189 - getScreenX(), 587 - getScreenX(), 164 + -75 * RiftStuff("KillroyXtra", 0) - getScreenY(), 370 - getScreenY()) == 1:
    save.OptionsList[7] = 2
if "none" != save.PixelHelperActor[18]
    and save.PixelHelperActor[18].isAlive()
    and IsXYmouseWithinBounds(save.PixelHelperActor[18].getX() - (4 + getScreenX()), save.PixelHelperActor[18].getX() + (384 - getScreenX()), save.PixelHelperActor[18].getY() - (getScreenY() + 22), save.PixelHelperActor[18].getY() + (292 - getScreenY())) == 1:
    save.OptionsList[7] = 2
if not ("Tutorial" in getCurrentSceneName()
    or save.OptionsListAccount[12] != 0
    and save.OptionsListAccount[12] != 1):
    if IsXYmouseWithinBounds(PixelHelperActor_entry.getX() - (8 + getScreenX()), PixelHelperActor_entry.getX() + (252 + 50 * (save.OptionsListAccount[10] + 1)) - getScreenX(), PixelHelperActor_entry.getY() - (getScreenY() + 19), PixelHelperActor_entry.getY() - getScreenY() + (130 + 40 * (save.OptionsListAccount[11] + 1))) == 1
        or IsXYmouseWithinBounds(PixelHelperActor_entry.getX() + -4 - getScreenX(), PixelHelperActor_entry.getX() + -4 - getScreenX() + 30, PixelHelperActor_entry.getY() + (140 + 40 * save.OptionsListAccount[11]) - getScreenY(), PixelHelperActor_entry.getY() + (140 + 40 * save.OptionsListAccount[11]) + 35 - getScreenY()) == 1:
        save.OptionsList[7] = 2
    if PixelHelperActor_entry.ActorEvents_293._GenInfo[6] == 1
        and (IsXYmouseWithinBounds(PixelHelperActor_entry.getX() + 51 - getScreenX(), PixelHelperActor_entry.getX() + 51 - getScreenX() + 75, PixelHelperActor_entry.getY() + (170 + 40 * save.OptionsListAccount[11]) - getScreenY(), PixelHelperActor_entry.getY() + (170 + 40 * save.OptionsListAccount[11]) - getScreenY() + 35) == 1 or IsXYmouseWithinBounds(PixelHelperActor_entry.getX() + (302 + 50 * save.OptionsListAccount[10]) - getScreenX(), PixelHelperActor_entry.getX() + (302 + 50 * save.OptionsListAccount[10]) - getScreenX() + 75, PixelHelperActor_entry.getY() + 31 - getScreenY(), PixelHelperActor_entry.getY() + 31 - getScreenY() + 35) == 1 or IsXYmouseWithinBounds(PixelHelperActor_entry.getX() + (302 + 50 * save.OptionsListAccount[10]) - getScreenX(), PixelHelperActor_entry.getX() + (302 + 50 * save.OptionsListAccount[10]) - getScreenX() + 75, PixelHelperActor_entry.getY() + 95 - getScreenY(), PixelHelperActor_entry.getY() + 95 - getScreenY() + 35) == 1 or IsXYmouseWithinBounds(PixelHelperActor_entry.getX() + 152 - getScreenX(), PixelHelperActor_entry.getX() + 152 - getScreenX() + 75, PixelHelperActor_entry.getY() + (170 + 40 * save.OptionsListAccount[11]) - getScreenY(), PixelHelperActor_entry.getY() + (170 + 40 * save.OptionsListAccount[11]) - getScreenY() + 35) == 1):
        save.OptionsList[7] = 2
if not (save.CurrentMap != 22 and save.CurrentMap != 23):
    save.OptionsList[7] = 3
if save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1:
    save.OptionsList[7] = 0
return 0
```

**Uses:** `IsXYmouseWithinBounds`, `RiftStuff`, `getAnimation`, `getHeight`, `getWidth`, `getX`, `getY`, `isAlive`  
**Reads:** `CurrentMap`, `NPCdialogue`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `QuestHelperMenu`  

**Engine residue:** `engine-behavior`
