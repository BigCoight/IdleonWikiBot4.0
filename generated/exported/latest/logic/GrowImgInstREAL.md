# GrowImgInstREAL

25 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Back In](#back-in)
- [Back InOut](#back-inout)
- [Back Out](#back-out)
- [Bounce InOut](#bounce-inout)
- [Bounce Out](#bounce-out)
- [Normal In](#normal-in)
- [Normal Out](#normal-out)
- [OriginBotCenter](#originbotcenter)
- [OriginBotLeft](#originbotleft)
- [OriginBotLowCenter](#originbotlowcenter)
- [OriginBotMidCenter](#originbotmidcenter)
- [OriginCentered](#origincentered)
- [OriginCenterLeft](#origincenterleft)
- [OriginCenterRight](#origincenterright)
- [OriginCrops](#origincrops)
- [OriginLeftCenterBotCenter](#originleftcenterbotcenter)
- [OriginLeftMidCenter](#originleftmidcenter)
- [OriginTopCentered](#origintopcentered)
- [OriginTopCentered2](#origintopcentered2)
- [RepositionImgInst_BotCenter](#repositionimginst_botcenter)
- [RepositionImgInst_BotMidCenter](#repositionimginst_botmidcenter)
- [RepositionImgInst_BotRight](#repositionimginst_botright)
- [RepositionImgInst_Centered](#repositionimginst_centered)
- [Strong In](#strong-in)
- [Strong Out](#strong-out)

---

### Back In

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.backIn)
```

### Back InOut

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.backInOut)
```

### Back Out

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.backOut)
```

### Bounce InOut

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.elasticInOut)
```

### Bounce Out

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.elasticOut)
```

### Normal In

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.quadIn)
```

### Normal Out

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.quadOut)
```

### OriginBotCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / Engine.SCALE)
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginBotLeft

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e, 0,
    round(e.get_height() / Engine.SCALE / Engine.SCALE)
)
```

**Uses:** `get_height`  

**Engine residue:** `engine-namespace`

### OriginBotLowCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / (1.1 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginBotMidCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / (1.3 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginCentered

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / (2 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginCenterLeft

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e, 0,
    round(e.get_height() / Engine.SCALE / (2 * Engine.SCALE))
)
```

**Uses:** `get_height`  

**Engine residue:** `engine-namespace`

### OriginCenterRight

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    e.get_width() / Engine.SCALE / Engine.SCALE,
    round(e.get_height() / Engine.SCALE / (2 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginCrops

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / (4 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginLeftCenterBotCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (4 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / (1.3 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginLeftMidCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (4 * Engine.SCALE)),
    round(e.get_height() / Engine.SCALE / (2 * Engine.SCALE))
)
```

**Uses:** `get_height`, `get_width`  

**Engine residue:** `engine-namespace`

### OriginTopCentered

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)), 0
)
```

**Uses:** `get_width`  

**Engine residue:** `engine-namespace`

### OriginTopCentered2

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
setOriginForImage(
    e,
    round(e.get_width() / Engine.SCALE / (2 * Engine.SCALE)), 3
)
```

**Uses:** `get_width`  

**Engine residue:** `engine-namespace`

### RepositionImgInst_BotCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
Engine.SCALE == 1
    and setXForImage(e, round(e.get_x()
      / Engine.SCALE - e.get_width()
      / Engine.SCALE / 4 * 3)), setYForImage(e, round(e.get_y()
      / Engine.SCALE - e.get_height()
      / Engine.SCALE / 2 * 3))
```

**Uses:** `get_height`, `get_width`, `get_x`, `get_y`  

**Engine residue:** `engine-namespace`

### RepositionImgInst_BotMidCenter

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
Engine.SCALE == 1
    and setXForImage(e, round(e.get_x()
      / Engine.SCALE - e.get_width()
      / Engine.SCALE / 4 * 3)), setYForImage(e, round(e.get_y()
      / Engine.SCALE - e.get_height()
      / Engine.SCALE / 2.6 * 3))
```

**Uses:** `get_height`, `get_width`, `get_x`, `get_y`  

**Engine residue:** `engine-namespace`

### RepositionImgInst_BotRight

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
Engine.SCALE == 1
    and setXForImage(e, round(e.get_x()
      / Engine.SCALE - e.get_width()
      / Engine.SCALE / 4 * 3)), setYForImage(e, round(e.get_y()
      / Engine.SCALE - e.get_height()
      / Engine.SCALE / 2.4 * 3))
```

**Uses:** `get_height`, `get_width`, `get_x`, `get_y`  

**Engine residue:** `engine-namespace`

### RepositionImgInst_Centered

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`

```python
Engine.SCALE == 1
    and setXForImage(e, round(e.get_x()
      / Engine.SCALE - e.get_width()
      / Engine.SCALE / 4 * 3)), setYForImage(e, round(e.get_y()
      / Engine.SCALE - e.get_height()
      / Engine.SCALE / 4 * 3))
```

**Uses:** `get_height`, `get_width`, `get_x`, `get_y`  

**Engine residue:** `engine-namespace`

### Strong In

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.expoIn)
```

### Strong Out

**Presentation:** the game's animation easing curves, rather than a game rule.

**Inputs:** `e`, `t`, `i`, `n`

```python
growImageTo(e, Engine.SCALE * t / 100, Engine.SCALE * i / 100, n, Easing.expoOut)
```
