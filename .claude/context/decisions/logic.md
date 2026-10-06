# Deciphering and simplifying the logic

Read for anything under `logic/`, `diff/logic.py` or `tools/` value checking.
Numbers are global across this directory.

These start from the maintainer, 2026-08-24: *"some lines are still engine
garbage"* and *"the first math in some of the files is a bunch of intermediate
maths to get a final value."*

---

## What the output is aiming at

**39. Python-like pseudocode.** `for s in range(9):`, `if x > 50:`, `and`/`or`,
`"Tutorial" in sceneName`. Prose-style notation was rejected as too far from
something a reader can check against the bundle.

**38. Clean up the statements; do not fold a rule into one expression.**
- Many of the multi-statement rules **write to save state, and an expression
  cannot say that.** Always appending a derived "result" line was worse: a
  derived value that cannot honestly be derived is the plausible-looking answer.
- The cleanup carries its own weight: **829 intermediates are consumed on the
  very next line**, 750 of those a lone intermediate, so a peephole over adjacent
  statements collapses most of the noise with no dataflow analysis.

**62. Inline `if X then Y else Z` stays.** 789 sites, a deliberate exception to
39. It reads left to right in the order a person thinks it; `Y if X else Z` puts
the condition in the middle. **The audience is wiki readers, not Python
programmers.**

**64. The mechanical JS-isms.** `.length` → `len(x)` (284), `("" + x)` → `str(x)`
(335 + 135 unbracketed), `Object.keys` normalised, `* 1` and `+ 0` dropped
(detection must be **exact** — a probe also caught `* 1.5`).
- **`pow(x, n)` is left alone** at 422 sites. Already readable, and `**` would be
  worse for 62's audience.
- **E.** `Object.keys(x).length` is `len(x)`; a bare `Object.keys(x)` is
  `keys(x)`. Consequence: `call` and `keys` were being recorded in `calls` and
  printed in the **Uses** line of 74 rules **as though they were pieces of
  Idleon**. Excluded by name.

---

## Where a transform lives

**46, refined by 51. Notation goes to the rewriter (AST); positional work goes to `logic/simplify.py`.**
- A comparison flip is safest at the AST node, where the operator and which side
  is the literal are both in hand. Doing it over rendered text means re-parsing
  the ambiguity the AST already resolved.
- The statement transforms need the opposite: a statement and its **neighbours**,
  and in the container-alias case two statements that are **not adjacent**. The
  same name `e` aliases different things at different points, so a name→value map
  cannot express it — which is exactly why the inliner leaves intermediates behind.
- **51's refinement:** a `&&` or `?:` in *statement* position is the compiler
  writing control flow as an expression, and **only the tree says whether a given
  one is a value or a statement.** Those went to the rewriter.
- Rejected: folding everything into `rewrite.py` (mixes faithful-print with
  simplify), and returning a structured statement list (cleanest model, largest
  blast radius on every caller of a stable contract).

**Task A11 A. The transform goes wherever the question can be answered, which is not always where the shape is.**
- `hasOwnProperty` went to `simplify.py` against the pattern, **measured rather
  than aesthetic**: the compiler parks the container in a temporary, so at the
  tree the guard reads `hasOwnProperty(e, "K")` and **there is no way to tell a
  cache from a save attribute.** After de-aliasing it reads `cache.DNSM` and the
  question answers itself.
- Rendering at the tree and re-classifying afterwards was rejected: two places
  would decide one thing, and a membership test produced by `.indexOf` would be
  indistinguishable from one produced by a guard.

**47. A comma expression used as a condition is fixed, not left as residue.**
`_n_sequence_expression` split it with newlines and broke the head.

---

## The diff, and why formatting must never look like a change

**40. The logic diff normalises both sides rather than staging the reformat behind a capture.**
- **510 of 994 rules once "changed" and 13 really had.** Reformatting 467 rules
  would repeat that. The maintainer chose the durable fix.

**52. The canonicaliser reaches every notation rule and no structural one, and that is a property of the archive.**
- Measured on 1.19: of 514 rewritten rules it converges **254** — every
  single-line rule. The other **260** are multi-statement and their reformat is
  *structural* (a loop rewritten as a range, an alias folded away), needing the
  parse tree the rewriter had and an archived text no longer carries.
- **Reproducing the structural transforms on archived text was rejected**: it
  means re-deriving a parse tree from text the rewriter flattened.
- Decision 90 later generalised this to data and gave it the fix this lacked:
  **re-derive from archived inputs.**

**150. A compiler temporary renamed between builds is not an edit, and the fix is at the source.**
- `pb` and `qb` are the minified *type* argument of `__cast(expr, Type)`,
  reshuffled every build. **Eight such edits between 1.19 and 1.20, none of them
  anything the game did.** 75 term edits become 67.
- **`canonical.invented()` is deliberately narrower than `MINIFIED`**, which is a
  substring match and swallows `Lv0` (103 sites of real game data), `C2`, `W6`. A
  token is judged **whole**, and only when it carries no digits.
- **`canonical.mask` is one function**, reached by the term matcher, the
  rule-level comparison and the whole-rule line diff. 150 warned about this in
  the abstract; the whole-rule path proved it by being built afterwards and
  inheriting nothing.

**60. Bracket removal is limited to brackets that wrap the entire right-hand side.**
- 264 sites needing no precedence reasoning at all, which is the point. General
  precedence-aware stripping was rejected — **this project already learned what
  happens when brackets are treated as noise: 421 false diffs that hid 13 real
  ones.**
- A bug this exposed in `unbracketed`: it **deleted the bracket character and
  welded its neighbours**, so `elif (t == 1):` reduced to `elif~ == 1:`. Ten
  rules differing by exactly one bracket compared unequal **inside the function
  whose whole purpose is that they compare equal.** Brackets are dropped as
  tokens and the line re-rendered.

**48. Residue is stored in a sidecar `_residue.json`; `_rules.json` keeps its flat shape.** The archive already holds versions in the flat shape and `logic-diff` loads them.

**41. Engine garbage that survives is flagged and counted.** Silence would leave
no way to tell a finished pass from one the next patch outgrew. **Failing the
build above a threshold was rejected: a new pattern is nobody's fault and patch
day is the worst time to be blocked by one.**

**61. Task A11 closed `has-own-property` and `index-search` only.**
- **`engine-cast` is deliberately left despite being the largest category at
  134** — `__cast(expr, Type)` collapses only if the cast never changes the
  value, **and that is a thing to prove rather than assume.**
- **D. `index-search` does not reach zero, and the remainder is a real question.**
  33 sites use the position as a *value* — `y[x.indexOf(t)]`, "which player am
  I". One site is `t.indexOf("Crystal") == 0` where `t`'s type cannot be
  established, and `== 0` means "starts with" for a string and "is the first
  element" for an array. **The residue pattern stays broad**; narrowing it would
  make the count smaller and less true.
- **C.** `INDEX_TESTS` had to include `<=` and `>`, because the compiler writes
  `0 <= x.indexOf(y)` as readily as `x.indexOf(y) >= 0`, and the de-yoda flip
  runs on text after the tree has stopped asking.

---

## `DNSM` is a cache, not save data

