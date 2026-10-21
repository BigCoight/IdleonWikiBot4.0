# Task W70 — Game text against game effect: mismatches shown, and the bug write-ups for Lava

**Model:** Opus · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

From W62's brief, not reached before its hand-off (2026-10-21):

1. **Mismatches shown**: where a description and the code that applies it disagree (the ring labelled "% All Stats" that the code does not apply to all stats; Killroy's Skull Shop offers printing a multiplier the code uses as a percentage), the page shows the applied value, keeps the game's text, and carries a generated note: what the text says, what the code does, the rule. The guide's rule says how.
2. **Mismatches found**: compare what the bonus flow (`StatBonusRepo`, the stacking reader) knows each bonus term reaches with what its description claims (the stat it names, `%` against `x`, "all" against a list); list every disagreement for review; add the check to `update-checklist`.
3. **Issue #2's three bugs, traced and written up for Lava** (posted with the maintainer's go): the Clamworks +10 Kattlekruk Bubbles reward not applying to the daily bubbles; `Average Mana Potion` gone from every mob drop table since World 7; the land rank EXP bonuses (Exotic Market upgrades, the talent) not reaching the land rank EXP formula.

## Added 2026-10-21 (issue #8)

- **Whale and Divinity EXP**: whether the pet Whale's skill EXP multiplier, and Whale+ (the enhanced version), reach the Divinity EXP formula; answered from the code on the issue.
- **Whale Wallop's enhancement**: the game's text says incubator time; the code reportedly also cuts Fenceyard and Spice Territories time and counts only active kills. The maintainer asked for a hand note on `Data:Talent Notes` meanwhile; once the generated note shows the effect, that hand note goes.

## Acceptance

Each mismatch found is shown with its note; the detector is on the checklist; three write-ups are on issue #2. **CHECK, DON'T RECALL.**
