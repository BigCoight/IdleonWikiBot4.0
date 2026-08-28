# playerfitsinshape

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [circle](#circle)

---

### circle

**Inputs:** `t`, `i`, `n`

```
r = str(save.UserInfo[0])
r = str(save.UserInfo[0])
return if DistanceEqn(
    t, n,
    save.OtherPlayers[r].getXCenter(),
    save.OtherPlayers[r].getYCenter()
) < i then "yes" else "no"
```

**Uses:** `DistanceEqn`, `getXCenter`, `getYCenter`  
**Reads:** `OtherPlayers`, `UserInfo`  
