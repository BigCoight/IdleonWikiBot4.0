---
task: 115
bump: minor
format: false
renderer: true
---

- A logic function that dispatches on no key is now one rule, named after
  itself: **1,578 rules across 87 functions becomes 1,678 across 187**, with
  every one of the 1,578 byte-identical. **49 of the 100 new rules are called by
  an already-rendered rule, from 908 call sites, and 356 of the 1,578 -- 23% of
  the corpus -- reach at least one**, so that many formulas stop leading to a
  name with no page behind it.
- The locator can see a function the bundle writes as an object property, which
  is how all **1,391 event definitions** are written and why none of them was
  visible to anything. They are walked for a chain like every other logic
  function.
- `CritChance`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeed`, `Dungon` and eleven
  more take no arguments and were being skipped as data sections before anything
  looked at them. A function the game marks `_customBlock_` is a rule whether or
  not it takes any.

## The number the task turns on

**49 of the 100, from 908 call sites, reaching 356 of the 1,578 rendered
rules.** Counted the way 112 counted its 60 -- distinct callees per rule -- and
that method reproduces 112's figure exactly (60 functions, 936 sites) when the
side-effect-only ones are put back in. Each entry is `sites/rules`:

```
GetTalentNumber 225/100 · Companions 124/74 · EtcBonuses 118/69 ·
StampBonusOfTypeX 112/81 · getLOG 110/58 · AchieveStatus 98/43 ·
CardBonusREAL 75/59 · ArcadeBonus 72/61 · MainframeBonus 60/38 · MealBonus 51/34 ·
getbonus2 50/40 · prayersReal 47/28 · PetSetInfo 40/1 · GetBribeBonus 29/25 ·
TalentCalc 29/13 · chipBonuses 27/16 · Dungon 20/17 · ExpMulti 20/10 ·
GuildBonuses 20/18 · SaltLick 19/10 · Shrine 19/9 · GetBuffBonuses 16/14 ·
CompLV2 12/10 · Log2 12/12 · TotalFoodBonuses 11/7 · CardSetBonuses 10/8 ·
CaptBonusCalc 8/4 · DialogueETC 8/2 · AFKfoodsTimeRedux 5/5 · ForgeSpeeed 5/1 ·
GenerateMonsterDrops 5/5 · PlayerHPmax 5/3 · PlayerMPmax 5/3 · FlurboShop 4/4 ·
ForgeStats 4/3 · PlayerSpeedBonus 4/3 · afkAttackBonses 4/3 · ForgeInterval 3/1 ·
PlayerAccTot 3/3 · ReturnClasses 3/2 · TalentEnh 3/2 · DistanceEqn 2/2 ·
Language 2/1 · MonsterDamage 2/1 · AutoRespawnTime 1/1 · CritChance 1/1 ·
CritDamage 1/1 · DropOdds 1/1 · addImgInst 1/1
```

The other **51 are called by no rendered rule and 8 by nothing in the bundle at
all**. They are rendered anyway: a boundary drawn at "something already calls
it" has to be re-drawn every build, and a function nothing calls today is what
the next patch turns on.

## The brief's census does not survive measurement, in both directions

Re-taken on 1.21 (`47a60ba994e6`), counting a function as returning a value only
where the `return` is at **its own level** -- one inside a nested function is
that function's value:

| kind | definitions | distinct | returns a value | side effects only |
| --- | ---: | ---: | ---: | ---: |
| `_customBlock_*` | 237 | 236 | **170** | 66 |
| `_event_*` | 1,217 | 463 | **0** | 463 |
| `_customEvent_*` | 174 | 168 | **0** | 168 |
| **total** | **1,628** | **867** | **170** | **697** |

against the brief's 148 / 24 / 22.

**170 is not sensitive to how it is counted.** Own-level returns, returns at any
depth, and the word `return` appearing anywhere in the body all give 170 for
`_customBlock_`, so 148 is not any of the three.

**The 46 value-returning events are 0.** 55 event definitions have a
value-returning `return` somewhere in them and **every one of those is inside a
`c.runLater(..., function () { return ... })` callback** -- the callback's value,
not the handler's. That is 112's own warning about counting text, on a second
subject: a `return` in the body is not a value the function gives back.

So the split is **170 value-returning against 697 that only act**, and with 84
`_customBlock_` already rendered it is **100 unrendered value-returning
functions**, not the brief's ~107.

## Part 2, which turned out to be a reach and not a corpus

**Zero of the 1,391 event definitions yields anything to the dispatch walk** --
0 branches taken, 0 refused. Their parameter is an event code compared
numerically, `5 == e` for a click, and never a string, so there is no chain in
one to find. Together with the 0 that return a value, **making the locator see
events adds no rules at all.**

It was still worth making, and the reach is wired in rather than left as a
finding: `find_property_definitions` is a second walk beside `find_definitions`,
and `dispatch_by_function` puts the 1,391 handlers through the same scan as
everything else. The build that gives a handler a string chain has it rendered
without anyone noticing the gap first.

**Only the handlers, of the 7,663 functions the bundle writes as properties.**
The rest are the engine's own and four of them really do dispatch on strings --
`handleTouch`, `addEventListener`, `assemble`, `__onKey`, on touch phases and
device events -- which would have arrived as four rules of the runtime's.

**And the two walks stay separate.** A data section is recognised by taking no
arguments; 334 of the event definitions take none, so one combined inventory
would hand section extraction thousands of candidates that hold no data.

## What was measured

**`renderer: true`.** The same bundle deciphered either side of this branch:
**100 rules added, 0 removed, and 0 of the 1,578 existing records different** --
formula, calls, state and inputs alike, compared as saved JSON. Every existing
page is byte-identical; `README.md`, `_rules.json` and `_residue.json` are the
three files that move.

**`format: false`, and measured rather than judged.** The same capture exported
either side gives **610,695 keys against 610,695, nothing added and nothing
removed, and every file in `repo/` byte-identical**. `_rules.json` gains entries
and no key: a whole-function rule is told apart by its key alone, since **no
branch key in the corpus is its own function's name** -- 0 of 1,578 -- so
`getLOG.getLOG` says what it is without a field to say it.

**Engine residue 270 rules to 297.** All 27 are new rules -- no existing rule
gained any -- and 27 of 100 is a lower rate than the corpus's own 270 of 1,578.

**Tests 3,408 to 3,429**, measured by stashing, and none removed. The full suite
is 3,347 passed and 82 skipped in 4 minutes 37; `ruff` and `mypy --strict` clean
over 848 files.

**No size cap.** `TalentCalc` is 58,368 source characters against the previous
largest rule at 17,788, and the 100 together are 322,848 against the corpus's
975,524 -- a third more source for 6% more rules. A dropped rule is invisible to
the next reader; a long one is on the page.

**The page name comes from `RENAME` for a whole function and not for a branch.**
Four of that map's five entries now name a page, because that is how the rules
citing them spell them: `Talent` and not `GetTalentNumber` (100 rules say
`Talent`), `StampBonus`, `CardBonus`, `EtcBonus`. A page under the long name
would move the dead link rather than close it.

**A page with one rule on it says "1 rule".** It said "1 rules" on 13 pages
before and would now say it on 113.

## Part 3 is a question and it is asked

`.claude/tasks/the-functions-that-only-act.md` -- **683 functions that return
nothing and are not rendered**, 52 `_customBlock_` and 631 event handlers. They
are **6,200,986 characters of source** against the **1,298,372** the whole
rendered corpus is now cut from. Two are rendered there as
examples, and the question is whether a run of side effects is the same document
as a rule: nothing this project checks can be run against one. **14
side-effect-only functions are already in the corpus**, because they have a
string chain and that has always been the test -- so "a rule returns a value" is
not a line the corpus already draws.

## The board row is not in this branch and why

**`.claude/MASTER_STATE.md` is untouched here, deliberately.** Row 115 does not
exist on `main`: it arrives with `ad07f48`, which is on task 114's branch and
unmerged, and that commit also carries 114's `overrides/tables` to
`overrides/wiki` move -- so basing this work on it would have pulled another
task's file moves into this branch. Writing the row from `main` instead would
have had two branches adding a line for 115 to the same table, which is the
merge conflict `.claude/changes/` exists to prevent.

Whoever merges the two should replace the row's status column with:

> ✅ **done, and the brief's census does not survive measurement in either
> direction.** `_customBlock_` is 236 distinct of which **170 return a value**
> (not 148, and the figure is the same counted three ways), and **0 of the 631
> event definitions do** (not 46 -- the 55 that look like it are `runLater`
> callbacks returning their own value). So it is **100** unrendered
> value-returning functions, all `_customBlock_`, not ~107. **Part 1 rendered:
> 1,578 rules across 87 functions -> 1,678 across 187, every one of the 1,578
> byte-identical, exported keys 610,695 either side.** **The number it turns on:
> 49 of the 100 are called by an already-rendered rule, from 908 sites, reaching
> 356 of the 1,578 -- 23% of the corpus.** Zero-argument marked blocks are in --
> `CritChance`, `PlayerHPmax`, `PlayerMPmax`, `Dungon` -- and the whole-function
> pages take `RENAME`'s short name, so `Talent` is the page 100 rules already
> cite. **Part 2 was a reach, not a corpus**: the locator now sees all 1,391
> event definitions and the dispatch walk finds **0 branches and 0 refusals** in
> them, their parameter being an event code compared numerically; wired in
> anyway so the next build that gives one a chain renders it. Only the handlers
> of 7,663 property functions -- `handleTouch`, `addEventListener`, `assemble`
> and `__onKey` do dispatch on strings and are the engine's. **Part 3 asked**,
> with two rendered examples, at `tasks/the-functions-that-only-act.md`: **683
> functions that only act** -- 6.2M characters of source against the corpus's
> 1.3M. Tests 3,408 -> 3,429, `ruff` and `mypy --strict` clean.
