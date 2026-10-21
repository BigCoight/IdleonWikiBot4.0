# Game text against game effect

*The maintainer, 2026-10-21, answering the question round.* Measured on build
1.23's `StatBonusRepo` export (713 stats, 4,419 rows) and bundle
`a2657944c1f9`.

**803. The detector judges two classes, and only these.**
- *A multiplier read as a percentage*: the row's text gives a raw multiplier
  (`{x`, or a written `1.04x`), and every place any stat reads the row is a
  `percent` or `percent group` factor (`1 + v/100`). `}x` is the game's own
  display of `1 + v/100` and agrees. On 1.23: Skull Shop 16 and 17, Final
  Ballad of the Snail.
- *"All Stats" short of the four*: the text says all stats and the row,
  followed through each stat's `includes`, reaches fewer than STR, AGI, WIS
  and LUK. A row read one slot per stat (the star signs) is judged on all its
  slots together. On 1.23: none.
- **Rejected:** `{%` text against an own multiplier (214 rows, nearly all
  "per 250 STR" scaling the stacking kind cannot tell from a missing `/100`);
  a stat-name matcher on the text (the bonus lists' held-by-another-stat
  report already covers it).
- The list goes on `update-checklist`, every disagreement each build, new
  ones marked.

**804. Whale Wallop's note is drawn from a code fact.** A fact reads the kill
clause (the talent, the enhancement gate, the chance, the AFK key and the
seconds) and what the breeding screen's elapsed time advances; the talent's
enhancement carries a generated effect note from it, and the hand note on
`Data:Talent Notes` goes once the generated one is live.
- **Rejected:** an override holding the words (typed by hand); keeping the
  hand note (the guide's rule is a generated note).

**805. Final Ballad of the Snail gets a generated note on its Caverns card**
and, with a go, a write-up on issue #2 with the values at 1 to 5 powers.

**806. GitHub writes approved in principle, each shown first:** tick issue
#2's three Part 3 boxes (the write-ups were posted 2026-10-20); answer issue
#8's Whale and Divinity EXP item and its Whale Wallop item from the code.

## Game facts the survey settled

- Divinity EXP multiplies by `SkillStats("AllSkillxpMULTI")`, which is
  `… * (1 + Companions(32))`. An owned Whale gives `CompanionDB[32][2]` (1,
  x2); Whale+ (`CompanionLVz[32] == 1`) gives `[11]` (1.5, x2.5).
- `MonsterKill` (one caller, a kill on the map) runs `AFKcode("Pets", 3)` on a
  0.5 roll when talent 362 and its enhancement are on. The breeding screen's
  `_event_AFKTime` spends that elapsed time on the incubator
  (`OptionsListAccount[87]`), Spice Territories (`Territory[i][0]`), Fenceyard
  breedability (`Breeding[13+]`) and shiny progress (`Breeding[22+]`).

## Revised by measurement (2026-10-21, after the build)

- **803, narrowed.** A written multiplier (`*1.05x Jade Gain`) is not judged:
  read as `1 + 5/100` it agrees, and 48 such rows on 1.23 would all be
  reported. Only the `{x` mark is. The flow cannot see what a screen writes in
  place of a mark, so each reported row is judged once in
  `overrides/names/text_effect.toml` (`agrees`, or `shown` with its page), and
  the checklist lists unjudged rows and stale verdicts. 1.22 and 1.23: three
  rows reported, three judged.
- **805, withdrawn.** Final Ballad of the Snail agrees on screen: the
  building screen fills its `{` with `NotateNumber(1 + Holes("B_UPG", 53) /
  100)`, the factor `SnailStuff` applies (x1.20 at five powers, shown 1.20x).
  Only the description's "1.04x … for every Power of 10" reads as compounding.
  It is judged `agrees`; no note and no write-up.
