# EXPconverter

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [EXPconverter](#expconverter)

---

### EXPconverter

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if e == 0
    then if save.OptionsList[30] > 0
    then (
        Talent(1, 626 = EXP CONVERTER)
        + cache.DNSM.AlchVials.ClassEXPconvert
    )
    * (1 + CardBonus(22 = +{% EXP Conversion from Talent) / 100)
    * (
        1
        + (max(Talent(1, 630 = CONVERT BETTER DARNIT!), 1) - 1)
        * (
            save.Lv0[floor(save.OptionsList[30])] / 5
        )
    )
    / 100
    else (
        Talent(1, 626 = EXP CONVERTER)
        + cache.DNSM.AlchVials.ClassEXPconvert
    )
    * (1 + CardBonus(22 = +{% EXP Conversion from Talent) / 100)
    * max(Talent(1, 630 = CONVERT BETTER DARNIT!), 1) / 100 else 1
```

**Uses:** `CardBonus`, `Talent`  
**Reads:** `DNSM`, `Lv0`, `OptionsList`  
