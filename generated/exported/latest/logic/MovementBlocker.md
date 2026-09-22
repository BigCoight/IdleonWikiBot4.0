# MovementBlocker

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MovementBlocker](#movementblocker)

---

### MovementBlocker

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
e = cache.DNSM
e.CanMove0or1DN = MiningChance()
if save.AttackSelected == -1:
    cache.DNSM.CanMove0or1DN = 1
else:
    e = save.AttackMoveGET
    if e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq != 1:
        cache.DNSM.CanMove0or1DN = 1
    else:
        cache.DNSM.CanMove0or1DN = 0
if not (save.OptionsList[7] == 0 and getMouseY() < 474 or Script.engine.EveryScene._MVMT != 0)
    or save.BlockMovement != 0
    or save.PixelHelperActor[5].ActorEvents_232._GenINFO[68] != 0
    or isTransitioning() == 1
    or save.MenuType != 0
    and (save.MenuType != 6 or save.PixelHelperActor[1].ActorEvents_116._AttackQty != 0 and cache.DNSM.CanMove0or1DN != 1)
    or save.OptionsList[18] == 1
    or save.MenuType2 != 0
    or len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56]) > 0
    and (save.NONdummies[32] == 1 and IsXYmouseWithinBounds(0, 64, 450, 500) == 1 or save.NONdummies[32] == 0 and (IsXYmouseWithinBounds(0, 64, 430, 480) == 1 or IsXYmouseWithinBounds(0, 960, 453, 477) == 1))
    or "N" != save.PixelHelperActor[9].ActorEvents_498._GenINFO[65]
    and IsXYmouseWithinBounds(save.PixelHelperActor[9].ActorEvents_498._GenINFO[66], save.PixelHelperActor[9].ActorEvents_498._GenINFO[66] + 107, 417, 446) == 1
    or save.PixelHelperActor[9].ActorEvents_498._GenINFO[10] == 1
    or save.PixelHelperActor[25].ActorEvents_670._GenINFO[55] == 1
    or save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1:
    return 0
elif save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] == 0.5:
    return if getMouseY() + getScreenY() > save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[6][1]
      - 45
        and getMouseY() + getScreenY() < save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[6][1]
          + -1
        and getMouseX() + getScreenX() > save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[6][0]
          - 56
        and getMouseX() + getScreenX() < save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[6][0]
          + 159 - 56 then 0 else 1
elif save.PixelHelperActor[7].ActorEvents_340._GenINFO[11] != -1:
    if save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1
        and IsXYmouseWithinBounds(save.PixelHelperActor[7].ActorEvents_340._GenINFO[10][0] - 10 - getScreenX(), save.PixelHelperActor[7].ActorEvents_340._GenINFO[10][0] + 253 - getScreenX(), save.PixelHelperActor[7].ActorEvents_340._GenINFO[10][1] - 10 - getScreenY(), save.PixelHelperActor[7].ActorEvents_340._GenINFO[10][1] + 150 - getScreenY()) == 1
        or save.PixelHelperActor[7].ActorEvents_340._GenINFO[57] == 0
        and IsXYmouseWithinBounds(261, 699, 55, 117) == 1
        or IsXYmouseWithinBounds(749, 868, 0, 57) == 1
        or IsXYmouseWithinBounds(94, 225, 0, 70) == 1:
        return 0
    elif save.PixelHelperActor[7].ActorEvents_340._GenINFO[64] != -1:
        e = cache.DNSM
        e.CanMove0or1DN2 = min(
            768,
            max(
                5,
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[64])][6].getXCenter()
                - getScreenX() - 93
            )
        )
        e = cache.DNSM
        e.CanMove0or1DN3 = min(
            375,
            max(
                5,
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[64])][6].getYCenter()
                - getScreenY() - 165
            )
        )
        return if IsXYmouseWithinBounds(
            cache.DNSM.CanMove0or1DN2 - 7, cache.DNSM.CanMove0or1DN2
            + 220, cache.DNSM.CanMove0or1DN3, cache.DNSM.CanMove0or1DN3 + 100
        ) == 1 then 0 else 1
    else:
        return 1
elif save.PixelHelperActor[7].ActorEvents_340._UIinventoryOn8[11] == 1:
    e = cache.DNSM
    e.CanMove0or1DN2 = max(
        save.PixelHelperActor[7].ActorEvents_340._GenINFO[31][0] - 95, 5
    ) - getScreenX()
    e = cache.DNSM
    e.CanMove0or1DN3 = max(
        save.PixelHelperActor[7].ActorEvents_340._GenINFO[31][1] - 80, 5
    ) - getScreenY()
    return if IsXYmouseWithinBounds(
        cache.DNSM.CanMove0or1DN2
        + -25, cache.DNSM.CanMove0or1DN2
        + 174, cache.DNSM.CanMove0or1DN3
        + -7, cache.DNSM.CanMove0or1DN3 + 84
    ) == 1 then 0 else 1
elif save.PixelHelperActor[7].ActorEvents_340._UIinventoryOn8[18] == 1
    and IsXYmouseWithinBounds(0, 120, 0, 60) == 1
    and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
    and save.MenuType2 == 0
    and save.PixelHelperActor[7].ActorEvents_340._UIinventoryOn8[15] == 0
    or len(save.PixelHelperActor[9].ActorEvents_498._GenINFO[79]) > 0
    or save.PixelHelperActor[23].ActorEvents_577._UIinventory13On[14] == 1
    and IsXYmouseWithinBounds(save.PixelHelperActor[23].ActorEvents_577._GenINFO[12][0] + -25, save.PixelHelperActor[23].ActorEvents_577._GenINFO[12][0] + 228, save.PixelHelperActor[23].ActorEvents_577._GenINFO[12][1] + -25, save.PixelHelperActor[23].ActorEvents_577._GenINFO[12][1] + 228) == 1
    or save.PixelHelperActor[23].ActorEvents_577._UIinventory13On[16] == 1
    and IsXYmouseWithinBounds(save.PixelHelperActor[23].ActorEvents_577._GenINFO[13][0] + -25, save.PixelHelperActor[23].ActorEvents_577._GenINFO[13][0] + 228, save.PixelHelperActor[23].ActorEvents_577._GenINFO[13][1] + -25, save.PixelHelperActor[23].ActorEvents_577._GenINFO[13][1] + 228) == 1
    or save.PixelHelperActor[8].ActorEvents_481._GenINFO[90] != -1:
    return 0
else:
    return 1
```

**Uses:** `IsXYmouseWithinBounds`, `MiningChance`, `getXCenter`, `getYCenter`  
**Reads:** `AttackMoveGET`, `AttackSelected`, `BlockMovement`, `CustomLists`, `DNSM`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsList`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`