**65. `DNSM` is the developer's cache of calculated values**, correcting decision
23 — which was right about where the data comes from and wrong about what it
means.
- **302 of 997 rules touch it, 2,242 sites, 262 distinct keys.** `DNSM` expands
  to `DummyNumbersStatManager`, and **1,040 of its keys end in `DN` or `zDN`**,
  which reads as a "do not save" convention and corroborates the maintainer
  independently.
- **The `hasOwnProperty` guard is a memoisation check, not a property test.** 55
  of 65 guards target it. Render it as the cache-miss it is, or the reader is
  told something technically correct and actually wrong.

**B. It renders `cache.DNSM`, and its guard reads `is not set`.**
- **Dropping the prefix was rejected:** unprefixed, `DNSM` reads like
  `CustomLists` — a shipped table — and sends a reader hunting for data that does
  not exist.
- `is not set` rather than `is not cached`, so `cache.X is not cached` never
  appears.
- **The two spellings are not unified.** Nothing available proves `DNSM` and
  `DummyNumbersStatManager` are one attribute rather than two.

**Task A37 kept the site's own spelling**, the maintainer overruling the brief's
recommendation to render both as `cache.DNSM`. 132 sites in 7 rules use the long
one. **The cost, stated so it is not rediscovered:** where a rule writes under one
name and reads under the other, one slot is counted as two — **but both sides pay
it identically**, so the comparison is unaffected and the page says what the
bundle said at that site.

**Open:** which of the other 120 `save.<container>` names are genuine save state
and which are caches. First entry on the developer question list.

---

## Inputs

**59. A rule shows its inputs as a presentation-layer header, not in the compared body.**
- They are the enclosing dispatch function's arguments — the rewriter strips the
  wrapper, so they read as free variables. **The first parameter is dropped:** it
  is the dispatch key, already spent selecting the branch.
- **Wrapping each rule as `def Rule(t, i):` was rejected**: it re-indents all 997
  bodies, so the diff reports **every** rule changed rather than the 260
  structural ones.

**63 / G. Input naming proposes and does not apply.**
- **All 1,802 input names are one or two characters** — `t` in 902 rules, `i` in
  826. Nothing is named, so there is no partial credit to build on.
- **It is inference, not proof**: `t` is the atom index in `AtomBonuses` and
  something else in the next function. Decision 22 is why it may not apply its own
  guesses — **a confidently wrong good-looking name is worse than `t`, because
  unlike `t` it does not admit what it is.**
- **The container prefix is required for a match**: without it `e[t]` reads as
  evidence that `t` indexes a container called `e`. That cost 11 of 141
  candidates, **and all 11 were decision 22's failure mode exactly.**

**The `inputs:` header lists what that rule reads, and nothing else.** Measured
over 1,947 declared inputs across 975 rules:

| | |
| --- | ---: |
| never appear in their rule at all | **1,303 (67%)** |
| read and never written — a genuine input | 561 |
| written before ever being read — the slot recycled | 50 |
| read as the input, then reused | 33 |

- The header lists **594** names now, and **493 rules print no `inputs:` line at
  all**. A rule with none prints nothing rather than an empty line, which would
  say the question was asked and came back blank.
- **The rendering was faithful; the header was not.** The bundle really does write
  `for(t = e++, …, t = CustomLists.PetStats[…].length; s < t;)` — the compiler
  reusing the enclosing function's own parameter slot as scratch.
- **A name read as the input and then reused stays and says so**:
  `inputs: t (read, then reused as a counter)`. Counting them as residue was
  refused — residue is engine garbage, and this is a faithful rendering.

**F. `write_all`'s decipherer is required, not defaulted.** The `--version`
contamination had two doors; the argument that made it possible was removed.
**A structural fix cannot be forgotten and a check can.**
- It surfaced a test passing for the wrong reason: `except Exception: pytest.skip`
  read a signature error as "game not installed" and the suite stayed green.

**The suite's shared decipherer is annotated against its own build's sections.**
Pinned to `"1.19"`, it deciphered today's build while naming indices out of the
**previous** build's tables — **the exact mismatch `cli/logic.py` refuses at the
command line, running unremarked inside the suite.** It surfaced as a *lie*: 17
tests skipping with *"game bundle not available"* while the bundle loaded fine.
All 17 pass against 1.20a and **not one asserts a 1.19 value.**

---

## Spans and computed indices

**Task A27. Seven tenths of the "loop variables" are the rule's own inputs.** Of
698 `save.` subscripts with that shape: **504 (72%) are the rule's own input**,
109 assigned earlier, **62 (9%) a loop variable with a derivable bound**, 18
free, 5 a counter the range idiom never converted.
- **`save.Ninja[floor(t)]` is not a span.** It is one slot chosen by the argument
  the caller passed, and a span there is the confident wrong claim decision 22
  forbids.
- The brief's regular expression **could not see the second bracket** of a
  two-dimensional read, so every `save.Holes[11][28]` counted once.

**A resolved span substitutes its bound inline and carries no footnote.**
`range(N)` is `0..N-1`, so the upper end is `offset + N - 1` and **never one slot
wider than the loop.**

**Task A29. A span goes on the loop's header, not on the read.**

```
for s in range(9):    # walks save.TowerInfo[9..17]
    if save.TowerInfo[9 + s] > 50:
```

- Attached to the read it said the line read nine slots. **At one iteration it
  reads one — more informative, and false, which is the trade this project does
  not make.**
- Measured: **every derivable span sits inside a loop body** — 24 sites, none
  outside. There was no correct outside-a-loop case to preserve; **that was
  checked rather than assumed.**
- `#` was chosen because it **occurs nowhere in the 1,070 rendered rules.**
- **A span belongs to the loop whose variable proved it**, not the loop it sits
  in. Two reads of the same slots are one fact: 24 sites → **11 notes**.

**Task A27 D. The minified engine classes name themselves, so nothing is inferred.**
The bundle carries `X.__name__ = "fully.qualified.Name"` for **1,075 classes, and
not one minified letter is bound to two of them.** `new l()` is
`haxe.ds.StringMap` **because the bundle says so.**
- **The receiver is dropped for `Script` and named for everything else** —
  dropping `Utils.contains` would put an engine utility in the Uses line as though
  it were a piece of Idleon.
- **The receiver is resolved per site on the parse tree, never by its letter.**
  `t.getAnimation`, `t.getX`, `s.push` are **local values**; a rule keyed on the
  letter would have turned five method calls on a value into what looks like a
  plain function.
- `Utils.contains(x, y)` is `y in x` — **read in the bundle, not inferred from the
  name**: its own `contains` is a loop comparing each element.

**The inline map belongs to one rule, and a value never goes into a target.**
- `rewrite()` cleared `_inlined` **with the assignment that filled it**, and
  `_collect_inlinable` renders candidates through `_node`, which substitutes
  whatever `_inlined` holds — on the right of that assignment, **still the
  previous rule's map**. **19 of 57 functions changed what a later rule rendered
  as**, and it compounded.
- **A target is a place.** Substituting there produced
  `me.getWidth(s) = me.getWidth(s)`.
- **The inliner never refused a value carrying `++`.** `h = t[u++]` chains onto
  one increment, so substituting stepped the counter twice. The peephole has
  refused this since Task A06; the inliner got away with it **only because the
  stale map usually left the name behind.**
