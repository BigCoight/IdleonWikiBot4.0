---
task: 74
bump: minor
format: false
renderer: true
---
- **The logic corpus goes from 1,069 rules to 1,497.** The extractor walked only
  the direct children of a dispatch function's body and matched only
  `if_statement`, so it found **1,069 of the 1,575** branches the bundle holds --
  and the 1,069 it found were *exactly* the direct children, which is what says
  the miss was structural rather than a naming or a rendering gap.
- **The larger cause is a minified ternary chain**, `"A" == e ? ... : "B" == e ?
  ... : ...`, which is what the compiler makes of a dispatch whose arms are all
  values. It accounts for **429** of the 506 missing branches. A chained
  `else if` accounts for **60**, and an `if` under an enclosing guard for **17**.
- **A branch is now taken wherever the dispatch key alone decides that it runs.**
  Every condition between a branch and its function body is settled against the
  key: `"X" == e`, `0 == e.indexOf("X")`, `-1 != e.indexOf("X")` and any `!`,
  `&&` or `||` over them have a definite answer for a given key with nothing left
  to the runtime. Deciding it by evaluating the guard, rather than by listing
  guard shapes known to be safe, is what keeps it one rule instead of five.
- **78 branches are refused, each named with the guard that refuses it**, and
  none is approximated. 51 sit behind a condition the key cannot settle -- most
  of them a sequence expression such as `if (DNSM.SkillStatsDN = 0,
  DNSM.SkillageDN = 0, 0 == e.indexOf("Mining"))`, which zeroes two attributes
  before it tests anything, so a branch lifted out of it would silently lose
  them. 27 sit inside another condition, where they run for their effect.
- **`ActionBlock` goes from 1 branch to 22**, including the four master-class
  abilities `KillGraveyardMobs`, `KillReindeer`, `KillArcaneMobs` and
  `KillWormholeMobs`, and `MakeOutpost_RG`. Its 21 missing branches were one
  `else if` chain hanging off the single branch we had.
- **`ArbitraryCode` holds 31 branches, not 70.** It is *called* with 68 distinct
  literals, but **37 of those it never tests** and 35 do not occur in its body at
  all. A literal handed to a dispatcher is not thereby a branch key, and a count
  of call sites is not a count of branches.
- **`Holes2`'s two gaps are separate numbers**: called-but-not-held is now **0**,
  down from 24, since all 24 were one ternary chain; held-but-not-called is
  **27**. They were never 24 and 17 -- 17 is the size of the overlap between the
  41 held and the 41 called, not of either gap.
- **A ternary arm renders with an explicit `return`.** The arm is an expression
  where every other rule's body is a statement, and it is the function's value
  for that key; rendering it bare would leave those rules unrunnable by the value
  check's statement half.
- **All 1,069 rules the corpus already held are byte-identical** -- formula,
  calls, reads and inputs -- 428 rules are added and none is lost.
- **How many rules are checked by nothing: 98 of 1,069 becomes 521 of 1,497.**
  **419 of that movement is the newly extracted rules** and nothing that was
  being checked stopped being: the number the value check runs went *up*, 967 to
  973. Only 9 of the 428 new rules can be run, because they are overwhelmingly
  branches that run statements for their effect and never return a value.
- **`against_bare` reports 1 dropped string and `distortion` 3 names assigned to
  themselves, over all 1,497 rules.** All four are on rules the corpus did not
  hold before, so nothing that was clean has broken -- and each exists to be read
  only because the branch now arrives at all.
- Branches written only as `"key" == e && doThing()` -- **72 of them** -- are
  deliberately not branches to the extractor. They carry an effect and no value,
  so there is no formula to show and no value check could run one.
- **Found in passing: "nothing reads this row" was a claim about the extractor.**
  `RandoListo2` was recorded as having one entry read by a named rule, and its
  other fourteen rows were named from their contents because no reader existed to
  name them after. It is **three**: rows 13 and 14 are read by
  `Holes2.Cglunko_upgBon` and `Holes2.Cglunko_upgCost`, both branches of a
  minified ternary chain. Any naming route that turns on a row having no reader
  wants re-running.

`renderer` is `true`: `_rules.json` gains 428 keys. Measured on the same capture
(`84cff975ded2`), every one of the 1,069 rules present in both is byte-identical,
so the flag is carried by the additions alone and not by any rewording.

`format` is `false`: the exported data's keys cannot move, because nothing under
`core/export/` imports `core/logic/` and the change touches no extraction path.

The corpus and check figures were taken on 1.20d by extracting sections and
writing the pages inside the worktree. `against_bare` hardcodes
`Decipherer("1.20b", ...)` regardless of `--version`, so it needs 1.20b sections
present to run at all; that is pre-existing and was not changed here.
