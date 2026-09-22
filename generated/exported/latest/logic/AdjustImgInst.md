# AdjustImgInst

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [width](#width)

---

### width

**Presentation:** the size an image is drawn at, rather than a game rule.

**Inputs:** `t`, `i`

```python
t.set_scaleX(Engine.SCALE * i / 100)
```

**Uses:** `set_scaleX`  

**Engine residue:** `engine-namespace`
