# The logic output, measured

**Measured, not estimated. Re-measure before trusting it.**

Nine successive per-task snapshots were deleted from this file — residue tables
at five dates, three "the export is untouched" sections, and four one-term-bar
tables. Only the latest of each stands. Where a number moved, the **reason** it
moved is kept.

**Current: 1,678 rules on 1.21**, over 187 functions. It was 1,069 until the
extractor started reading chained and minified dispatch (see *Which branches the
bundle holds*), 1,578 after that, and task A115 added the 100 functions that
dispatch on nothing and are one rule whole.

---

## What checks the corpus, and how strongly

**The counts live in *What checks the corpus, re-measured on 1.20d* below.** What
each check is worth is here, because that does not move when the corpus does.

| Check | Result |
| --- | --- |
| recorded live answers (`oracle`) | 87 agree, 2 disagree — both resting on save state 16 hours older |
| absurdity sweep | 1,661 judged, 2 flagged |

Both of those were last read on 1.20b over 1,070 rules and are **not** re-taken
against the larger corpus.

**`against_bare` is the one that proves nothing is lost.** It takes every
`_customBlock_` call, every `getGameAttribute` read and every string literal off
the parse tree of *each branch* and looks for it in *that branch's* rendered
text, **so nothing is excused by another rule happening to mention it.**

**`rules_against_the_game` is the only check where a mistake shared by both sides
is visible**, because every other check puts two of *our* readings against each
other.

---

## The ceiling: 524 rules the value check cannot run (1.20d, 1,497 rules)

| Why | Rules |
| --- | ---: |
| **the rule runs off the end without returning — it only has effects** | **324** |
| the page does not parse as a statement — `)`, `=`, `,`, `else`, `+`, `$` | 121 |
| **a read is spelled differently on each side** | **45** |
| the bundle assigns inside an expression | 20 |
| the page builds an object — `StringMap`, `CSBShader` | 16 |
| the runner spends its statement budget, or a value is not a number | 3 |

**The 324 are what the newly extracted branches mostly are**, and they are the
reason this ceiling went from 97 to 524 while the corpus went from 1,069 to
1,497. A branch that only writes save state has no value for either side to
compare, so the value check is the wrong instrument for it rather than a failing
one. **`against_bare` and `distortion` do reach all 1,497.**

**The 121 that do not parse are a rendering problem and are the tractable half.**
They are pages the statement grammar cannot read back, not rules that disagree.

**The 45 are the interesting ones**, because a read spelled differently is where
a real disagreement would be hiding. **The breakdown below was taken on the 32 of
them the corpus held on 1.20c and is not re-taken**; the other 13 arrived with
the chained and minified branches and nobody has read them by hand yet. The 32
are four different problems:

- **The two sides genuinely read different slots** — 17 rules including
  `Holes.CosmoPtsLeft`, `Breeding.TotalBreedChance`, `WeeklyBoss.TaskQTY`,
  `Sailing.ArtifactChance`. **Each deserves reading by hand**; some are the page
  inlining a local the bundle keeps, and some may be the page saying something the
  game does not.
- **One side names a local the other keeps** — 8 rules.
- **A guard on a container parked in a local**, which only the runner's alias
  table can resolve — 7 rules.
- **The dumb class scan misfiring, exactly as its docstring forecasts** — one
  rule, where its own input `t` resolves to the class `Easing`. Reported loudly.

**The object-constructing rules are two halves of one problem, and both are out
of scope.** Both need the interpreter to have **real mutable containers with
reference semantics**, which it deliberately does not: a value is a number drawn
once per key. **Converting the bundle half alone would be easy and useless** — the
rule would run and disagree about a list neither side can hold.

**The 5 that never return are a third outcome, not a failure.** They set
attributes, spawn actors and switch scenes; there is no value to compare.
Checking them means comparing the **effects** — and the runner already records
exactly that in `Store`, so it is a real task and a small one, but a different
check.

**The 21 conditions with effects inside are a rendering job, and a harder one
than the `while` was**: the effects run as part of the test, so hoisting them
above the loop **would change when they happen.**

**The 3 that fail on a real value are the runner refusing to invent an answer**,
which is the behaviour wanted — including a division by a zero the save really
holds.

---

## Residue

**Re-taken 2026-09-08 on 1.21, 1,678 rules.** The previous table here was from
the 1,070-rule build and every figure in it had moved, one of them to zero.

| Category | Rules | of the 1,578 branch rules | of the 100 whole functions |
| --- | ---: | ---: | ---: |
| `engine-behavior` | 202 | 186 | 16 |
| `uncounted-loop` | 65 | 54 | 11 |
| `index-search` | 46 | 39 | 7 |
| `post-increment` | 29 | 24 | 5 |
| `engine-namespace` | 28 | 22 | 6 |
| `engine-cast`, `has-own-property`, `engine-constructor` | **0** | **0** | **0** |
| **any residue** | **297 of 1,678** | 270 of 1,578 | 27 of 100 |

**Do not trust this table; re-take it.** It is written by hand and the last one
stood for two builds and 608 rules after it stopped being true. What re-takes it,
in one command, is::

    python -m idleonwikibot logic --version <label> --markdown

which prints every category with its count. **Zeros included**, so a closed one
is visibly closed rather than merely absent.

