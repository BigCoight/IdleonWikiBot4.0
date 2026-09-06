# Trigg

2 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [cos](#cos)
- [sin](#sin)

---

### cos

**Inputs:** `t`, `i`

```python
Math.cos(
    (save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0] + t / i * 360)
      * i * 0.01745329251994278
)
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### sin

**Inputs:** `t`, `i`

```python
Math.sin(
    (save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0] + t / i * 360)
      * i * 0.01745329251994278
)
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`
