# addImgInst

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [addImgInst](#addimginst)

---

### addImgInst

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
cache.DNSM.InstaceImgZz = new BitmapWrapper(new Bitmap(getExternalImage(e)))
cache.DNSM.InstaceImgZz.set_scaleY(
    100 * Engine.SCALE / 100
)
cache.DNSM.InstaceImgZz.set_scaleX(
    100 * Engine.SCALE / 100
)
return cache.DNSM.InstaceImgZz
```

**Uses:** `set_scaleX`, `set_scaleY`  
**Reads:** `DummyNumbersStatManager`  
