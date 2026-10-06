# afkAttackBonses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [afkAttackBonses](#afkattackbonses)

---

### afkAttackBonses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
cache.DNSM.SuffixDN1 = 0
cache.DNSM.SuffixDN2 = 1
if null != save.AttackLoadout:
    for index in range(len(save.AttackLoadout)):
        cache.DNSM.SuffixDN1 = index
        for temp in range(len(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)])):
            if "Null" != save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp]
                and null != save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp]
                and "null" != save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp]:
                o = save.AttackMoveGET
                m = str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])])
                if t == o[m].AFKactivity:
                    o = save.AttackMoveGET
                    m = str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])])
                    if o[m][e] != 1:
                        o = cache.DNSM
                        m = cache.DNSM.SuffixDN2
                        temp = m
                            * save.AttackMoveGET[str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])])][e]
                            * (
                                1
                                + min(
                                    1,
                                    save.SkillLevels[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])]
                                    / (
                                        save.SkillLevels[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])]
                                          + 100
                                    )
                                )
                            )
                        o.SuffixDN2 = temp
    return if "D" == e then if t == 0 then cache.DNSM.SuffixDN2
        * (
            1
            + (
                min(Talent(1, 624 = ATTACKS ON SIMMER), 25)
                + min(cache.DNSM.AlchBubbles.AttackAfk, 25)
            ) / 100
        )
        * (
            1
            + (
                Talent(2, 18 = TWO PUNCH MAN)
                + Talent(1, 33 = TRIPLE JAB)
                + Talent(1, 93 = DOUBLE STRIKE)
                + Talent(1, 274 = HAVE ANOTHER!)
                + Talent(1, 304 = HAVE ANOTHER... AGAIN!)
            ) / 100
        )
        else cache.DNSM.SuffixDN2
        * (1 + min(Talent(1, 624 = ATTACKS ON SIMMER), 25) / 100)
        else cache.DNSM.SuffixDN2
return 1
```

**Uses:** `Talent`  
**Reads:** `AttackLoadout`, `AttackMoveGET`, `CustomLists`, `DNSM`, `SkillLevels`  
