# LimbRotation

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [LimbRotation](#limbrotation)

---

### LimbRotation

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`, `i`

```python
cache.DNSM.XYrotList = []
cache.DNSM.XYrotList.push(round(Math.cos(0.01745329251994278 * (e + t))
  * (i + save.DummyNumber4) - Math.cos(0.01745329251994278 * e)
  * i))
cache.DNSM.XYrotList.push(round(-1
  * (Math.sin(0.01745329251994278 * (e + t))
  * (i + save.DummyNumber4) - Math.sin(0.01745329251994278 * e)
  * i)))
return cache.DNSM.XYrotList
```

**Uses:** `push`  
**Reads:** `DummyNumber4`, `DummyNumbersStatManager`  
