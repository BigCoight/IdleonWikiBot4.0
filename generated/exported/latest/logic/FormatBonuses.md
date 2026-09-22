# FormatBonuses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [FormatBonuses](#formatbonuses)

---

### FormatBonuses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`, `n`

```python
if e < 10 and "decay" in t then round(100 * e)
  / 100 else if e < 1 or "add" == t and n < 1 and e < 100 or e < 25 and "decay" == t then round(10 * e)
  / 10 else round(e)
```
