# ActorEvents_262

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Drawing](#_event_drawing)

---

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `SpelunkChapters[*]`, `SpelunkChapters[*][*][0]`

```python
if this.wrapper.enabled:
    if "DiceB" == this._Textorama:
        graphics.setFont(getFont(108))
        graphics.drawString(
            "MUST_ROLL;" + this._NumberZzz
            + "+", round(17.5 - graphics.font.getTextWidth("MUST_ROLL;"
              + this._NumberZzz + "+") / Engine.SCALE
              / 2), 19
        )
    if not ("Nuke" != this._Textorama
        and "Victory" != this._Textorama
        and "Defeat" != this._Textorama
        or save.PixelHelperActor[22].ActorEvents_548._GenINFO[10] != -1
        or save.MenuType2 == 98):
        recycleActor(this.actor)
    if "PetNew" == this._Textorama or "PetShiny" == this._Textorama:
        if not (save.MenuType2 == 38
            and save.PixelHelperActor[22].ActorEvents_548._GenINFO[8] == 0):
            recycleActor(this.actor)
    elif "Deadcell" == this._Textorama:
        if not (save.MenuType2 == 38
            and (this._Animation != 0 or save.PixelHelperActor[22].ActorEvents_548._GenINFO[8] == 3 and save.PixelHelperActor[22].ActorEvents_548._GenINFO[54] == 0)
            and (this._Animation != 1.1 and this._Animation != 1.2 or save.PixelHelperActor[22].ActorEvents_548._GenINFO[8] == 0)):
            recycleActor(this.actor)
    elif "SpelunkRead" == this._Textorama:
        graphics.alpha = 100 * this._ImgInst.get_alpha() / 100
        graphics.setFont(getFont(724))
        graphics.drawString(
            "深",
            round(this._ImgInst.get_x() / Engine.SCALE - 60),
            round(this._ImgInst.get_y() / Engine.SCALE - 7)
        )
        graphics.setFont(getFont(109))
        this._DummyText = "+" + round(this._NumberZzz)
          + "_Lv._" + StringTools.replace(StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.SpelunkChapters[floor(this._Animation)][round(len(CustomLists.SpelunkChapters[floor(this._Animation)]) - (this._dn3 + 1))][0]), "{", ""), "+", ""), "%", ""), "}x", "")
        graphics.drawString(
            str(this._DummyText.split("|")[0]),
            round(
                this._ImgInst.get_x() / Engine.SCALE + 14
                - graphics.font.getTextWidth(str(this._DummyText.split("|")[0]))
                  / Engine.SCALE / 2
            ),
            round(this._ImgInst.get_y() / Engine.SCALE + 6)
        )
        graphics.drawString(
            str(this._DummyText.split("|")[1]),
            round(
                this._ImgInst.get_x() / Engine.SCALE + 14
                - graphics.font.getTextWidth(str(this._DummyText.split("|")[1]))
                  / Engine.SCALE / 2
            ),
            round(this._ImgInst.get_y() / Engine.SCALE + 22)
        )
        graphics.alpha = 1
    elif "Fishycage" == this._Textorama:
        graphics.alpha = 100 * this._ImgInst.get_alpha() / 100
        graphics.setFont(getFont(360))
        graphics.drawString(
            "推",
            round(this._ImgInst.get_x() / Engine.SCALE),
            round(this._ImgInst.get_y() / Engine.SCALE)
        )
        graphics.drawString(
            "接",
            round(this._ImgInst.get_x() / Engine.SCALE + 8),
            round(this._ImgInst.get_y() / Engine.SCALE + 6)
        )
        graphics.drawString(
            "掘晚",
            round(this._ImgInst.get_x() / Engine.SCALE + 37),
            round(this._ImgInst.get_y() / Engine.SCALE + 7)
        )
        graphics.drawString(
            str(NotateNumber(this._NumberZzz, "Big")),
            round(
                this._ImgInst.get_x() / Engine.SCALE + 74
                - graphics.font.getTextWidth(str(NotateNumber(this._NumberZzz, "Big")))
                  / Engine.SCALE / 2
            ),
            round(this._ImgInst.get_y() / Engine.SCALE + 16)
        )
        graphics.alpha = 1
```

**Uses:** `NotateNumber`, `drawString`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `setFont`, `split`  
**Reads:** `CustomLists`, `MenuType2`, `PixelHelperActor`  