**The two columns are counted apart because they move for different reasons.** A
branch rule is one arm of a dispatch, and its count moves when a dispatching
function gains arms; a whole function is a rule with no dispatch in it, and that
count moves when the corpus takes in another function. Task A115 added 100 of the
second and not one of the first, and a single column would have reported that as
five categories leaking.

**`engine-cast` is closed and its 136 are gone**, which is the entry that had
gone furthest wrong: a reader taking the old table at face value would think the
largest source of residue in the corpus was still there. A test asserts the
category covers nothing.

**Two new categories cost 49 rules before they gained any.** Counting them took
"rules with any residue" from 257 to 306 before a line of fix was written —
**five categories had been reporting a corpus cleaner than it was.**

**`index-search` is a real question, not unfinished work.** What survives is
`.indexOf` asking *where* something is rather than whether it is there, and the
one shape that cannot be read at all is `t.indexOf("Crystal") == 0`, where the
receiver's type cannot be established and `== 0` would mean two different
things.

**`engine-cast` is left deliberately** (decision 61) — `__cast` collapses only if
the cast never changes the value, **and that is a thing to prove.**

---

## The rendering, and what each pass was worth

**`logic/rewrite.py` was 729 lines and one class with 54 methods.** Now five
modules plus `blocks.py`, `guards.py`, `shorthand.py`. **Nothing in `logic/`
exceeds 400 lines.** Every split was verified **byte-identical** across the whole
corpus — formula, calls, state and params — three times.

**Every shorthand site was verified by reconstruction**: the corpus was run again
with the pass off and each short form rebuilt into its long form by string
concatenation. All 310 match.

### Measurements that corrected a brief

- **The arithmetic identities are ten sites, not ~74.** The survey's number was a
  text probe that also matched `* 1.5` and the `1` ending `AFKgetDN1`. **`+ 0`,
  `- 0` and `0 +` are all zero** — that half of decision 64 was already a no-op.
- **The augmented-assignment traps are real but not in this corpus.** Zero
  instances of `X = (expr - X)`. **The prefix trap is live**: 13 lines like
  `cache.DNSM.ResearchExpIndi = cache.DNSM.ResearchExpIndi2 * 4`, which a prefix
  match would rewrite into a different rule. Pinned by tests.
- **280 `for` statements, 179 with a comma initialiser, and none with an
  increment clause at all** — the compiler folds the step into the body. So
  hoisting the initialiser is the whole structural change and is unconditionally
  meaning-preserving. **No `while` has a comma condition either**, so decision 47's
  hoist is not currently wrong, though it would be if one appeared.
- **1,075 classes register themselves through `X.__name__`, and no minified letter
  is bound to two.** That is proof rather than the assumption the brief asked to
  be checked. **94 rules stop listing engine machinery in their Uses line** —
  `randomFloat` in 20, `contains` in 15 — as though it were a piece of Idleon.

### What the value-check conventions were each worth

Measured one at a time, each on top of the last, so they add. **865 → 973.**

| Convention | Rules |
| --- | ---: |
| `"" + x` on the bundle side is the page's `str(x)` | 24 |
| a method call on a *value* keeps its receiver | 24 |
| the engine's class registrations, read off the bundle | 22 |
| `x.indexOf(y) != -1` is `y in x` | 14 |
| the cache's two names, `hasOwnProperty`, `!`, a label comma, a resolved membership test | 11 |
| a loop the range idiom cannot count says `while cond:` | 6 |
| a counted loop's `# walks …` note comes off before parsing | 6 |
| `e++` alone on a line is `e += 1` | 1 |

**The last two contradict what was expected.** The brief counted 41 non-range
loops as one group; **they are two.** Ten were counted loops the page had
annotated, and the note stopped the header ending in the colon the reader finds
it by — **a checker fix, not a rendering one.** Of the 31 real ones, `while`
unlocked 6; the rest carry an effect inside the condition. And `e++` moved 11
rules past the page and **straight into the object-constructing group on the
bundle side**, so it bought 1.

---

## Two false renderings the correct parse exposed

**A loop condition that never changes.** The three-line header hid the counter's
own initialiser from the range idiom, and the adjacent collapse folded it into
the header tail — `ShinyBonusS` printed **`0 < t`**.

**The collapse checked only the *next* statement for a use**, so it dropped a
line that set a name while something *later* still read it: **71 rules**. It now
refuses on a later **read** and allows a later **overwrite**, which is what keeps
`range(len(CustomLists.SpelunkUpg))` rather than `range(o)`.

## The inline map carried one rule's temporaries into the next

**19 of 57 logic functions changed what a later rule rendered as**, and it
compounded. Diagnosed properly after a first reading blamed tree-sitter: **a
fresh `Rewriter` renders the stable answer and a fresh parse tree with the same
`Rewriter` does not**, so the state is this codebase's own.

**The exported half was the dangerous one.** The same rule rendered two ways
depending on how it was asked for: visible nonsense from the CLI, and something
that **reads perfectly** in `_rules.json` while saying the loop counter steps a
second time every iteration.

**Both candidate fixes were built and measured, and neither was safe alone** —
clearing before collecting made 4 rules gain a dead line; also dropping the
assignment emptied an operand in expression position, leaving a rule ending on a
bare `or`. The fix is four rules together, and it is decision 46's seam.

