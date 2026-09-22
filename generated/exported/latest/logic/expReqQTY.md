# expReqQTY

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [expReqQTY](#expreqqty)

---

### expReqQTY

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
if e == 0:
    return (15 + pow(t, 1.9) + 11 * t)
      * pow(1.208 - min(0.164, 0.215 * t / (t + 100)), t)
      - 15
elif e == 2:
    return (15 + pow(t, 2) + 13 * t)
      * pow(1.225 - min(0.114, 0.135 * t / (t + 50)), t)
      - 26
elif e == 8:
    return if t < 71 then ((10 + pow(t, 2.81) + 4 * t)
      * pow(1.117 - 0.135 * t / (t + 5), t)
      - 6) * (1 + pow(t, 1.72) / 300) else ((10 + pow(t, 2.81) + 4 * t)
      * pow(1.003, t) - 6) / 2.35 * (1
      + pow(t, 1.72) / 300)
elif e == 9:
    return (15 + pow(t, 1.3) + 6 * t)
      * pow(1.17 - min(0.07, 0.135 * t / (t + 50)), t)
      - 26
elif e == 19:
    return (25 + pow(t, 2.3) + 30 * t)
      * pow(1.25 - min(0.18, 0.115 * t / (t + 40)), t)
      - 30
else:
    return (15 + pow(t, 2) + 15 * t)
      * pow(1.225 - min(0.18, 0.135 * t / (t + 50)), t)
      - 30
```
