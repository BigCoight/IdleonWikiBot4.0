# AutoRespawnTime

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AutoRespawnTime](#autorespawntime)

---

### AutoRespawnTime

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if Talent(1, 615 = BORED TO DEATH) == 0 then 600
    / (1 + min(50, max(0, cache.DNSM.BoxRewards.SelfHeal) / 100))
    else max(
        Talent(1, 615 = BORED TO DEATH)
        / (1 + min(50, max(0, cache.DNSM.BoxRewards.SelfHeal)) / 100), 100
    )
```

**Uses:** `Talent`  
**Reads:** `DNSM`  
