# AchieveStatus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AchieveStatus](#achievestatus)

---

### AchieveStatus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if save.AchieveReg[floor(e)] == -1:
    if e in (4, 27, 37, 44, 107, 109, 117):
        return 5
    elif e == 108:
        return 10
    elif e == 99 or e == 104 or e == 112:
        return 20
    else:
        return 1
else:
    return 0
```

**Reads:** `AchieveReg`  