After: **0 rules differ between two decipher orders**, from 2.

## The per-run counts were doubled, and the comment said they were not

`logic --markdown` deciphered the whole corpus **twice** — once for the pages,
then again inside `records_of` — while the comment above that call read *"Deciphered
once, then written three ways."* **Every per-run count came out at exactly
double**, which is why this file once recorded 526 marked proposals where the
file held 263. The pages are byte-identical after the fix.

---

## Layout and readability

| Longest line per rule | `_fold` alone | read pass alone | both |
| --- | ---: | ---: | ---: |
| worst rule | 3,552 | 1,454 | **1,040** |
| median | 76 | 73 | **65** |
| rules with a line over 120 | 329 | 281 | **155** |

The 1,040 is a sum the compiler did **not** right-nest, so the chain flattener
has nothing to take.

**Nothing the layout does changes what a rule says.** Of 1,070 rules, **653 are a
single expression and all 653 parse to the same expression after layout** —
compared as values, with sums flattened carrying the signs their addends actually
have, **so the bracket a divisor divides would show as a difference if it were
dropped.** The other 417 are procedures where every token survives in order.

**Read against the bundle by hand, twice**, including the two addends the
compiler wrote at the same nesting level rather than one deeper.

| Shapes a reader stumbled on | Before | After |
| --- | ---: | ---: |
| lines whose brackets do not balance | 34 | **0** |
| lines chaining three or more `then` arms | 90 | **2** |
| conditions bracketed where the next is not | 172 | **0** |
| `or` chains of four or more equality tests | 8 | **3** |
| labels naming several slots of one section | 41 | **0** |
| rules using a bare compiler letter as a counter | 163 | **34** |

**The residues are refusals rather than misses.** The 2 ladders are in value
position with no `return` to hang branches from; the 3 `or` chains each have an
arm asking something else, and folding the rest **would hide that arm inside a
list**; the 34 counters are read after their loop ends.

**The rename changes names and nothing else**: **0 of 1,070 differ once names are
blanked.** The check earned its keep — it caught a rule coming out with two
different values under one name, because renaming before the collapse changed
what the collapse would fold.

---

## The changelog's one-term bar

Terms on one rendered change line, counted on the maths with the assignment
target excluded.

| Terms | Task A22 | Task A26 | Task A33 |
| --- | ---: | ---: | ---: |
| 1 — correct | 53 | 84 | 74 |
| 2 | 15 | 5 | 3 |
| 4 or more | 13 | 0 | 0 |
| **more than one** | **30 of 96 (31%)** | 6 of 129 | **4 of 144 (3%)** |

The worst two lines were **22 terms and 953 characters** — whole `return`
statements. Neither survives.

### After Task A45, on 1.20b -> 1.20c re-derived

The bar is unchanged; what changed is that the rule now prints under the bullets,
so a count is checkable rather than asserted.

