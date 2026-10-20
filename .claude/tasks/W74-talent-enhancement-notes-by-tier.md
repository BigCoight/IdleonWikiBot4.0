# Task W74 — Talent enhancement notes by tier, and enhancement text without raw marks

**Model:** Sonnet 5.5 · **Size:** S

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21, on the Voidwalker page. Enhancement Eclipse's card note reads "Adds to: All Skill AFK Gains, Catching AFK Gains, … Skill EXP and Spelunking AFK Gains" as one list. Every stat in it comes from one enhanced talent turned on at one bonus level, and the note does not say which. (The table of the ten enhanced talents is drawn by `Module:Talent` beside this task, from the `enhancedAt` rows already published.)

1. **Each stat's tier.** `StatBonusRepo` records these grants as `TalentRepo` key `49`, term `getbonus2(1, 49, -1)`, `via` `TalentEnh.TalentEnh`, so it knows the rule but not which enhanced talent the formula asks `TalentEnh` about. Record that talent (the rule's argument, read from the formula, not typed) on the grant. `subjects/talent.py`'s `_feeds` then carries it, and the threshold comes from `TalentEnhancementThresholdFacts`. The note groups by tier: "Level 100 (Sleepin' On The Job) adds to: …". A talent whose grants are not read through an enhancement keeps today's line. Any other talent that enhances others gets the same grouping.
2. **Enhancement text with raw marks.** Two enhancements show the game's unfilled marks on their class pages: Lucky Charms ("… that LUK gives you, which is }%") and Apocalypse Chow ("… on all characters. {"). Find what the game fills them with on the talent screen. If it is a value the page can draw, draw it per level the way a description is filled. If it is the player's own live amount, leave the clause out and say so in the card's generated note. A mark is never printed.

The grant change is a repository change. **Ask the maintainer before building it**, and agree its shape with the Master Architect when its session is open.

## Acceptance

Enhancement Eclipse's note names each tier and its talent on the live data (render checked with `rendered_with`, saving nothing). No raw `{` or `}` in any talent's enhancement text. Tests check invariants on every build: every enhancement grant names a talent the threshold fact holds. The data and module sends each get their own go. **CHECK, DON'T RECALL.**
