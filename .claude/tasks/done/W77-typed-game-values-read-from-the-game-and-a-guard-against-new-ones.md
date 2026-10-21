# Task W77 — Typed game values read from the game, and a guard against new ones

**Model:** Sonnet 5.5 · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: no silly constants everywhere; an update must not depend on someone noticing a typed number went stale. The audit `.claude/context/hard-coded-audit-2026-10-21.md` lists them. Costs are W76's; world names are W75's.

## The work

1. **Class A repeats (not costs)**: maps per world, the glyph boxes, Caverns monument names, harp note count, Clamworks columns, each read from the repository or fact that already holds it and the copy deleted.
2. **Positions in game lists**: the ~90 repository index constants look their index up in `overrides/names/section_indexes/`, and a check confirms each still names what it should (the row's id or name), not only the list's length.
3. **Class B values**: each read from the game (counts from list lengths, formulas through the rule runner, `core/logic/run_rule.py`), or, where the code does not hold it, kept as an override with the check it rests on (the guide's override rule).
4. **Overrides with no check** (the audit's list): each claim gets the check that refuses when a build contradicts it; a file that only names what the game does not ship is marked as such.
5. **The guard**: a test that fails on a new module-level number, range or id list in `subjects/` and `repos/` unless it is read from the game or declared as an override with its check; and the slow decipher text-match tests become `update-checklist` checks that run every update.

Changes to repositories are agreed with the Master Architect and asked of the maintainer first; this task is not on the list that may build repositories.

## Added 2026-10-21

- **Bonus lists nothing draws**: `update-checklist` lists every stat in `Module:Bonuses/data.json` that holds bonuses or that another stat `includes`, but that no page draws (no `{{BonusModifiers|stat=...}}` or module call names it). The Skill EXP Multiplier list (Meritocracy, Skillium Fancyson, Whale) was in the data and on no page until it was added to `Template:Skillingbonus/General` by hand.

## Acceptance

Classes A (non-cost) and B emptied or each item declared with its check; every override claim checked on every build; the guard fails on a planted constant. Tests check invariants on every build. **CHECK, DON'T RECALL.**