| | |
| --- | ---: |
| logic changelog pages | 8 |
| edit bullets across them | **23** (11 read as prose, 12 kept raw) |
| **bullets carrying an address -- a marked rule underneath** | **23 of 23** |
| bullets saying "in N places", N > 1 | 3 |
| bullets whose one marked place needs no count | 17 |
| bullets with no count, because none is checkable | 3 |
| marked runs across the patch | 22 added, 12 changed, 0 removed |
| rules shown whole in a ```diff fence | 0, and the path is gone |

**The brief's "12 edit bullets" was the raw half.** 11 read + 12 raw = 23, which
`changelog.md`'s own index line already printed as *"11 of 23 changes read as
prose"*. Two bullets carried a repeat count before this task and both counted
occurrences: `BoatUpgCostQty` 9 and `Summoning.WinBonus` 3.

**Three bullets have no count and none of them shows a gap**, because each has
exactly one marked run and a count of one is not printed either way. They are
`Summoning.RooCost` and `Summoning2.PtsLeftCook_P`/`_Y`, where the marking and
the term matcher bracket the same change differently.

### Counting places off the marking rather than off the term matcher

Two mechanisms, measured against each other over four adjacent pairs, 267 rules:

| | rules where the two counts agree |
| --- | ---: |
| every marked run counted | 239 of 267 |
| runs separated only by whitespace merged | 239 of 267 |
| **and runs made only of brackets dropped** | **255 of 267** |

The bracket rule is parity with what the term matcher has always done, and
`tokens.PUNCTUATION` was written for exactly it. On the two corpora that are
actually written: **at-the-time 125 of 143 bullets** match a marked run exactly
(18 do not, and **1** of those printed a count before); **re-derived 20 of 23**
(3 do not, and **none** printed a count).

### What the whole patch costs as marked blocks (Part C, measured only)

| | |
| --- | ---: |
| rules printed whole and marked | 20 |
| lines of rule added across the 8 pages | 461 |
| characters | 17,539 |
| median rule | 17 lines |
| longest -- `Summoning.WinBonus` | 78 lines |
| shortest -- the seven `RunCodeOfType` string retunes | 1 line each |

For scale, decisions 163 and 164 chose the term path against **3,580 characters
to find 80** on one rule. Seven of the twenty rules here are a single line,
because a string retune's whole rule *is* the change; thirteen would lose the
sentence saying what the change does if the bullet went. **The threshold was not
touched.**

---

**The four that remain are named rather than hidden**, and one of them is
genuinely one percentage reduction over two reads that already reads as a single
sentence.

**Rules shown whole: 9 → 7.** Six left by the line-diff route and four joined
because a balanced half-statement is no longer counted as a term.

**Changed `+` lines across whole-shown rules fell 34 → 23 on masking alone**, and
the 11 that went are exactly the compiler renames.

### Why a changed fragment gets no sentence

Over the archive's **48 adjacent pairs, 466 term edits**:

| | |
| --- | ---: |
| reads as prose | 208 |
| unbalanced — a cut through an expression | 126 |
| **balanced, holds one of the rewriter's own words** | **70** (13 whole clauses, 52 slices) |
| parses, no settled reading for its arithmetic | 62 |
| balanced, no word, still will not parse | 20 |

**5 more parsed only because a bare keyword was accepted as a name.**

---

## Inputs

| of 1,947 declared inputs across 975 rules | |
| --- | ---: |
| never appear in their rule at all | **1,303 (67%)** |
| read and never written — a genuine input | 561 |
| written before ever being read — the slot recycled | 50 |
| read as the input, then reused | 33 |

The header lists **594**, and **493 of 975 rules print no `inputs:` line**.
Re-measured on 1.20c off the rendered pages: **592 input sites across 481
rules** -- `t` 450, `i` 129, `s` 11, `r` 1, `n` 1.

**Naming them is not a backlog.** Evidence per input: 130 index exactly one named
container, 683 have only literals behind them, **1,134 have nothing at all** — and
**an input nothing in the game explains cannot be named by looking harder at the
game.**

**Requiring a container prefix cost 11 of 141 candidates, and all 11 were decision
22's failure exactly** — an input "indexing" a minified temporary.

## Spans

**698 `save.` subscripts have a computed index.** **504 (72%) are the rule's own
input** and **62 (9%) a loop variable with a derivable bound** — the brief had
scoped 378 as loop variables.

**25 spans written across 10 rules**, of 65 provable, every one checked by hand
against the bundle. Refused and counted: 322 not a loop variable, 55 arithmetic a
span cannot describe, 40 the whole container, 10 a loop reassigning its own
variable.

**Every derivable span sits inside a loop body** — 24 sites, none outside — so the
read was the only place it could appear **and the only place it was false.** 24
sites deduplicate to **11 notes**.

## Save slots as paths

**1,051 two-dimensional reads across 486 paths and 45 containers.** Walking the
chain finds **8,867 writes across 1,420 slots**, from 8,077 across 949; **471 of
the new ones are deep**. `Holes[11]` alone has 40+ deep slots written — **the row
with no honest name at depth 1 turning out to be nameable one level down.**

**`save.TowerInfo[9 + s]` cannot carry a proposal, ever, by construction.**
`find_slot_writes`/`find_slot_reads` only recognise a subscript that is a
tree-sitter `number` node, and the annotator's regex matches only a literal digit
string. Naming what that loop walks needs tracking `s`'s range — **a different
piece of analysis than either tool does.**

---

## Two bugs the work exposed

**`diff.canonical.unbracketed` deleted the bracket character rather than dropping
it as a token**, welding neighbours: `elif (t == 1):` reduced to `elif~ == 1:`.
**Ten rules differing by exactly one bracket compared unequal, inside the function
whose whole purpose is that they compare equal.** It also reduced `floor(x)` to
`floorx`, which another rule could spell for real.

**The suite was annotating today's bundle with last version's tables.**
`conftest.real_decipherer` was pinned to `Decipherer("1.19")` while the bundle it
reads is always the installed build — **the exact mismatch `cli/logic.py` refuses
at the command line, running unremarked inside the suite.** It surfaced as **17
tests skipping with "game bundle not available"**, a message untrue in both
halves. All 17 pass against the newer build and **none asserts a 1.19 value.**

## Known and not fixed

- `deletet[r]` in `Ninja.NinjaBonus` — the rewriter prints a `delete` expression
  without the space. Two sites.
- `Spelunk.ShopUpgBonus` opens `if (save.PlayerDATABASE == 1)` where the bundle
  says `if (1 == i)` — the inliner substituting an input.

## Colour and repeated reads (Task A49, measured on 1.20c)

**The corpus the highlighter sees.** 1,069 rules, **13,744 rendered lines** at the
88-column per-read layout -- not the 5,971 the brief carried, which predates that
layout. Constructs no Python lexer can colour, by lines:

| | brief | measured |
| --- | ---: | ---: |
| `then` (decision 62) | 354 | **394** |
| `[N ?name]`, a proposal | 151 | **195** |
| `[N = Name]`, confirmed | 93 | **118** |
| `is set` / `is not set` (decision 65) | 80 | **80** |
| `[9..17]`, a resolved span | 12 | **7** |
| a collapsed run | 7 | **9** |
| lines carrying at least one | ~530 | **763** |

**Kinds over the corpus**, 101,394 pieces, **94.4% of identifier tokens named**:
punctuation 34,092 · number 19,044 · operator 16,859 · call 8,339 · keyword 4,574
· string 3,656 · save 2,902 · cache 2,535 · invented 1,038 · table 606 · ours 489
· annotation 486 · marker 470 · comment 12.

**Names this project invented: 1,132 sites**, not the 691 the brief counted --
`index` 560, `temp` 301 (Task A33's scratch rename, uncounted), `index2..4` 120,
and `*_entry` 151.

**What renders plain**, and should: `t` 1,907 sites, `i` 604, `s` 592, `r` 297,
`_GenINFO` 274, then `Engine`, `gameAttributes` and the `ActorEvents_*` numbers.

**Table reads and where they point.** On the archived capture: **609 reads, 84
distinct names, 76 reaching a repository, 591 reads becoming links.** Ten sections
have more than one repository and cover **158 of those reads** -- `Research` three
(`ButtonTaskRepo`, `SushiRepo`, `SushiStationUpgradeRepo`), `Owlz` three,
`RiftStuff` three, and `HolesInfo`, `RANDOlist`, `Spelunky`, `NinjaInfo`,
`AlchemyDescription`, `FishPools`, `MonsterDrops` two each. Eight names reach no
repository: `AchBallzBonuses`, `ClassStatTypes`, `FlagReqs`, `NonAFKscreens`,
`RG_KillReq`, `RandoListo2`, `RandoMap`, `SummonEnemies`.

**Repeated reads, before and after.** Units spelled three times or more in one
rule **200 -> 160**; characters spent on repetition **30,714 -> 23,265**; hoisted
locals **23 -> 62**, four inside a body. 43 rules change. The brief's 250 units /
39,500 characters were counted without widening the unit over its pure call and on
an older corpus.

## Known and not fixed (Task A49)

- **The `SPAN` kind never fires on real output.** All seven span lines sit inside
  a comment, and decision 29 is why -- a span goes on the loop's header, which is
  a comment, and the maintainer's call is that a comment is one colour throughout.
  The kind and the `TOKEN` change that makes `9..17` one token are still right for
  the diff, where a retuned span now reports as one edit rather than three.
- **`generated/exported/1.20c/` was written with `--with-proposals`** and its
  `_rules.json` differs from the archived capture's on **117 formulas**. The
  archived copy is the one the app and the diff read, and it is the no-proposals
  output; `cli/logic.py` already warns about exactly this.
- **`Refinery.FuelCalc` disagrees with the bundle** in the value check
  (-10.169174 against 0.0), on 1.20c and before this task. Its text is byte
  identical either side of Task A49.

## What a renderer change does to a changelog (Task A52, 2026-08-31)

**The archive stores the deciphered logic as text, so our own rewriting reads as
the game changing.** The recorded case is 1.20b -> 1.20c: **247 changed rules by
default against 20 with `--rederive`**, with Tasks A33, A45 and A48 in between. Five
of Sailing's six were `if (len(x) > 0):` losing a bracket and
`return if X then A else B` unfolding into `if`/`else` -- both ours.

**That pair no longer shows it, and the mechanism is untouched.** The 1.20 family
was re-derived on 2026-08-31, so both readings are now **20**. The distortion was
washed out by rewriting the archive, not fixed; the next renderer change
reproduces it exactly.

**What the detector could not see.** Decision 96's warning keys on
`format_version`, which tracks the *shape of the exported data* and is declared
by hand per release. A pure renderer change alters no exported key, so it ships
`format: false` and the warning never fires. It fired on this pair only because
something unrelated had moved the counter. `renderer_version` (decision 220) is
the counter that covers it, and a changelog spanning one now re-derives both
sides rather than printing a number nobody should carry forward.

**The archive's labels, re-measured 2026-08-31 across all 51 captures.**

| | captures |
| --- | ---: |
| directory holds the build's short hash in the manifest | **46** |
| holds a real label | 5 |
| resolve to a label through `versions.toml` | **51 of 51** |

Not corruption: `run_extraction` records **the name of the output directory**, and
`capture`, `sweep` and re-derivation all extract under the hash while `update`
extracts under the label. The field is now `extracted_as` (decision 218) and the
label lives only in `versions.toml`. **`1.20b` resolves**, and its manifest
agrees -- the earlier note here that no capture's manifest said `1.20b` was true
when written and was fixed by the 1.20 family's re-derivation.

---

## How many rules are checked by nothing (re-taken 2026-09-03, on 1.20d)

**521 of 1,497.** Every figure below is 1.20d (`84cff975ded2`). It replaces the
98 of 1,069 measured on 1.20c: the corpus has grown by 428 rules and **419 of
the movement is those new rules**.

| | rules | was, on 1.20c |
| --- | ---: | ---: |
| corpus | **1,497** | 1,069 |
| `against_bare_values` runs | 973 | 967 |
| `against_bare_values` **cannot** run | **524** | 102 |
| `rules_against_the_game` compared | 334 | 334 |
| of those, the value check already runs | 331 | 330 |
| of those, it cannot | 3 | 4 |
| **in neither -- no check of any kind** | **521** | 98 |

**The number rose because of what the new rules are, not because anything
stopped being checked.** No rule the value check used to run has fallen out of
it: the count run went *up*, 967 to 973. Of the 428 newly extracted rules only
**9** can be run, and **419** are checked by nothing. They are overwhelmingly
branches that run statements for their effect and never return a value -- 324 of
the value check's refusals are now "ran off the end without returning" -- which
is the one shape neither half of it can take.

**As a share this is worse, and saying so is the point**: 9.2% of the corpus was
unchecked and 34.8% is now. The rules were always in the game; they were not in
the corpus, so they were not in the denominator either.

`against_bare` reaches all 1,497 and is a **drop** check: it cannot see a
rendering that keeps every token. The absurdity sweep judges values these rules
do not produce. **"0 missing of each kind" is silent about these by
construction.**

**The statement half wobbles by four rules on its seed alone**, so every figure
from it is plus or minus four.

**The checks read the installed bundle while `against_bare` hardcodes
`Decipherer("1.20b", ...)`.** `--version` selects the section names and the
bundle comes from Steam regardless. Anything comparing a figure here with an
older one has to check which bundle produced it.

## What checks the corpus, re-measured on 1.20d over 1,497 rules

| Check | Result |
| --- | --- |
| page against bundle (`against_bare_values`) | **973 of 1,497 run, 0 disagreements** |
| our rules against the game's own functions (`rules_against_the_game`) | **1,514 agree, 19 differ**, 334 rules compared |
| nothing dropped (`against_bare`) | **1 missing** string, all 1,497 rules |
| a rendering that keeps every token and moves (`distortion`) | **3** names assigned to themselves, all 1,497 rules |

**The four findings are all on rules the corpus did not hold before**, so nothing
that was clean has broken: `Holes2.CanWeBUY_Marbleize` drops a `'_'`, and
`killmonsterQuest.caveB` and `Stuff2.GemRewardfromPetMart` (twice) write a name
its own value. Each is a rule to read, and each exists to be read only because
the branch now arrives at all.

**`rules_against_the_game` compares the same 334 rules as before and every one of
the 19 differences is on a rule the corpus already held.** Nothing newly
extracted disagrees with the game's own function. The move from 14 to 19 is not
attributed here: the build and the save both changed with it.

## Which branches the bundle holds, and which the corpus does (1.20d)

**1,575 branches, 1,497 taken, 78 refused.** A branch is an `if` or a ternary
whose condition is exactly `"Name" == <the function's first parameter>`.

