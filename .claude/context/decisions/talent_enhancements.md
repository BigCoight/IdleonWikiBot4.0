# Talent enhancements: grants by tier, and enhancement marks

Agreed with the maintainer, 2026-10-21. Measured on 1.23 (bundle `a2657944c1f9`).

## 1. A grant records the argument of the rule it came through

`TalentEnh(t)` is one rule: its `-1` branch tests every enhancement, and each
caller passes the enhanced talent (`AFKgainrates` 79, `CookingR("CookingSPEED")`
146, `SkillStats("AllSkillxpz")` 35 and 536). `StatBonusRepo` expanded the whole
rule for every caller, so the four talent terms of the branch (35, 49, 79, 536)
landed on all 12 stats, and the live page listed the ten AFK, Cooking Speed and
Skill EXP stats under Lucky Charms, Sleepin' On The Job and Green Tube.

- `StatBonusGrant.via_argument`: the argument of the term that included the
  `via` rule, read from that term; "" where it has none. Generic, not
  talent-specific.
- The talent subject keeps a grant through an enhancement only when its talent
  is the argument's talent or its enhancer (`TalentEnhancementThresholdFacts`).
  Filtering stays in the subject; the repository records, it does not judge.

## 2. The tier is labelled by level

"Level 100 (Sleepin' On The Job) adds to: …". The threshold is the enhancer's
first bonus; the level is that bonus inverted through the enhancer's own
scaling. Only a linear `add` scaling is inverted; any other refuses the page
(`needs`), and a test checks it on every build.

## 3. An enhanced talent lists the stats its enhancement reaches

Each stat calling `TalentEnh(t)` is added to talent t's feeds, marked as
reached through its enhancement (Apocalypse Chow gains Cooking Speed).

## 4. A mark filled from the player's own values is left out, with a generated note

Lucky Charms' `}` (from total LUK), Apocalypse Chow's `{` (the Super Chow
count) and Enhancement Eclipse's `>` (the talents the player's level enhances)
are filled on the talent screen from live values. The clause holding the mark is
dropped and a generated note says what the game shows there. A mark is never
printed.
