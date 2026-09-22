# Player

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ani](#ani)

---

### ani

```python
t.playerInfoQ612 = []
return cache.DNSM.playerInfoQ612.push(save.OtherPlayers[str(save.UserInfo[0])].getAnimation())
```

**Uses:** `getAnimation`, `push`  
**Reads:** `DummyNumbersStatManager`, `OtherPlayers`, `UserInfo`  
