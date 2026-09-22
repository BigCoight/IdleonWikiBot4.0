# PetSetInfo

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PetSetInfo](#petsetinfo)

---

### PetSetInfo

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
if e == 999
    then if round(save.OptionsListAccount[351]) == 0
    then str(str(CustomLists.CompanionSetsInfo[0][0]).split("|")[2]).split(",")[floor(t)]
    else str(str(CustomLists.CompanionSetsInfo[0][0]).split("|")[0]).split(",")[floor(t)]
    else str(str(CustomLists.CompanionSetsInfo[0][0]).split("|")[floor(e)]).split(",")[floor(t)]
```

**Uses:** `split`  
**Reads:** `CustomLists`, `OptionsListAccount`  
