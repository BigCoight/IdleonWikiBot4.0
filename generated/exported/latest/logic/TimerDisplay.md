# TimerDisplay

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [TimerDisplay](#timerdisplay)

---

### TimerDisplay

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
value = round(floor(e / 60) - 60 * floor(e / 3600))
value2 = round(round(e) - 60 * floor(e / 60))
if Language() == 0:
    return if e >= 0 then round(floor(e / 3600))
      + "h_" + value + "min_" + value2
      + "s" else "0_h_0_min_0_s"
elif Language() == 1:
    return if e >= 0 then round(floor(e / 3600))
      + "h_" + value + "min_" + value2
      + "sek" else "0h_0min_0sek"
elif e >= 0:
    return round(floor(e / 3600)) + "hr_" + value + "min_" + value2 + "sec"
else:
    return "0hr_0min_0sec"
```

**Uses:** `Language`  
