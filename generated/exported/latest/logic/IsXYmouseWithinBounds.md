# IsXYmouseWithinBounds

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [IsXYmouseWithinBounds](#isxymousewithinbounds)

---

### IsXYmouseWithinBounds

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`, `i`, `n`

```python
if getMouseX() > e
    and getMouseX() < t
    and getMouseY() > i
    and getMouseY() < n then 1 else 0
```
