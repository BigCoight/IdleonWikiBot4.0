# Issue 2: Sailing EXP ignores every Sailing EXP bonus

Build read: 1.27a. Read from the code; not tried in the running game. Not posted.

## Sailing: the Sailing EXP multiplier is never applied (1.27a)

**What the game says.** The Skills screen shows a Sailing EXP multiplier, and Skillium Fancyson says "}x higher EXP gain for all skills, except Research and W7 Skill 3!"

**What it does.** When a boat brings its loot, the EXP is multiplied by the smaller of 1 and the multiplier:

```
giveEXP(13, CaptainEXPgain(island) * min(1, SailingExpMulti))
```

`SailingExpMulti` starts at 1 and only grows, so the smaller of the two is always 1. These bonuses are shown and do nothing for Sailing EXP:

```
SailingExpMulti = AllSkillxpMULTI                 Skillium Fancyson, Extreme Resources card set, Whale companion, Meritocracy
                * (1 + (talent 326 + Sailing EXP vial + the 10-a-level merit + Rift Skill Mastery
                        + Skilley Skillet + vault upgrade 66) / 100)
```

The captain's own EXP is added before this and does not use the multiplier.

**The fix.** Take the larger of the two:

```
giveEXP(13, CaptainEXPgain(island) * max(1, SailingExpMulti))
```

**Where.** `ActorEvents_577`, `_event_Sailing`, right after the captain's EXP is added; `SailingExpMulti` in `Sailing`; the shown multiplier in `ActorEvents_116`, `_event_SkillsInfo`.

## Skillium Fancyson: three more skills are left out (1.27a)

**What the game says.** All skills except Research and W7 Skill 3.

**What it does.** Smithing, Alchemy and Construction do not read the multiplier (`AllSkillxpMULTI`) either. The Extreme Resources card set, the Whale companion and the Meritocracy bonus share it, so they leave out the same skills.

**The fix.** Multiply `SmithingEXPmulti`, `ExpMulti(5)` and the construction board's EXP by `AllSkillxpMULTI`, or name the three in the text.