| Shape | Branches | In the corpus before |
| --- | ---: | ---: |
| `if`, a direct child of the function body | 1,069 | **all 1,069** |
| a nested conditional, `"A" == e ? ... : "B" == e ? ...` | 429 | 0 |
| a chained `else if` | 60 | 0 |
| an `if` under an enclosing guard | 17 | 0 |

**The old corpus was exactly the direct children and nothing else** -- 1,069
against 1,069, which is what says the miss was structural rather than a naming or
rendering gap.

**Three functions, before and after:**

| | corpus was | corpus is | called with |
| --- | ---: | ---: | ---: |
| `ActionBlock` | 1 | **22** | 22 |
| `ArbitraryCode` | 24 | **31** | 68 |
| `Holes2` | 41 | **68** | 41 |

**`ArbitraryCode` has 31 branches, not 70.** The 68 distinct literals it is
*called* with are not its branch keys: **37 of them it never tests**, and 35 do
not occur in its body at all. A literal passed to a dispatcher is not thereby a
branch key, and a count of call sites is not a count of branches.

**`Holes2`'s two gaps are not one number.** Called-but-not-held is now **0**,
down from 24 -- all 24 were a ternary chain. Held-but-not-called is **27**, which
was never 17: 17 is the size of the *overlap* between the 41 held and the 41
called, not of either gap.

