# PlayerSPDname

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PlayerSPDname](#playerspdname)

---

### PlayerSPDname

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if e == save.UserInfo[0]:
    return PlayerSpeed()
return if e in save.OtherPlayers then 13
    * min(
        PlayerSpeed() + 0.4,
        min(2, 1 + save.OtherPlayers[e].ActorEvents_20._Pinfo[1][4] / 400)
    )
    else PlayerSpeed()
```

**Uses:** `PlayerSpeed`  
**Reads:** `OtherPlayers`, `UserInfo`  
