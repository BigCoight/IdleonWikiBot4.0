# ActorEvents_31

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Drawing2](#_event_drawing2)

---

### _event_Drawing2

**Inputs:** `e`, `t`, `i`

**Tables:** `AnimationOffsets[0][*]`, `AnimationOffsets[10]`, `AnimationOffsets[11]`, `AnimationOffsets[12][*]`, `AnimationOffsets[13]`, `AnimationOffsets[1][*]`, `AnimationOffsets[2][*]`, `AnimationOffsets[3][*]`, `AnimationOffsets[4][*]`, `AnimationOffsets[5]`, `AnimationOffsets[6]`, `AnimationOffsets[7][*]`, `AnimationOffsets[8][*]`, `AnimationOffsets[9][*]`

```python
OtherPlayers_entry = save.OtherPlayers[this._HelmetID]
if this.wrapper.enabled and "MapDisplayHelmet{}" != this._HelmetID:
    if "0" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[4][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[4][floor(OtherPlayers_entry.getCurrentFrame()
          + 5)]
    elif "2_" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[7][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[7][floor(OtherPlayers_entry.getCurrentFrame()
          + 18)]
    elif "2a" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[2][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[2][floor(OtherPlayers_entry.getCurrentFrame()
          + 10)]
    elif "2b" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[3][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[3][floor(OtherPlayers_entry.getCurrentFrame()
          + 13)]
    elif "2c" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[9][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[9][floor(OtherPlayers_entry.getCurrentFrame()
          + 13)]
    elif "3" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[0][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[0][floor(OtherPlayers_entry.getCurrentFrame()
          + 6)]
    elif "4" == OtherPlayers_entry.getAnimation():
        this._Xoffset = 0
        this._Yoffset = -5
    elif "1" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[1][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[1][floor(OtherPlayers_entry.getCurrentFrame()
          + 6)]
    elif "Da" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[8][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[8][floor(OtherPlayers_entry.getCurrentFrame()
          + 10)]
    elif "Za" == OtherPlayers_entry.getAnimation():
        this._Xoffset = CustomLists.AnimationOffsets[12][floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = CustomLists.AnimationOffsets[12][floor(OtherPlayers_entry.getCurrentFrame()
          + 7)]
    elif OtherPlayers_entry.getAnimation() >= 5
        and OtherPlayers_entry.getAnimation() <= 14:
        if "5" == OtherPlayers_entry.getAnimation():
            save.DummyList = CustomLists.AnimationOffsets[5]
            save.DummyNumber = 12
        elif "6" == OtherPlayers_entry.getAnimation():
            save.DummyList = CustomLists.AnimationOffsets[6]
            save.DummyNumber = 12
        elif "7" == OtherPlayers_entry.getAnimation():
            save.DummyList = CustomLists.AnimationOffsets[10]
            save.DummyNumber = 21
        elif "8" == OtherPlayers_entry.getAnimation():
            save.DummyList = CustomLists.AnimationOffsets[11]
            save.DummyNumber = 17
        elif "9" == OtherPlayers_entry.getAnimation():
            save.DummyList = CustomLists.AnimationOffsets[13]
            save.DummyNumber = 8
        this._Xoffset = save.DummyList[floor(OtherPlayers_entry.getCurrentFrame())]
        this._Yoffset = save.DummyList[round(OtherPlayers_entry.getCurrentFrame()
          + save.DummyNumber)]
    setXForImage(this._Helmet, 32 + this._Xoffset)
    setYForImage(this._Helmet, this._Yoffset)
    bringImageToFront(this._Helmet)
```

**Uses:** `getAnimation`, `getCurrentFrame`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `OtherPlayers`  
