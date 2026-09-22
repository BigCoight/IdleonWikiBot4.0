# GuildBonuses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GuildBonuses](#guildbonuses)

---

### GuildBonuses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
ArbitraryCode5Inputs(
    str(CustomLists.GuildBonuses[floor(e)][6]),
    CustomLists.GuildBonuses[floor(e)][4],
    CustomLists.GuildBonuses[floor(e)][5],
    save.GuildTasks[0][floor(e)], 0, 0
)
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CustomLists`, `GuildTasks`  