**72 keys are written only as `"key" == e && doThing()`** and are not branches to
the extractor. They carry an effect and no value; the boundary is deliberate.

## What this task changed in the corpus

**63 of 1,069 rules** render differently: **57 shorter or level, 6 longer**, and
**9,063 characters removed** overall.

`generated/exported/latest/logic/_rules.json` was **already 46 rules stale**
before this task -- it is written on patch day and the naming pass has moved
since -- and is **98 rules** behind now. It is not regenerated here; the next
capture writes it.

| What the corpus carried | Rules |
| --- | ---: |
| a loop whose bound the body moves | 6 |
| a whole container compared to a number | 6 |
| a name assigned to itself | 1 |
| a claim that the game writes where it does not | 2 |
| a value carried backwards in time | 3 |
| a value substituted without its brackets | 4 |
| a counter renamed to `index` and then reassigned | 12 |
| two nested loops under one counter name | 1 |
| a named read whose subscript the rule rewrites | 3 |
| a name refused by a text-prefix collision | 12 |
| a dropped map key called `h` | 1 |
| the cache spelled two ways | 7 |
| a span note wrapped onto a line of code | 5 |

## Named values, and the loops that keep their letter

**21 rules gain a named value**, clearing **5,061 characters** of repetition,
and no rule gets longer. `Sailing.BoatUpgCostQty` spelled one 155-character
product three times in each of three branches.

**182 of the corpus's 227 range loops are renamed to `index`; 45 keep the
compiler's letter**, up from 34 -- a counter the body writes keeps its letter,
because `index` is a promise the next line breaks.
## Everything named, and what nothing reaches (Task A50, measured on 1.20c)

