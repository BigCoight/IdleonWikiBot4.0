# IfmapisEmpty

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [IfmapisEmpty](#ifmapisempty)

---

### IfmapisEmpty

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
len(e) == 0 or "Upgrade_Slots_Left" not in e and (if "UQ1txt" in e then e.UQ1txt == 0 else "UQ2txt" not in e or e.UQ2txt == 0)
```