- After: the corpus is **order-independent** — 0 rules differ between two decipher
  orders, from 2 before.
- **The exported pages held the more dangerous half:** the same rule rendered two
  ways depending on how it was asked for — visible nonsense from the CLI, and
  something that *reads perfectly* in `_rules.json` while saying the loop counter
  steps twice.

---

## Making a change findable

**163. A line of a rule shown whole carries one read.**
- Measured on `KillPerKill`: **3,580 characters shown to find the 80 that
  changed.** The maintainer's own rule — *one mathematical object per line* —
  applied to the body. **A length threshold was offered and rejected**: of three
  worked cases, two hold one read each and the third holds two, and length has
  nothing to do with it.
- A factor that is only literals, inputs and maths **rides along with the read
  above it**, which is what keeps `/ 100` under the bonus it is a percentage of.
- **A name in neither list counts as a read**, so a function the next patch
  introduces gets its own line rather than being folded silently into a bonus.
- Two alternatives measured and dropped: *anything not a bare number* splits 95
  lines the rule leaves alone; *recursing into a factor's brackets* made
  `KillPerKill` **worse** — 2 changed lines became 5 — because the two sides then
  split differently.
- **The stored rule text is not touched.** Asserted by a test that joining a
  wrapped line's pieces rebuilds it word for word.

**164 was the right measurement and the wrong question.** It counted 1 of 10
whole-shown rules as a repeated-subexpression ternary and concluded the wrapping
was the whole fix. **Which rules matters**: `KillPerKill` and `RooCatchFishQTY`
were the two a reader most expects a sentence for.
- The fix is not a matcher taught to see through a repeat. It is that **the line
  diff over the wrapped rule already lands on whole factors**, and within one line
  pair `difflib` has one place to put the run. `changes()` pairs each changed line
  with the near-identical line it rewrote (≥80%) and runs the token matcher over
  that pair alone. **9 rules shown whole become 7.**

**The gate is that every edit must read as a sentence**, not merely balance its
brackets. Under bracket balance alone one rule prints its old ternary as a single
**Removed** line carrying four terms — the wall the bar exists to remove.

**A fragment holding a rewriter word is a term only when it parses as a whole conditional clause.**
Over 48 adjacent pairs, 466 term edits: 208 read, 126 unbalanced cuts, **70
balanced and holding a word** (13 a whole clause, 52 a slice through one), 62
parse with no settled reading. **5 parsed only because `_Parser.primary` accepted
any identifier-shaped token as a name**, so a bare `and` read as a reference to
something called `and`. A keyword is refused as a name now.

**148 / 149. A changed fragment is read as a sentence with its maths under it.**
- **The maths stays** — *"if there is any math involved … include that."* A
  reading is a way into the expression, not a replacement for it.
- **The fragment is parsed whole, and one unaccounted token means no reading.**
  That is why it is a parser and not a set of patterns: **a sentence covering half
  an expression reads as complete, which is worse than the expression.**
- **A call keeps the name the bundle gives it.** An English word per call would be
  a hand-maintained file saying what the bundle already says.
- **Only four arithmetic shapes are named**, all provable on the tree. A fragment
  that parses but is none of them gets no reading — *"some arithmetic happened to
  a bonus"* is not worth a sentence, and guessing which kind is decision 22 in a
  new place.

**The parser learns one conditional clause, and the branch names itself.** The
*condition* is the sentence — *"a branch for `t >= 70`"* — and each read goes on
its own line with the arithmetic that is only about it, **copied from the build
rather than described.** The context is derived: the largest subtree still holding
exactly that one reference. **Naming the arithmetic instead was refused** — it
means inventing a fifth reading.

**Bracket recursion is back, conditional, and only where a rule is shown whole.**
163's objection was real **and it was about *matching***. So `wrap(deep=True)` is
a **display** step; the shallow wrap stays what the line pairing matches on.
Deepening the pairing cost two rules their term readings — 163's warning in the
place where it applies.

| Terms on one changed line | Before | After |
| --- | ---: | ---: |
| 1 — correct | 53 | 86 |
| 2 | 15 | 9 |
| 4 or more | **13** | **0** |

**30 of 96 lines carried more than one term; 10 of 132 do**, and the ten are
named rather than hidden.

**An edit found in more than one place says so, and says only that.** It reads
`, twice` — **not "in both branches"**, which the fragment cannot support: a
fragment does not know its neighbours.

---

## Readability (Task A33)

*"I want you to critically look at every single output logic file and tell me if
you think its human readable."*

**The compiler's associativity brackets are dropped where a rule is shown whole; the sum's own bracket is not.**
`ResearchEXPmulti` chains 21 bonuses written `A + (B + (C))`, so the last addend
arrived carrying twenty-one closers. Three limits, each a wrong number avoided:
- **The chain's own bracket stays.** `1 + (A + B) / 100` flattened gives
  `1 + A + B / 100`, and **the divisor then divides the last bonus rather than the
  sum.**
- **Only `+`.** `A - (B + C)` is `A - B - C`, and redistributing a sign is an edit.
- **Display only.** `_rules.json` and the shallow wrap are untouched.

The word-for-word promise narrows to: **the tokens are the build's own and in
order, and only a bracket can go.**

**A loop counter is called `index`, and it is the only name this package invents.**
- **A counter over a range is the single value in the corpus whose meaning is
  exhaustive and comes from the code rather than a guess.** 129 rules; the other
  34 keep their letter, because something after the loop still reads it.
- **The rename runs last, after every pass that moves a statement.** Renaming
  earlier changed what the collapse would fold, and one rule came out with two
  different values under one name. Verified: 0 of 1,070 differ once names are
  blanked.

**A condition is written one way, whatever branch it came from.** A real `if`
arrives unbracketed and a ternary arrives wrapped, so one rule asked the same
question 26 times and bracketed the first 17. **Whether a branch began life as a
ternary is not something a reader should be able to tell from the page.**

**A returned ternary ladder of three arms or more is written as if/elif.**
`Minehead.Button_uHave` chains 59 arms into 2,568 characters.
- **Two arms are left alone**: unfolding a choice between two values into four
  lines spends attention to say less.
- **Once a ladder unfolds, the whole of it unfolds**, and arms are counted
  wherever the compiler wrote them, not down the else side alone.

**An `||` chain of equality tests on one subject is a membership test.** Folded
only when **every** arm tests the same subject against a literal, at four arms or
more — an arm asking something else makes it a different question, and folding the
rest **would hide that arm inside a list where nobody would look for it.** The
order stays the game's **and so do its repeats**: one rule really does ask
`t == 999` twice, and dropping it would be editing the game rather than reading it.

**A label that names several slots of its section names none of them.** A ragged
label is worked out from where the game reads the entry, so it is really *the rule
that reads this slot* — good evidence when one rule reads one slot, and **no
identification at all** when one rule reads `MapDetails` at five indices and all
five come out labelled the same. 23 names, 41 reads, none printed now. **The test
lives in `repos.overrides` and both the page and the report ask it: a label the
page prints and the report calls unknown is worse than either alone.**

