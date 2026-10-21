# Task W78 — Unbound save reads run as a new account, and a refused read is never silent

**Model:** Opus · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

This task may change the rule evaluator, repositories and facts: it fixes the bot side and the wiki side together.

## Source

The maintainer, 2026-10-21. On 1.23 `SushiStuff("UpgradeQTY")` doubles an upgrade whose index is in the save list `Spelunk[52]` (Jelly: `Spelunk[53]`): `D.contains(a.engine.getGameAttribute("Spelunk")[52], Math.round(t)) ? 2*… : …`. The evaluator has no binding for that save read and refuses ("`a` is not bound"); `repos/world7/sushi_upgrade_fills_repo.py` catches the refusal as `found = None` and says nothing. Every Sushi `$` curve through `UpgradeQTY` was lost: the live `Module:SushiStation/data.json` went from 12 rows with a `dollarCurve` (1.22) to 8 (1.23 send, 2026-10-17), and the changelog shows the loss as removed curves. Nothing flagged it: the checklist lists only whole failures, the send diff does not flag a field losing its value, and the changelog holds only repositories that report a problem.

## The work

1. **A new account's value for an unbound save read**, in the evaluator (`core/logic/run_rule.py`): a save read nothing binds (`Spelunk[52]`, `MenagerieStuff(...)`, …) takes what a fresh account holds (0, an empty list, a zero grid), from one shared table in `core/logic/`, and the term it filled is recorded. The per-repository `NEW_ACCOUNT` dicts (`minehead_opponent_fight_repo.py`, `card_pack_card_repo.py`, `subjects/card_pack.py`) read from it. Proposal and the three 1.23 repositories it also fixes (`StatueFlairRepo`, `CookingMealLevelCostRepo`, `MineheadOpponentFightRepo`): `.claude/context/for-the-architect-new-account-bindings.md`.
2. **The doubling shown, not dropped**: Sushi and Jelly upgrades show the normal curve and a generated note that the game doubles an upgrade chosen in the Spelunking feature `Spelunk[52]`/`[53]` holds (named from the code).
3. **No silent refusals**: every `except RuleRefused` (about 89 sites in 72 files) reports a problem naming the row and the term, or re-raises; a test fails on a catch that does neither.
4. **The send flags lost data**: `wiki-update` marks FLAG any field that goes from a value to missing or null, on any row; the go must name it.
5. **The checklist lists refused reads by row**, and the changelog holds a repository with any reported refusal, so a failed read is never published as a removal.
6. **Re-send** Sushi Station, Jelly and the other repositories the binding restores, dry run first, with the maintainer's go.

## Acceptance

`Module:SushiStation/data.json` has all 12 curves again from 1.23; no `except RuleRefused` swallows; a planted refusal shows on the checklist, as a FLAG on a send and as held on the changelog. Tests check invariants on every build. **CHECK, DON'T RECALL.**
