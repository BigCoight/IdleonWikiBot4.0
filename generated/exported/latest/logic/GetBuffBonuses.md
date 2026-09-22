# GetBuffBonuses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GetBuffBonuses](#getbuffbonuses)

---

### GetBuffBonuses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
if e in save.PixelHelperActor[2].ActorEvents_167._BuffIDsOn:
    if e == 615:
        return 1
    elif e == 46:
        return if (
            save.CharacterClass == 4
            or save.CharacterClass == 5
        )
            and GetBuffBonuses(45, 1) > 0
            then Talent(t, e) else 0
    else:
        return Talent(t, e)
else:
    return 0
```

**Uses:** `GetBuffBonuses`, `Talent`  
**Reads:** `CharacterClass`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`