**A long read spelled three times or more is named once, after what it is made of.**
The name is the container the read starts from — `PlayerDATABASE_entry` — not
`chosen` or `this_player`, which are guesses about meaning, and **not the last
container the subscript consults on the way**, which names something else
entirely. Two guards, each asking about the thing it is about; **one blunt
question instead refused 14 of the 15 reads worth naming.**

**A comma list is one value in a value position and several statements in a statement position.** 17 rules were rendered with a newline inside a bracket, so **neither line balanced and neither was anything a later pass could read either.**

**Nothing in this task drops anything the game does, and that is measured.**
`core/tools/checks/against_bare.py` takes every `_customBlock_` call, every `getGameAttribute`
read and every string literal off the parse tree of each branch and looks for it
in that branch's own rendered text: **0 missing of each, across all 1,070 rules.**

---

## The value check (Task A37)

**All six decisions are about one read having one name.** The check draws a random
value per read, so a read spelled one way on the page and another in the bundle
draws two numbers and the rule cannot be compared at all. **That safeguard is Task
35's and is not weakened anywhere** — every change makes the two sides *agree
about a spelling*, never makes the check quieter about a difference.

**A convention is only unified alongside the case it must still keep apart.**
Every one has a test making a read that is genuinely different and asserting the
two do not collapse. **A convention that merged two different reads would let the
two implementations agree about a mistake — the single failure the whole
comparison exists to prevent — and it would look exactly like progress in the
count.**

**The bundle side reads the engine's class registrations itself rather than importing `logic.engine_names`.**
- Importing the page's resolver would be shorter and exactly right per site — **and
  would put the one decision about what a receiver is called on both sides of a
  comparison whose whole basis is that they were worked out apart.**
- So it is read again and **deliberately dumber**: a flat scan with no scope walk.
  Where a local shadows a class letter the two sides disagree, and that is
  **reported as spelled differently, which is loud, rather than quietly agreed
  about.** One rule pays it. **The cost is visible and bounded; a shared mistake
  would be neither.**

**A loop the range idiom cannot count says `while cond:`.** `for (cond):` names no
variable and walks no sequence, on a page that claims to be Python-shaped. **No
construct is added to the statement runner** — a `while` becomes the same
`("loop", …)` a `for … in range` already becomes. The rename runs last and
**refuses a header still carrying a `;`**: one with work left in it is a loop
`while` cannot describe.

**`hasOwnProperty` is split the way `logic.guards` splits it, but only where the container's root is provable.**
The question means two things: of the cache it asks whether a value has been
*worked out yet*; of anything else, whether the key is *there*.
- **The limit is measured: deciding from the unfollowed name cost 21 rules.**
  Hence "provable root or nothing" rather than "not the cache". Four rules stay
  unchecked, and the maintainer chose that over moving the split into
  `core/tools/checks/statements.py`, which both sides share.

**An index annotation is stripped of the characters that end an argument.**
`Talent(1, 289 = WOAH, THAT WAS FAST!)` — the comma splits the argument the
annotation sits inside, so anything reading the page back sees three arguments
where the rule has two. **Widening the checker's label pattern instead would have
made it guess where an argument ends, which can eat a real one.**

**`!x` is `not x`, and `e++` alone on a line is `e += 1`.** Both are the
compiler's spelling of something the page's language already has a word for.
**Reworded only in statement position, and that is the whole of why it is safe**:
which side the operator sits on decides what the *expression* is worth, so
`s = e++` and `s = ++e` differ by one and both keep the compiler's spelling.

---

## Naming a read the rule spells over and over (Task A49, 2026-08-30)

