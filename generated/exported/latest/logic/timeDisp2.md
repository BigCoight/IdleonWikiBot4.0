# timeDisp2

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [timeDisp2](#timedisp2)

---

### timeDisp2

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
value = round(floor(e / 3600) - 24 * floor(e / 86400))
value2 = round(floor(e / 60) - 60 * floor(e / 3600))
if Language() == 0:
    return if e >= 0 then round(floor(e / 86400))
      + "_Jours_" + value + "_h_" + value2
      + "_min_" else "0_Jours_0_h_0_min"
elif Language() == 1:
    return if e >= 0 then round(floor(e / 86400))
      + "_Tage_" + value + "h_" + value2
      + "min_" else "0_Tage_0h_0min"
elif e >= 0:
    return round(floor(e / 86400)) + "days_" + value + "hr_" + value2 + "min_"
else:
    return "0days_0hr_0min"
```

**Uses:** `Language`  