**One schema over seven backlogs**, so "how much of this game is named" is a
question that can be asked. `python -m idleonwikibot naming --report`.

| Subject | Rows | Confirmed | Proposed | Rejected | Nothing reaches |
| --- | ---: | ---: | ---: | ---: | ---: |
| save slot | 2,270 | 0 | 1,191 | 0 | 1,079 |
| section index | 500 | 84 | 347 | 0 | 69 |
| slot span | 7 | 0 | 0 | 0 | 7 |
| rule input | 592 | 0 | 426 | 0 | 166 |
| asset family | 354 | 36 | 28 | 0 | 290 |
| dispatch function | 236 | 56 | 0 | 0 | 180 |
| unread table | 136 | 0 | 4 | 0 | 132 |
| **all** | **4,095** | **176** | **1,996** | **0** | **1,923** |

**176 confirmed is the denominator**, and every one of them predates this work.
**47% of the rows are reached by no route at all**, each with the routes that
were run recorded beside it.

Proposals by band: **0.9 x 132**, **0.7 x 175**, **0.4 x 14**, **0.2 x 1,675**.
The 1,675 carry evidence and no name -- a route that says which system a thing
belongs to and not what it holds.

### The brief's figures against the tree

| brief | measured on 1.20c |
| --- | --- |
| 1,693 bare subscripts | 1,756 `save.X[N]` sites; **596 distinct slots** the corpus reads, **2,270** the bundle touches |
| 197 proposed annotations | **382** `[N ?...]` marks under `--with-proposals` |
| 124 confirmed annotations | **114** `[N = ...]` marks, over **65** distinct section+index sites, from 153 stored entries |
| 572 input sites | **592** across 481 rules -- `t` 450, `i` 129, `s` 11, `r` 1, `n` 1 |
| 268 of 304 families | **269 of 305** open, plus **71** excluded because another route names every file |
| 48 ragged section indices | **46** |
| 179 of 236 `_customBlock_` | **180 of 236**; `createPolygon` is the 57th corpus function and is not one |
| 97 string equalities | **99**, 74 distinct |
| 12 resolved spans | **7** rendered sites; 20 written as spans this run |
| `overrides/` 5,946 entries | **1,339** entries across 30 files; 5,946 is the TOML key-line count |

### What the impact half of the ordering is worth

**No save slot is read by forty rules.** `save.UserInfo[0]` at 30 is the most,
**14 slots reach ten**, and **383 of 596 are read exactly once** -- so impact has
a very short head and a flat tail, and multiplying by the bare count would send a
third of the queue to score nought.

Bundle reads are a different distribution and the wrong one: 1,888 slots, 61 at
forty or more, and the head is `PlayerMoveMaps[0]` at 1,989 and
`PixelHelperActor[0]` at 1,484 -- engine plumbing that no page prints.

### The dispatch functions, established rather than assumed

**237 definitions, 236 distinct names** (one name is defined twice). Of those:
**56 dispatch on a string key** and are the deciphered corpus; **149 take their
arguments straight**, so the compiler left no key and the body is one anonymous
rule; **32 take no arguments at all and every one is a data function** -- they
ship tables the extractor already reads as sections and have no rule to name.

So the shortfall is 180, not 179, and **a third of it is not a naming gap at
all.**

### The 8 tables the game's own logic reads and nothing models

The corpus reads **84 distinct shipped tables**; 76 reach a repository and 8 do
not -- `AchBallzBonuses`, `ClassStatTypes`, `FlagReqs`, `NonAFKscreens`,
`RG_KillReq`, `RandoListo2`, `RandoMap`, `SummonEnemies`. Those are the only
rows of the unread-table subject with anything behind them; the other 132 have a
width match, which is not a route.

## The handlers that read the game's tables (Task 11, 2026-10-01, on 1.22)

Decision 257 reopened on the maintainer's go; the decisions are in
`decisions/logic.md`. Measured on `49a106e5ea60` (1.22) against the archived
bundle, and on `47a60ba994e6` (1.21) for the changelog count.

| | 1.22 |
| --- | ---: |
| Non-returning bodies (`_event_`, `_customEvent_`, non-returning `_customBlock_`) | 1,463, 702 names |
| Of them reading `CustomLists` | 415 (297 / 93 / 25) |
| `init` bodies reading `CustomLists` | 52 (62 columns read only there) |
| `update` / `draw` bodies reading `CustomLists` | 0 |
| **Handlers rendered** | **462**: 297 `_event_`, 93 `_customEvent_`, 52 `init`, 20 `_customBlock_` |
| Blocks left out because the rule corpus renders them | 5: `ActionBlock`, `AFKcode`, `performETCaction`, `OfficeboxOrders`, `KilledMonsterType` |
| Behaviour classes unresolved | 0 |
| Render time | 261-359 s |
| Rendered | 7.9 M characters, 133,034 lines |

**The Chip Repository rotation is in `ActorEvents_548.init`**, the Lab's
setup code, and in no handler. Today's renderer printed it wrong four ways
before this task: the repeated `this._DN2 = floor(1000 * getRandom())` named
and moved above the `makeRandom` that seeds it, each of its lines left a bare
`value`; `len(ChipDesc) - 10` substituted into `len - 10 * (1 - d)`, printing
`(len - 10) * (1 - d)`; and `this._DN5 = i = t++` split into two steps.

