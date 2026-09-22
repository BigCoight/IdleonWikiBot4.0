# Talent

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Talent](#talent)

---

### Talent

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
if save.SkillLevels[floor(t)] <= 0:
    return 0
elif Dungon() > 0:
    return if e == 1
        then ArbitraryCode5Inputs(
            str(CustomLists.TalentDescriptions[floor(t)][1][2]),
            CustomLists.TalentDescriptions[floor(t)][1][0],
            CustomLists.TalentDescriptions[floor(t)][1][1], 50, 0, 0
        )
        else ArbitraryCode5Inputs(
            str(CustomLists.TalentDescriptions[floor(t)][1][5]),
            CustomLists.TalentDescriptions[floor(t)][1][3],
            CustomLists.TalentDescriptions[floor(t)][1][4], 50, 0, 0
        )
elif e == 1:
    return ArbitraryCode5Inputs(
        str(CustomLists.TalentDescriptions[floor(t)][1][2]),
        CustomLists.TalentDescriptions[floor(t)][1][0],
        CustomLists.TalentDescriptions[floor(t)][1][1],
        RunCodeOfTypeXforThingY("AllTalentLV", str(t))
        + save.SkillLevels[floor(t)], 0, 0
    )
else:
    return ArbitraryCode5Inputs(
        str(CustomLists.TalentDescriptions[floor(t)][1][5]),
        CustomLists.TalentDescriptions[floor(t)][1][3],
        CustomLists.TalentDescriptions[floor(t)][1][4],
        RunCodeOfTypeXforThingY("AllTalentLV", str(t))
        + save.SkillLevels[floor(t)], 0, 0
    )
```

**Uses:** `ArbitraryCode5Inputs`, `Dungon`, `RunCodeOfTypeXforThingY`  
**Reads:** `CustomLists`, `SkillLevels`  