**207. The threshold is characters saved, and it is scaled to the name.**
*(Revises Task A33's `_LONG_READ = 40`.)*
- A length threshold is **true of one occurrence and false of forty-seven**:
  `save.UserInfo[0]` is 17 characters and `ArbitraryCode.AddChatMessage` spends
  799 of them on it. **197 of the repeated reads in the corpus sat below 40**, and
  that is where the repetition actually was.
- It is wrong the other way too, which the brief did not say and the measurement
  did: `save.AnvilPAstats[2]` is spelled **25 times** and `AnvilPAstats_entry` is
  nearly as long as the read, so naming it clears **nine characters** and costs a
  reader a name. `save.DummyList[2]` at 23 sites clears eleven. Both are refused;
  `save.DummyList[2]` at **39** sites clears 43 and is taken.
- **The bar is the name, never the read.** Scaling it with the read's length asks
  a hundred-character read for more repeats than a forty-character one -- and the
  long read spelled three times is the case the pass exists for. `WeeklyBoss.TaskQTY`
  was refused outright by a bar that scaled with the read.

**208. A name goes to the top of the scope where the read is the same read.**
*(Extends Task A33's refusal, which was right and too narrow.)*
- Lifting `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` **above** the loop
  really would be one value standing for many. **Inside the body it is one
  value**: `index` is fixed for the iteration and the read is the same read every
  time it is spelled. The pass had only ever been asked about the top of the rule.
- **Outermost scope first, then inwards.** A read the top of the rule can take, it
  should take, or the same read is named once per branch that spells it. What is
  left for the body pass is exactly what the outer one had to refuse.
- **Both guards stay, and the second is asked about the body it lands in.**
  Nothing is lifted across a write to its container (asked about the whole rule --
  a write after the loop still makes the read before it and the read after it two
  different values), and nothing across an assignment to any name it mentions.

**209. The unit is the read plus one pure call.** `AFKcode.AnvilPA` spells
`floor(save.AnvilPAselect[index])` **sixteen times**; naming the read alone
hoisted the inner 24 characters and left `floor(...)` written out sixteen times
over. Only `PURE_CALLS` -- one of those returns a value and touches nothing,
where a `_customBlock_` writes to the game's cache and a name standing for one
would stand for a write. **Exactly one call deep**, because two would be a rule
about how much of an expression counts as a read.

**210. A hoisted local takes a name its own read states.**
- `CustomLists.RANDOlist[54 = BaseBreedChance]` **says** what slot 54 is, so the
  local is `BaseBreedChance_entry` and not `RANDOlist_entry`, which names the
  container and throws the better name away. Using a name already written in the
  line being hoisted is reading, not guessing.
- **A proposed slot keeps its `?`** -- `?WishCounts_entry` -- the maintainer's
  call, overruling the brief's refusal. A local spelled `WishCounts_entry` is
  indistinguishable from one the atlas confirmed, and the `?` is the whole of what
  says nobody has agreed to the name. It is not a valid identifier, and neither is
  `?ninja`, which `--with-proposals` already writes in the same rules.
- **Never a bare `?name`.** `floor(?ninja)` proposes a name for the rule's
  *input*, not for the slot: it is the subscript, and naming a read after its
  subscript is naming it after the container the subscript consults on the way.
  It is also the same word for every read in the rule -- `Ninja.ItemStat` has four
  -- so it tells none of them apart where `NjEQ` and `Ninja` do. Measured, it
  produced `?ninja_entry`, `?ninja_entry2`, `?ninja_entry3` **and
  `?ninja_entry3_entry`**, a local named after another local.
- **A container this pass already named is not a container**, for the same reason.
- **Renamed after annotating, in `simplify.rename_hoists`.** The slot names do not
  exist when `simplify` runs -- `Annotator.annotate` puts them in afterwards -- so
  the choice is made again with the annotated read in hand. That is the only
  reason it is a separate step.

**211. Nested hoists are defined innermost first.** Two reads can be one inside
the other, and the pass takes the outer first because it works longest-first.
Written in that order the outer definition spells out a read the line below it
names, and **uses a name before it exists**.

**Measured on 1.20c.** 43 of 1,069 rules change; hoists **23 -> 62**, four of them
inside a loop or branch body; units repeated three times or more **200 -> 160**;
characters spent on repetition **30,714 -> 23,265**. Six locals take a confirmed
slot name and seven a proposed one. `tools/checks/against_bare` reports **0
missing** of each of its three kinds across all 1,069 rules.

**Five hoists the old pass made are now refused**, each clearing less than its own
name is long: `Holes2.Cost_FountainUPG` (two), `Holes2.Fountain_UpgUnlocked`,
`Ninja.ItemStat` and `RunCodeOfTypeXforThingY.OverkillStuffs`.

---

## A rendering that keeps every token and means something else (Task A51, 2026-08-31)

*(Unnumbered: another worker was live in the tree. The architect assigns the
numbers.)*

**How many rules are checked by nothing: 98 of 1,069.** Crossing the rules
`against_bare_values` cannot run against the rules `rules_against_the_game`
compared -- 102 and 334 on 1.20c, overlapping in four. **83** if a recorded
oracle answer counts as a check; 93 rules have one and 15 of those are in the 98.
`against_bare` reaches all 1,069 and is a *drop* check: it cannot see a rendering
that loses nothing. **"0 missing of each kind" is silent about these by
construction**, which is why the corpus carried a dozen distortions no check
could have found.

**The measured numbers are 1.20c's.** The recorded 1,070 / 973 / 337 are 1.20b's,
and the checks default to `--version 1.20b` while reading the *installed* bundle,
which is 1.20c. Read the label off `load_bundle()` before comparing with an older
figure.

**The value check's statement half wobbles by four rules on its seed.** Its
"a read is spelled differently on each side" verdict depends on how far a loop
got, so the draws decide it; changing the seed alone moves 967 to 963. Any
coverage figure from it is plus or minus four, and two rules changed status in a
run where their text did not change at all.

### The inliner refuses; it does not rewrite

**A value is not substituted where the substitution would stop being true.**
Three conditions, all decidable on the tree, each measured before it was taken:

- **the substitution crosses a write to a name the value reads.**
  `t = __cast(s.h[_], Array)` bound in a loop's initialiser, read in the loop's
  condition, with the body's first act `s = t[e]`: from the second iteration the
  page indexed an item where the game indexed the map. Six rules, five of them
  the `while r < len(o = keys(i))` shape nobody had noticed.
  **The wider rule -- refuse whenever the loop writes a base -- was measured and
  refused**: it costs four rules a temporary that buys nothing, because the
  definition and the use are one after the other with nothing between them
  touching the base. `o = o[str(...)] + 1` followed by `s[r] = o` is what that
  reads like.
- **the use runs before the assignment.** `createPolygon.MbsWireframe` walks `t`
  in one loop and sets `t = getWidth(s)` in the initialiser of the next;
  `Ninja.door` tests its own input `i` against -1 and is reassigned four clauses
  on. Allowed where a loop encloses both, since every pass but the first reads
  what the pass before wrote.
- **the value could rebind at the use.** `o = 1 + Ninja(...) / 100` dropped into
  `i * o * (...)` read `i * 1 + Ninja(...) / 100 * (...)`. Bracketed, and
  `shorten` takes back what proves unnecessary.

**A left-behind temporary is not a defect; a wrong loop is.** Where the inliner
refuses, the rule reads `t = ...` above the loop, which is what the game wrote.

### An alias is a place in time

**A value goes where a value is wanted, never into an assignment's target.**
Task A29 established that in statement position; in *expression* position the
de-aliaser rewrites a whole block header, and a comma sequence there carries an
assignment along with the reads. That produced `save.AFKtarget = save.AFKtarget`,
and also `save.PlayerDATABASE = 0` in `Labb.Dist` and
`CustomLists.GodsInfo = ...` in `Divinity.Bonus_Minor` -- two claims that the
game writes where it does not. Only a **bare** name being written is protected;
`e.Field = x` still becomes `save.DNSM.Field = x`, which is the pass's purpose.

**An alias reaches only what comes after it.** The map was seeded with every name
the rule ever aliases, so the path went in above the assignment as well as below.
Six rules compared a whole container to a number -- `if cache.DNSM == -1`,
`"QTYowned" == CustomLists.ChipDesc[floor(i)]` -- where the game tests its own
input and the compiler reuses that letter as scratch further down.

**It is threaded through a block, not copied into one**, because `var` is
function-scoped: `e = save.DNSM` set inside an `if` is still the cache after it,
and copying per block costs four rules a bare letter. **Except where the block
leaves the rule**: a branch ending in `return` runs only when the lines below it
do not.

**A chain writes every name in it, and a header assigns.**
`s = cache.DNSM.LabzzDist2 = 0` is the counter's initialiser and a cache write in
one line; a walk over simple statement assignments saw neither, so `s` looked
settled to the one container path it is *also* given and the alias went into the
counter. `Labb.Dist` read `while save.PlayerDATABASE < 7` and
`e = save.PlayerDATABASE++`.

### A name is a promise

**A counter the body writes keeps the compiler's letter.** `index` says the name
holds the loop's index, and the compiler reuses one letter inside a loop -- the
counter, then the cache four lines on -- so the rename produced
`index = cache.DNSM` in twelve rules. **182 of the corpus's 227 range loops are
renamed; 45 keep their letter**, up from 34.

**A nested loop over the same letter is a different variable.** Renaming straight
through gave `PostOfficeINFO.SpecificBonus` an inner `for index in range(3)`
inside a loop already called `index`, and the inner then looked as though it had
been named, so nothing renamed it and the collision stood.
`Holes.CosmoPtsLeft` still nests two loops over `s`, and that one is the game's:
`s` is read before the loops, so neither may be renamed at all.

**The cache has one name.** The game reads its scratch under `DNSM` and under
`DummyNumbersStatManager`; the page repeated whichever the rule reached for, 126
sites across seven rules, and four spelled it both ways within themselves.
`DungeonStat.HP` set `cache.DummyNumbersStatManager.PlayerHPmaxDN` and added
`cache.DNSM.DungeonStats.maxHp` two lines later.

### A read is not only its head

**A read's subscripts are containers too.**
`save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)]` is a different slot every time
the rule writes `RNGdropIDdn2`, and `DungeonCalc.RNGdropID` writes it eleven
times -- so a name for it, lifted to the top, gave the page
`while DungUpg_entry == -1`, a loop whose test can never change. Three rules lose
a name that was not true.

**Container paths are compared segment by segment, never as raw text.**
`save.AnvilPA` is a prefix of `save.AnvilPAselect` as a string and neither is
inside the other; `AFKcode.AnvilPA` writes one and reads the other, so the text
comparison refused a name it should have taken. Twelve rules gain one.

**A map key called `h` is not the accessor.** `.h.` is the Haxe map's backing
object and comes off; `HourlyKillsMAP.h.h` is the accessor and then a key, and
taking both left `HourlyKillRate.SurvivabilityPCT` subtracting the whole map
instead of one number. No drop check sees it -- the attribute the read starts
from is still there and only the key went.

**A span note is never wrapped.** `layout._without_note` exists to keep one
whole, and looked for two spaces before the `#` where `spans.COMMENT` writes one
-- so it found nothing and five notes wrapped, leaving `- 1]` under the loop as
though it were code. The separator is the span pass's own constant now.

### The check that can see a distortion

**`core/tools/checks/distortion`.** Two questions, both decidable on the tree and
neither needing an environment: **a loop bound the body moves**, and **a name
assigned to itself**. It finds **0 of each over all 1,069 rules** now, and **6 on
the corpus as it stood before this task** -- five moving bounds and one
self-assignment.

**Both sides are asked about the bound.** `Ninja.GenerateItem` really does rebind
its counter and its bound inside the loop, so a page repeating that is faithful;
asking only the page would report it. **A counter step is not a rebinding**, or
every loop in the corpus is a finding.

### Naming a value the rule works out over and over

*(The maintainer's request, 2026-08-30, pointing at `Sailing.BoatUpgCostQty`.)*

**Every candidate is a complete operand at some level of the expression**, never
a run inside one -- which is the whole of why it cannot change a sum: `a - b - c`
has no sub-run that could be lifted. Bracket groups are opened and each level
split at its loosest operator in turn.

**Refused where the value could change between its spellings**: any name the rule
assigns, or a container written anywhere but by a plain statement above the first
spelling. **The definition goes past every write it reads, blocks included** --
`CauldronStats.LiquidCap` sets `cache.DNSM.CauldStatDNh20` below two `if`s.

**A rule that is one returned expression is left alone.** A definition line moves
it from the value check's expression half to its statement half, and a tidier
page is not worth a rule joining the set nothing checks.

**21 rules, 5,061 characters of repetition, and no rule gets longer.**
`Sailing.BoatUpgCostQty` spelled one 155-character product three times in each of
three branches and now reads `if cost < 1000000 then floor(cost) else cost`.

**It costs four rules of value-check coverage**, measured with the pass on and
off: the blind spot is 99 without it and 103 with it. Naming a value changes
which reads each side draws, and the statement runner compares those. The
maintainer asked for the pass knowing the page is the deliverable; the number is
here so the trade can be taken back.

---

## The shapes a dispatch chain reaches the bundle in (Task A74, 2026-09-03)

**Unnumbered: task A71 was in flight when these were taken. Number them on merge.**

### A branch is looked for at any depth, in an `if` or a ternary

`branches_of` walked `definition.body.named_children` -- the direct children of
the function body -- and matched only `if_statement`. Measured on 1.20d
(`84cff975ded2`), that finds **1,069 of the 1,575** branches the bundle holds,
and the 1,069 it finds are **exactly** the corpus: every direct `if` was already
extracted and nothing else ever was.

The other 506 are the same construct in two other spellings:

| Shape | Branches |
| --- | ---: |
| `if`, a direct child of the body | 1,069 |
| **a nested conditional -- `"A" == e ? ... : "B" == e ? ...`** | **429** |
| a chained `else if` | 60 |
| an `if` under an enclosing guard | 17 |

**The nested conditional is the larger cause by seven to one, and is what the
minifier makes of a chain whose arms are all values.** The chained `else if` is
real and is the smaller half.

**There is no second cause among the plain `if`s.** Direct `if` branches are
extracted at 1,069 of 1,069, which is the same fact as the corpus matching the
direct children exactly.

### A branch is taken only where the dispatch key alone decides it runs

Between a branch and its function body stand some number of conditions, and each
is settled against the key. A condition built only from tests on the key --
`"X" == e`, `0 == e.indexOf("X")`, `-1 != e.indexOf("X")`, and any `!`, `&&` or
`||` over those -- has a definite answer for a given key with nothing left to the
runtime, so it is discharged. **Chain position is the ordinary case**: a later
link is reached exactly where the earlier keys did not match.

**Deciding this by evaluating the condition against the key, rather than by
listing the guard shapes that are safe, is what keeps it one rule.** The first
version discharged a prefix test only, and refused 25 branches under
`-1 != e.indexOf("Prowess")` and `"FISTICUFF" == e || "SPEAR" == e` -- guards the
key settles just as completely. Each would have been a case of its own.

### A guard the key does not settle refuses the branch, with its reason

**A sequence expression is refused even where its last element tests the key.**
`if (DNSM.SkillStatsDN = 0, DNSM.SkillageDN = 0, 0 == e.indexOf("Mining"))` zeroes
two attributes before it tests anything, and a branch lifted out of it would lose
them -- so the rule would be quietly wrong rather than absent. Six `SkillStats`
Mining branches and seven `skillstats2` Trapping branches sit behind exactly this.

**51 branches are refused for a guard, 27 for sitting inside a condition**, and
each is named with the guard in the bundle's own words rather than counted.

### A ternary arm renders with an explicit `return`

The arm is an expression where every other rule's body is a statement, and it
**is** the function's value for that key. Rendering it bare would leave those
rules unable to be run by the value check's statement half, so the corpus would
grow while the share of it anything checks fell further than it had to.

### A branch is an `if` or a ternary, and the short-circuit spelling is not one

The game also writes `"key" == e && doThing()`, which is `if ("key" == e)
doThing()` to a reader. **72 keys appear only that way and do not reach the
corpus.** They carry an effect and no value, so there is no formula for a page to
show and no value check could ever run one. The count is recorded here because
the next reader is entitled to know the boundary is deliberate; where it moves,
the shape belongs in the same walk as the other two.

### A row with no reader was a claim about the extractor

`RandoListo2` was recorded during the naming work as having **one** entry read by
a named rule -- row 8, by `Summoning2.BonusAmountcook` -- and the other fourteen
were therefore named from their contents, there being no reader to name them
after. Against the larger corpus it is **three**: rows 13 and 14 are read by
`Holes2.Cglunko_upgBon` and `Holes2.Cglunko_upgCost`, two branches of a minified
ternary chain that nothing extracted.

**"Nothing reads this" is a statement about how far the extractor sees**, and it
was worth acting on only while the extractor saw everything. Any naming route
that turns on a row having no reader wants re-running now.

`.claude/context/decisions/identification.md` still carries the figure of one.
**It is not corrected here**: task A71 has that file open, and a stale number is
cheaper than a merge conflict in somebody else's tree.

---

## A function with no chain in it (Task A115, 2026-09-07)

**251. A function that dispatches on nothing is one rule, and the rule is the
function.** Measured on 1.21 (`47a60ba994e6`): the bundle holds **236 distinct
`_customBlock_` functions** and 84 of them have a string chain a reader can name
branches by. The other 152 have one body. **100 of those return a value of their
own, and each is now one rule**: the key is the function's own name, because
there is no other, and **every parameter is an input** -- nothing was spent
selecting a branch, which is what `Branch.params` drops the key for elsewhere.

**The key is enough to tell one apart, so nothing is saved to say so.** No branch
key in the corpus is its own function's name -- 0 of 1,578 -- so
`getLOG.getLOG` in `_rules.json` says what it is, and the record's shape, which
the archive and the logic diff depend on, does not move.

**The corpus goes 1,578 rules to 1,678 and 87 functions to 187, with all 1,578
existing rules byte-identical** -- record for record, formula, calls, state and
inputs alike.

**What the count is for.** **49 of the 100 are called by an already-rendered
rule, from 908 call sites, and 356 of the 1,578 rendered rules -- 23% of the
corpus -- reach at least one of them.** A reader following a formula out of a
rendered rule was landing on a name with no page behind it, at that rate:

```
GetTalentNumber 225 sites in 100 rules · Companions 124 in 74 · EtcBonuses 118 in 69
StampBonusOfTypeX 112 in 81 · getLOG 110 in 58 · AchieveStatus 98 in 43
CardBonusREAL 75 in 59 · ArcadeBonus 72 in 61 · MainframeBonus 60 in 38
```

The other 51 are called by no rendered rule and 8 by nothing in the bundle at
all. They are taken anyway: the boundary would otherwise need re-deciding every
build, and a function nothing calls today is exactly what the next patch turns
on.

**No size cap, and the largest is 58 KB.** `TalentCalc` is 58,368 source
characters against the corpus's previous largest rule at 17,788, and
`CastAttackofID1` is 50,768. The 100 are 322,848 characters against the
corpus's 975,524 -- a third more source for 6% more rules. A cap is a filter,
and a dropped rule is invisible to the next reader while a long one is on the
page.

**252. Which functions may be taken whole is decided by the author's marker,
and it is the one place here that is not decided by shape.** A chain is
recognisable -- a string tested against a parameter is a shape and nothing else
has it. *"The whole function"* is not: every function in the bundle returns
something, so shape cannot separate a rule from a helper or from the runtime.
`_customBlock_` is the game's own statement that a function is one of its
blocks.

Measured, and it is not theoretical: walking every function the bundle writes as
a property finds **`handleTouch`, `addEventListener`, `assemble` and `__onKey`**,
which dispatch on strings -- of touch phases and device events -- and would have
arrived as four rules of the engine's own.

**253. A zero-argument function that carries the marker is not a data section.**
Every data section takes no arguments, and `Definition.is_data_function` says so
for the whole pipeline. **32 unrendered `_customBlock_` functions take none
either, and 16 of them return a value**: `CritChance`, `CritDamage`,
`PlayerHPmax`, `PlayerMPmax`, `PlayerSpeed`, `Dungon` and ten more -- blocks
that read everything they need out of the save. The exception is made in
`dispatch_by_function` alone and `is_data_function` is untouched, so what
section extraction evaluates is exactly what it evaluated before.

**254. A whole-function rule takes the shortened name; a branch keeps the
bundle's.** `RENAME` existed to print a call more readably, and now four of its
five entries name a page: `GetTalentNumber` is cited as `Talent` by 100 rendered
rules, `StampBonusOfTypeX` as `StampBonus` by 81, `CardBonusREAL` as `CardBonus`
by 59, `EtcBonuses` as `EtcBonus` by 69. A page under the long name would leave
every one of those citations pointing at a name the index does not list, which
is the dead link this task is about, moved rather than closed. A branch is
untouched: its function and key are what every saved rule and every archived
capture is keyed by.

## What an event definition is, measured (Task A115, 2026-09-07)

**255. An event definition returns no value, and the dispatch walk finds nothing
in one.** The bundle holds **1,391 event definitions spelling 631 distinct
names** -- a handler is written once per actor that answers to it. Measured
across all of them:

| | |
| --- | ---: |
| definitions | 1,391 |
| distinct names | 631 |
| returning a value of their own | **0** |
| branches the dispatch walk takes | **0** |
| branches it refuses | **0** |

**Their parameter is an event code compared numerically** -- `5 == e` is a
click -- and never a string, so there is no chain to find. **The 46 that a
count of `return` in the text reports is 55 measured, and every one of them is
inside a nested `runLater` callback**: that is the callback's value and not the
handler's, and reading it as the handler's makes a function that only spawns and
draws look like a rule. This is 112's warning about counting text, on a second
subject.

**They are walked anyway, and that is the point of the change.** The locator
could not see one before -- they are object properties and `find_definitions`
matches assignments -- so `find_property_definitions` is the second walk, and
`dispatch_by_function` puts the handlers through the same scan as everything
else. Today it finds nothing, and the build that gives a handler a string chain
has it rendered without anybody noticing the gap first.

**Only the handlers, of 7,663 property functions.** The rest are the engine's
own, and four of them do dispatch on strings; see decision 252.

## Where the corpus stops: a function that returns nothing (Task A117, 2026-09-08)

**257. A function that computes no answer is not a rule, and the corpus stops
there. That line is now a decision rather than an accident of what `scan`
finds.** Measured 2026-09-08 on 1.21 (`47a60ba994e6`).

| | distinct | in the corpus | left out |
| --- | ---: | ---: | ---: |
| `_customBlock_*` returning nothing | 66 | 14 | **52** |
| `_event_*` | 463 | 0 | **463** |
| `_customEvent_*` | 168 | 0 | **168** |
| **total** | **697** | **14** | **683** |

**The 14 are in because they hold a string chain, and that test has never been
about whether a function returns anything.** `GrowImgInstREAL`, `ActionBlock`,
`killmonsterQuest`, `DungAction`, `AFKcode`, `TaskProgress`, `ItemUsed`,
`KilledMonsterType`, `performETCaction`, `AdjustImgInst`, `ColosseumAction`,
`DoActionOnActor`, `OfficeboxOrders`, `givReward`. So "a rule returns a value"
is a line the whole-function mode draws (decision 251) and the chain does not,
and the corpus already holds side-effect code -- `GrowImgInstREAL` is also one
of the 41 rules that carry what they draw, from
`overrides/names/logic_kinds.toml`.

**The reason is that nothing this project has can check a procedure.** The value
check runs a rule against the game's own answer and needs a return; the
changelog reports arithmetic that changed and a procedure has none. A rendered
run of engine calls would be the only thing in the corpus that no check reaches,
sitting under a heading that says these are the game's rules.

### The three measurements that settle it, and not taste

**The cross-link argument that carried the whole-function mode does not carry
here.** Decision 251 turned on how many unrendered functions a rendered rule
calls: **49 of 100, from 908 sites**, reached by 356 of the 1,578 rules of the
time. For these it is **17 of the 683, from 39 sites**, reached by only **24 of
the 1,678** --
`CreateMonster` at 8 sites, `AddStatusToMonster` at 6, `DropSomething` and
`giveEXP` at 5 each, and thirteen more at one or two. The dangling link this
would repair barely exists.

**The name is not the unit, so the volume is not the one a count of names
gives.** 631 handler names are **1,391 definitions**: `_event_Updating` is
written 37 times with 36 different bodies, `_event_Portal1` 144 times,
`_event_OffscreenPortals` 109. Keying on the name would render one arbitrary
body per name and drop 928 others silently. **They can be named, and this is the
part worth not re-deriving**: each sits in a prototype object literal reachable
by a walk --

```js
A["scripts.ActorEvents_198"] = Oq, Oq.__name__ = "scripts.ActorEvents_198",
Oq.prototype = E(ua.prototype, { _event_Updating: function (e) { ... } })
```

-- and matching each handler's enclosing object against the `X.prototype =`
assignment, then `X` against its own `__name__`, resolves **all 1,391 of 1,391
across 212 classes with no collisions**. The honest unit is
`scripts.ActorEvents_198._event_Updating` and the honest volume is **1,443
documents and 9,147,826 characters of source -- 7.0 times the 1,298,372 the
whole corpus is cut from**.

**The output is not fit to publish, and that is a fact about the renderer.** All
683 render without one failure in 189 seconds, to 5,908,816 characters and
89,866 lines against the corpus's 906,771 and 12,001. But the simplifier was
built for an expression and these are runs of statements:

| | |
| --- | ---: |
| carrying the compiler's temporaries raw (`e = Engine.engine`, then `e.gameAttributes.X = ...`) | **498 of 683**, 9,821 lines |
| printing an assignment inside a comparison -- `if null == g = 59:` | **271 lines across 40**, against 6 lines in 1 rule of the corpus today |
| opening with `this.wrapper.enabled`, the behaviour's own on-switch | 462 of 683 |
| rendering to nothing, the body being `{}` | 6, five of them blocks |

### What would change the answer

**A renderer that renders a statement.** The blocker is not the question of
whether behaviour belongs on a page -- `LevelUp` reads well and says something
true about the game -- it is that two thirds of the output states the minifier's
plumbing as though it were the game's, and 40 functions state something that is
not valid at all. Fix that and the question is worth putting again.

**The event handlers and the `_customBlock_` procedures go together, and that
holds under test.** Splitting them looks attractive -- the 52 blocks are
uniquely named and called from the corpus, the 1,391 handlers are neither -- but
`_event_KILL` is **211 rendered lines of drop logic that also calls
`MonsterKill`**, not a forwarder to it. A split puts half of what happens on a
kill in each document.

**`_customBlock_GiveItem` is the case the table cannot express.** It is defined
twice, once returning a value (13,649 characters) and once not (610). Returning
a value is a property of a definition and not of a name.

## The handlers that read the game's tables, beside the rules (Task 11, 2026-09-30)

Decision 257 stands for the rule corpus. These decide how the code outside it is
rendered. Unnumbered: other workers were live when they were taken. Measured on
1.22.

**The set is every body that reads `CustomLists` and is not a rule: `_event_*`,
`_customEvent_*`, a `_customBlock_*` that returns nothing, and `init`.** 467
bodies: 297, 93, 25 and 52. `init` is in because the Lab's Chip Repository
rotation is in `scripts.ActorEvents_548.init` and in no handler, and 62 table
columns are read only in an `init`. No `update` or `draw` body reads
`CustomLists`. Rendering all 1,463 non-returning bodies was declined: the other
996 read no table, and the set is chosen for what it answers.

**A body is named by its behaviour class: `ActorEvents_548.init`,
`ActorEvents_1._event_KILL`.** A handler's own name repeats -- 702 names over
1,463 bodies -- and the class resolves every one (A117: 1,391 of 1,391). The
`scripts.` prefix carries nothing and is dropped.

**Handlers stand beside the rules, never in their record set.** They have their
own records (`logic/_handlers.json`), pages (`logic/handlers/`) and app page
(`/handlers`), built on the rule browser's template. `_rules.json`, the rule
browser, the logic diff and the checks do not see them, so no consumer has to
filter to keep decision 257.

**How statements render:**

- **Statements folded into a condition unfold.** `if (A && (s1, s2, B)) body`
  is `if A:` / `s1` / `s2` / `if B: body`. Exact because the compiler emits
  that shape only where the `if` has no `else`: 132 on the handlers, none with
  one.
- **An assignment used as a value is lifted where it always runs first, and
  parenthesised everywhere else.** `if (108 + (s = e++) <= 109 or ...)` becomes
  `s = e`, `e += 1`, `if (108 + s <= 109 or ...)`. Where it does not always run
  -- the right side of `and`/`or`, an arm of a conditional -- it keeps its
  parentheses: `(s = e)`. No line shows an assignment without them.
- **A function passed to a call is a block under that call.**
  `runLater(700, function(e){...}, this.actor)` is `runLater(700, this.actor):`
  with the body indented beneath. The call keeps the game's name, and one form
  covers `runLater`, `runPeriodically` and the tween listeners alike. A closure
  alias of `this` is `this`.
- **A drawing handler's context is `graphics`.** `e.drawString(...)` is
  `graphics.drawString(...)`; a bare `drawString` would leave `alpha = 0.5`
  saying nothing. A write through the engine alias, `e.gameAttributes.X = v`,
  is `save.X = v`.
- **A guard that tests an assignment of a number literal folds away.**
  `null == (r = _ = e = 0) && (r = 0)` is `r = _ = e = 0`: the value is never
  null, so the guard never fires. `_` keeps `temp`, the name the rule gives the
  compiler's scratch register everywhere else it appears.

**A column read through a field is findable by that column.** Each handler
carries a list of the `Section[column]` pairs it reads, following an alias set
in straight-line code: `this._DummyList = CustomLists.TaskShopDesc[shop][t]`
then `this._DummyList[5]` lists `TaskShopDesc[5]`. The text keeps
`this._DummyList[5]`, because the field outlives the line and other code reads
it; substituting would misstate the code.

**The sharing and substitution passes do not cross an effect.** The
simplifier was written for expressions, and on statement code it moved
`this._DN2 = floor(1000 * getRandom())` above the `makeRandom` that seeds it,
printed `len - 10 * (1 - d)` as `(len - 10) * (1 - d)` by substituting a
shared name into text, and split `this._DN5 = i = t++` into two steps. These
are bugs on either corpus and are fixed for both.

**The changelog does not compare handlers.** How many changed between 1.21 and
1.22 is measured and reported; comparing them is the maintainer's separate
decision.

## Where the handler record comes from, and what latest/ keeps of it (Task 26, 2026-10-06)

**`update` writes the record; nothing new is added to write it.**
`run_update` has called `write_handler_export` for every new build since
Task 11, so each build captured from here on carries `logic/_handlers.json`
and `logic/handlers/`. The builds exported before that (1.20a, 1.20d, 1.21)
are written once with the existing `logic --markdown --version <label>`. A
handlers-only flag would save the rule pages' ~1 minute of ~7 and is not
worth a second path; a cheap tables-only record (~40 s) would serve the
labelling screen but not the handler browser, and adds a second file shape.

**The parse is not the cost, so sharing it buys nothing.** On 1.21 the
bundle's parse is 27 s of ~7 minutes; deciphering the 458 handlers is 341 s,
in the rewriter (`simplify_counted`, `name_repeated_values`).

**The labelling screen keeps its text hint.** It names the right command,
and after the backfill appears only for a build exported outside `update`.
A link into the command runner needs prefill the command page does not have.

**`exported/latest/` leaves the handler export out.** `logic/handlers/` and
`logic/_handlers.json` are 17.6 MB on 1.22 that the archived bundle
rebuilds; they join `images` and `find.sqlite` in `latest.EXCLUDED` and the
`.gitignore`, and the copies committed in `5258d710` are untracked. The rule
pages and `_rules.json` stay committed.
