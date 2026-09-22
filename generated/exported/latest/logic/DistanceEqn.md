# DistanceEqn

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DistanceEqn](#distanceeqn)

---

### DistanceEqn

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`, `i`, `n`

```python
0.9604339 * max(abs(e - i), abs(t - n)) + 0.397824735 * min(abs(e - i), abs(t - n))
```
