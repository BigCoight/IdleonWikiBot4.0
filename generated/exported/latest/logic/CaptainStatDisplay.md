# CaptainStatDisplay

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CaptainStatDisplay](#captainstatdisplay)

---

### CaptainStatDisplay

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
if e >= 0 and save.Captains[floor(e)][round(1 + t)] >= 0:
    cache.DNSM.CaptnIDd = CustomLists.CaptainBonuses[floor(save.Captains[floor(e)][round(1
      + t)])][3]
    return StringTools.replace(
        str(cache.DNSM.CaptnIDd), "{",
        str(
            round(
                save.Captains[floor(e)][3]
                * save.Captains[floor(e)][round(5 + t)] * 10
            ) / 10
        )
    )
return ""
```

**Reads:** `Captains`, `CustomLists`, `DNSM`  
