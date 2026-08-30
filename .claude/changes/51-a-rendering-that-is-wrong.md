---
task: 51
bump: patch
format: false
---
- **98 of 1,069 rules are checked by nothing** -- the first time that number has
  been known. `against_bare` reaches every rule and is a drop check; the value
  check cannot run 102; the game comparison reaches 334; a rule in neither of the
  last two has no check of any kind. "0 missing of each kind" is silent about
  those by construction.
- New check `distortion`: a rendering that keeps every token of the game's rule
  and still means something else. Two questions decidable on the tree -- a loop
  bound the body moves, and a name assigned to itself. **0 of each over all 1,069
  rules now, 6 on the corpus before this release.** Both sides are asked about
  the bound, so `Ninja.GenerateItem`, where the game itself moves it, is not
  reported.
- The inliner refuses a value it cannot keep true: where the substitution crosses
  a write to a name the value reads, where the use runs before the assignment,
  and where the value would rebind without brackets. Six rules described a loop
  the game does not run -- `ArbitraryCode.CardChanceDaily` among them.
  `Ninja.door` computed a different sum.
- An alias reaches only what comes after it, and not past a branch that returns.
  Six rules compared a whole container to a number where the game tests its own
  input; `Labb.Dist` claimed the game writes `save.PlayerDATABASE = 0` and
  `Divinity.Bonus_Minor` that it writes to `CustomLists.GodsInfo`.
- A counter the loop body reassigns keeps the compiler's letter rather than being
  called `index`, and a nested loop over the same letter gets its own name. The
  cache is spelled `cache.DNSM` everywhere, not `cache.DummyNumbersStatManager`
  in 126 places.
- A read's subscripts count as containers, so `DungeonCalc.RNGdropID` no longer
  says `while DungUpg_entry == -1` where the game re-reads a fresh slot; and two
  containers sharing a text prefix are two containers, which gives twelve rules a
  name they should always have had.
- A repeated **value** is named, not only a repeated read. `Sailing.BoatUpgCostQty`
  spelled one 155-character product three times in each of three branches; 21
  rules, 5,061 characters of repetition, and no rule gets longer.
- `new/` answers every group it collects, including with "none": sections were
  gathered and never printed, and a logic function that arrived whole is one
  arrival rather than a flat list of its rules.
- The changelog stops previewing things that are not pictures. Eleven of 1.20c's
  thirty redrawn assets are font metrics or `.mbs` tables; a font now renders as
  its glyph sheet and says whether the letters moved or only the spacing, a scene
  is named (`scene-78` is `xSpaceaaTown`), and a table points at the report that
  would show what moved. Where a picture genuinely cannot be shown the message
  gives the true reason and the command that fixes it.
- Either half of a redrawn image opens large on click, with the keyboard closing
  it. No new dependency.
- `idleonwikibot/core/harness/runner.js` is tracked. The blanket `*.js` ignore
  meant for game bundles left it out, so a fresh clone could not run
  `rules_against_the_game` or the oracle at all.

63 of 1,069 rules render differently -- 57 shorter or level, 6 longer, 9,063
characters removed. `format` is false: `_rules.json` keeps its shape and its keys;
only formula text moved. `generated/exported/latest/logic/` is deliberately not
regenerated here -- it is patch-day output and was already 46 rules stale before
this branch.

The named-value pass costs four rules of value-check coverage (the blind spot is
99 without it, 103 with it), because naming a value changes which reads each side
draws. It was asked for explicitly; the number is in `context/state/logic.md` so
the trade can be taken back.

One open finding: `Refinery.FuelCalc` now disagrees with the bundle (-10.17
against 0.0). The rule was among the 98 nothing checked, so this is the check
reaching it for the first time rather than a regression; its formula divides by
`max(0, ...)` and most draws abandon the run. Unresolved.