### The statement renderer, re-taken

A117's two figures, on the old renderer and the new. The malformed-line test is
an assignment not set off by its own bracket or comma (`if null == r = ... :`,
`A and x = v`); an annotation's `N = Name` and the `with e = v` header are not
counted.

| | Old renderer | New |
| --- | ---: | ---: |
| Handlers with a malformed line (415 old / 462 new) | 316 | **0** |
| Raw JavaScript left in a callback | 584 lines in 148 | 0 |
| Lines where a compiler temporary is a receiver | 14,919 in 353 | 2,259 in 216 |
| Lines holding `e.gameAttributes` / `e = Engine.engine` | 5,512 | 519 |
| Rule corpus: rules with a malformed line (1,722) | 50 | 0 |

The 2,259 left are locals that hold game objects -- an array being filled
(`r.push`), a tween (`n.tween`, `n.value`), an actor (`o.dead`), the key event
(`e.keyCode`) -- which the rule corpus also leaves as the compiler named them.
`var e = this` is `this` and a write through the engine is `save.X`. The 519
engine bindings kept are ones whose letter is read some other way within
reach of the binding -- `_customBlock_initialize3` keeps 64 of 164, a loop
round each read counted -- which the rule declines rather than guesses.

### The rule corpus

**165 of 1,722 rules move on 1.22**, each accounted for by the change that
moved it, measured one change at a time (a rule can move under more than one):

| Change | Rules |
| --- | ---: |
| The value-naming pass stops at an effect (below) | 12 |
| The statement renderer: an assignment used as a value lifted or bracketed (110), an engine-alias write read as `save.` (54), a guard's effects as statements (10), a stepping chain written once (10), the `AddChatMessage` fold (1) | 160 |
| A leading comma list whose test folds statements, unfolded | 4 |
| An engine binding nothing reads dropped (5 of the 24 a follow-on: a dead store, an alias resolved, a loop letter freed; the last 4 a `x = []` that then collapses) | 24 + 10 + 4 |

`calls` and `params` do not move; `state` gains attributes in 23 rules, each a
read through the engine alias. The one line the malformed test still flags,
`createPolygon.MbsWireframe`'s `new IntMap()[0] = temp`, is a statement.

The value-naming pass was unsound on two rules before this task:
`RoyalG.OutpostROGbon` printed `(1 + X) * 10` for `1 + X * 10`, and
`AFKfoodsTimeRedux` defined a name above the name it reads. Five more had named
an assignment or a `createRecycledActor` call.

### What the changelog would gain

1.21 -> 1.22: **458 -> 462 handlers**; 4 new (`ActorEvents_741`, the Jelly
Operation: `_customEvent_JellyStuff`, `_event_14`, `_event_15`, `_event_Jelly`),
none gone, **78 changed**. One changes the columns it reads
(`ActorEvents_741._event_pressed` gains `Research[49][*]`). The largest:
`ActorEvents_623._customEvent_SummonStuff` (283 lines), `ActorEvents_713._event_4`
(112), `ActorEvents_741.init` (96), `ActorEvents_498._event_4` (92),
`ActorEvents_29.init` (90). Not built: whether the changelog compares handlers
is the maintainer's decision.

### Worked checks

- The rotation, from `logic/_handlers.json`: three seeded draws in order, the
  re-draw of a slot that repeats one, and the correction over all three slots
  (`18..23` pulled back by 10 unless Emporium bonus 37).
- Task 8's columns by column: `TaskShopDesc[*][*][5]` (the task board's
  purchase check, `ActorEvents_312._event_`, read through `this._DummyList`),
  `WorshipBASEinfos[*][6]` (`ActorEvents_340._event_3`, the trial's start),
  `CompanionDB[*][5]` (`ActorEvents_577._customEvent_CompStuff`, the sprite).

## What the handler record costs (Task 26, 2026-10-06, on 1.21)

| Step | Time |
| --- | ---: |
| Bundle loaded from the archive | 0.1 s |
| `Decipherer` (parse and rule corpus) | 27.2 s |
| `find_handlers` (458 handlers) | 11.7 s |
| `decipher_handler` × 458 | 341.1 s |
| Handler pages and `_handlers.json` | 10.0 s |

`logic --markdown` on 1.22 is 7 min 22 s in total, so the rule pages are
about a minute. Under cProfile the decipher is 636 s: `simplify_counted`
370 s, `name_repeated_values` 272 s, `rewrite` 251 s (overlapping).
`tables`, the field the labelling screen reads, is `tables_read` over the
syntax tree and needs none of the rewrite.

On 1.22: `_handlers.json` 8.5 MB, `logic/handlers/` 70 pages and 9.1 MB.

The record after the backfill, `generated/exported/<label>/logic/_handlers.json`:

| Build | Handlers | Distinct `Section[column]` reads | `logic --markdown` |
| --- | ---: | ---: | ---: |
| 1.20a | 458 | 1,473 | 306 s |
| 1.20d | 458 | 1,473 | 374 s |
| 1.21 | 458 | 1,473 | 343 s |
| 1.22 | 462 | 1,486 | (7 min 22 s, Task 23) |
