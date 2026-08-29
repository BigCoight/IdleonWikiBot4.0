# Deciphering and simplifying the logic

Read for anything under `logic/` or `diff/logic.py`.

These start from the maintainer, 2026-08-24: *"some lines are still engine
garbage"* and *"the first math in some of the files is a bunch of intermediate
maths to get a final value. It's not much easier than the original right now."*

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


38. **Clean up the statements; do not fold a rule into one expression.** A rule
    that is a procedure keeps reading as a procedure. Folding was rejected because
    only some of the 271 multi-statement rules are pure computations — many write
    to save state, and an expression cannot say that. The rejected third option,
    always appending a derived "result" line, was worse: a derived value that
    cannot honestly be derived is the plausible-looking answer the first principle
    exists to forbid. The cleanup carries its own weight anyway — 829 of the
    intermediates are consumed on the very next line, and 750 of those are a lone
    intermediate rather than a chain, so a peephole over adjacent statements
    collapses most of the noise without any dataflow analysis.

39. **The output targets Python-like pseudocode.** `for s in range(9):` rather
    than `for (9 > i):`, `if x > 50:` rather than `50 < x &&`, `and`/`or` rather
    than `&&`/`||`, `"Tutorial" in sceneName` rather than
    `-1 != …indexOf("Tutorial")`. The renderer already writes `if (…):` with a
    colon, so this finishes a direction it had started rather than beginning a new
    one. Prose-style notation was rejected as too far from something a reader can
    check against the bundle.

40. **The logic diff normalises both sides rather than the reformat being staged
    behind a capture.** Reformatting 467 rules would otherwise report almost
    everything as changed, which is the failure this project has already been
    bitten by — 510 of 994 rules once "changed" and 13 really had. The maintainer chose the
    durable fix over the one-off: the diff compares canonicalised forms, so
    formatting can never again masquerade as a game change. This lands in
    `logic/diff.py`, which Task 03 moves, so the two must be sequenced.

41. **Engine garbage that survives the pass is flagged in the output and
    counted.** Silence would leave no way to tell whether the pass is finished or
    whether the next game patch introduced a shape nothing handles. Failing the
    build above a threshold was rejected: a new pattern is nobody's fault and
    patch day is the worst time to be blocked by one.

46. **Notation transforms live in the rewriter (AST); statement-level transforms
    live in a new `logic/simplify.py` that runs a positional peephole over the
    rewriter's rendered output.** The two families answer to different scopes. A
    comparison flip -- `9 > i` to `i < 9`, and the `<=`/`>=` boundary the brief
    warns about -- is safest decided at the AST node, where the operator and which
    side is the literal are both in hand; doing it over rendered text would mean
    re-parsing the very ambiguity the AST already resolved. The statement-level
    transforms need the opposite: a statement and its neighbours, and in the
    container-alias case (`e = save.DNSM` … `e.AtomBonCalc1 = s`) two statements
    that are not adjacent. That is a *positional* pass -- the same name `e` aliases
    different things at different points, so a name→value map (what
    `_collect_inlinable` is) cannot express it, which is exactly why that inliner
    leaves the intermediates behind. Regex over our own generated output is
    explicitly sanctioned by the brief and the standards, so the peephole reads the
    rendered lines rather than the tree. Rejected: folding everything into
    `rewrite.py` (mixes faithful-print with simplify and grows the 480-line file
    the state doc says to otherwise leave) and returning a structured statement
    list from the rewriter (cleanest model, largest blast radius on every caller of
    a stable contract).

47. **The comma-expression-as-condition corruption is fixed as part of this task,
    not left as residue.** the maintainer's quoted rule renders `if e = save.DNSM` then a
    newline then `!hasOwnProperty(…)`: a sequence (comma) expression used as an
    `if`/`for` condition, which `_n_sequence_expression` splits with newlines and
    so breaks the head. It is a pre-existing rewriter bug rather than one of the
    five named transforms, but the acceptance rule cannot read as pseudocode while
    it stands, and the fix -- hoist the leading assignments out as their own
    statements before the `if`, keep the last element as the condition -- overlaps
    the container-alias and short-circuit work anyway. Leaving it in the residue
    count was rejected: it would fail the one acceptance criterion the maintainer named by
    hand.

48. **Residue is stored in a sidecar `_residue.json`, and `_rules.json` keeps its
    flat `{name: body}` shape.** The rule browser (Task 07) needs the residue
    flags machine-readable, but the archive already holds five versions of
    `_rules.json` in the flat shape and `logic-diff` loads those old files. A
    sidecar `{name: [pattern, …]}` beside the existing file leaves every archived
    version and the diff loader untouched and needs no dual-schema shim. Nesting
    `_rules.json` into `{name: {body, residue}}` was rejected: one file, but it
    changes the schema the archive and the diff already depend on and pushes a
    back-compat branch into both Task 03 and the archive.

49. **Task 06 lands before Task 03.** The diff normalisation of decision 40 is
    written into `logic/diff.py` in its current home; Task 03 later moves the
    finished module to `diff/logic.py`. Task 03 has not started (still blocked
    behind 01 on the board), so there is no new home to write into yet, and the
    two must not run at once because both touch that file.

*Numbered 50, not 46. Two workers appended to this file at the same time and
both reached for 46; the logic-simplification decisions kept the number because
they were written first and are cited from Task 06.*

51. **Statement-position `&&` and `?:` become control flow; a refinement of 46,
    not a departure.** Decision 46 split the work as "notation in the rewriter,
    statement passes in `simplify.py`". Two transforms sit on the seam and went to
    the rewriter, because they need the parse tree the simplify pass does not have:
    a `&&` used as a statement and a `?:` used as a statement are the compiler
    writing control flow as an expression, and only the tree says whether a given
    `&&`/`?:` is a value (inside a condition, left alone) or a statement (turned
    into `if`/`if…elif…else`). The rewriter also gained the sequence hoists 47
    named -- comma-operator side effects lifted out of a condition and out of a
    `return`. What is left for `simplify.py` is exactly the positional work 46
    described: de-alias, loop idiom, chained split, adjacent collapse. A fifth
    pass, dropping `X = X`, was added there too: the rewriter's own single-use
    inliner turns `e = save.DNSM` into `save.DNSM = save.DNSM`, a dead no-op the
    peephole removes.

52. **The diff canonicaliser reaches every notation rule but no structural one,
    and that is a property of the archive, not a bug.** Measured on 1.19: of 514
    rewritten rules it converges 254 -- every single-line rule, whose reformat is
    notation it can reproduce on text. The other 260 are multi-statement and their
    reformat is *structural* (a loop rewritten as a range, an alias folded away),
    which needs the parse tree the rewriter had and an archived text no longer
    carries.

    So captures either side of this task report those 260 as changed, once, and
    cannot be reconciled without the old bundle. Reproducing the structural
    transforms on archived text was rejected: it means re-deriving a parse tree
    from text the rewriter flattened, which is the plausible-looking
    reconstruction the first principle forbids.

    Every capture from here is produced by the same pipeline, so two of them
    compare cleanly. Decision 90 later generalised this shape to data and gave it
    the fix this decision lacked: re-derive from archived inputs.

59. **Each rule shows its inputs (`t`, `i`) as a presentation-layer header, not in
    the compared body.** the maintainer, seeing `t` used but never set in `AtomBonuses`, asked
    for the parameters to be shown: they are the enclosing dispatch function's
    arguments -- `_customBlock_AtomCollider(e, t, i)` -- and the rewriter strips
    that wrapper to show each branch alone, so they read as free variables. The
    first parameter is dropped: it is the dispatch key, already spent selecting the
    branch. The signature is carried on `Deciphered.params` and rendered as an
    `**Inputs:**` line on the page and an `inputs:` line in the CLI, but **not**
    written into `_rules.json`. Putting it in the body -- wrapping each rule as
    `def Rule(t, i):` -- was rejected: it would re-indent all 997 rule bodies, so
    the logic diff would report every rule changed across the pre/post boundary
    rather than the 260 structural ones (decision 52), for a signature that is the
    same for every rule in a function anyway. Presentation-layer keeps the diff
    stable and the page readable.

60. **Bracket removal is limited to brackets that wrap the entire right-hand
    side.** 264 such sites across 116 rules, where the outer bracket provably
    spans the whole expression — `x = (a * b)`. Those need no precedence
    reasoning at all, which is the point. General precedence-aware stripping was
    rejected: `(a+b)*c` and `a+b*c` are different sums, and this project already
    learned what happens when brackets are treated as noise — 421 false diffs
    that hid 13 real ones. If the general stripper is ever wanted it gets its own
    task and its own golden-corpus review, rather than riding along with the safe
    change.

61. **Task 11 closes `has-own-property` and `index-search`, and nothing else.**
    Those are 65 and 29 rules and both are mechanical.
    `Object.prototype.hasOwnProperty.call(X, "K")` is `"K" in X`; an `.indexOf`
    compared against `-1` or `0` is a membership or a prefix test.
    **`engine-cast` is deliberately left despite being the largest category at
    134** — `__cast(expr, Type)` collapses to `expr` only if the cast never
    changes the value, and that is a thing to prove rather than assume. Leaving
    134 rules flagged is the honest answer until someone proves it.
    `engine-behavior` and the two loop categories stay as residue: Task 06 took
    the tractable loops already, and what is left is genuine engine internals.

62. **Inline `if X then Y else Z` stays as it is.** 789 sites across 350 rules,
    and a deliberate exception to decision 39's Python-like target. The current
    form reads left to right in the order a person thinks it; `Y if X else Z`
    puts the condition in the middle, which is the thing people find hard about
    that syntax. The audience is wiki readers, not Python programmers.

63. **Input naming is its own task, and it proposes rather than applies.**
    Measured: 902 rules declare inputs and **all 1,802 input names are one or two
    characters** — `t` in 902 rules, `i` in 826, `s` in 71, `n` twice, `r` once.
    Nothing is named, so there is no partial credit to build on.

    It is split from Task 11 because it is a different kind of work. Every
    transform in Task 11 is provable — `x = (x + 1)` is `x += 1` and a test says
    so. Naming `t` is inference: it is the atom index in `AtomBonuses` and
    something else in the next function, and the only evidence is how it is used.
    That is the index-atlas problem again, so it takes the same shape — ranked
    proposals with evidence to `docs/`, confirmed by the maintainer into an override.

    Decision 22 is why it may not simply apply its own guesses. A minified name
    is not a name; a confidently wrong *good-looking* name is worse still,
    because unlike `t` it does not admit what it is.

64. **The mechanical JS-isms go in Task 11 too.** `.length` becomes `len(x)`
    (284 sites), `("" + x)` becomes `str(x)` (335), `Object.keys(x)` is
    normalised (31), and arithmetic identities like `* 1` and `+ 0` are dropped
    (~74, and the detection must be exact — the survey's probe also caught
    `* 1.5`). These were not put to the maintainer individually: they are unambiguously
    mechanical and unambiguously in the direction decision 39 already set, so
    the architect included them. Any of them can be struck.

    **`pow(x, n)` is left alone** at 422 sites. It is already readable, and `**`
    would be worse for the audience decision 62 is written for.

65. **`DNSM` is not save data. It is the developer's cache of calculated
    values.** The maintainer, 2026-08-25, correcting decision 23 -- which was right
    about where the data comes from and wrong about what it means. The `save.`
    prefix claims "the player's saved state", and for DNSM that is false.

    Measured: **302 of 997 rules touch it, across 2,242 `save.DNSM.<key>` sites
    and 262 distinct keys.** `DNSM` expands to `DummyNumbersStatManager`, and
    "Dummy" is this codebase's word for scratch state. **1,040 of its keys end in
    `DN` or `zDN`**, which reads as a "do not save" convention and corroborates
    the maintainer independently.

    - **The `hasOwnProperty` guard is a memoisation check**, not a property test.
      55 of the corpus's 65 guards target `save.DNSM`. `if !hasOwnProperty(DNSM,
      "AtomBonCalc1")` means *"if this has not been computed yet, compute it"* --
      render it as the cache-miss it is, or the reader is told something
      technically correct and actually wrong.
    - **Task 10's save-slot analysis needs re-reading against this.** "55
      attributes" and "55 DNSM guards" agreeing exactly wants checking rather than
      assuming.

    **Open:** which of the other 120 `save.<container>` names are genuine save
    state and which are caches. Not readable off the bundle; first entry on the
    developer question list.


---

## Task 11's decisions, awaiting numbers

**Unnumbered on purpose.** Another worker was appending to `decisions/port.md`
while this ran and had already reached 113 -- and 110 is claimed twice across
the two files as it is. Numbering these from here would have been the third
collision. The architect assigns them.

**A. The transform goes wherever the question can be answered, which is not
always where the shape is.** Decision 46 split notation to the rewriter and
statement passes to the peephole, and five of Task 11's six transforms follow it
straight: `.length`, `Object.keys`, `("" + x)`, the arithmetic identities and
the `.indexOf` sentinel tests all need the operator, which operand is the
literal, or what type a receiver is -- questions only the tree answers.

`hasOwnProperty` went the other way, to `simplify.py`, and the reason is
measured rather than aesthetic: the compiler parks the container in a temporary,
so at the parse tree the guard reads `hasOwnProperty(e, "K")` and there is no
way to tell a cache from a save attribute. By the time the peephole has
de-aliased, it reads `cache.DNSM` and the question answers itself. Rendering it
at the tree and re-classifying afterwards was rejected: two places would decide
one thing, and a membership test produced by `.indexOf` would be indistinguishable
from one produced by a guard, so the second pass could rewrite the wrong one.

**B. `DNSM` is rendered `cache.DNSM`, and its guard reads `is not set`.** The
maintainer, 2026-08-26, answering the question decision 65 left open and
overriding the brief's instruction to leave the prefix alone -- that instruction
existed only because the question was open.

Three routes were put up. Dropping the prefix entirely was rejected: unprefixed,
`DNSM` reads like `CustomLists` -- a shipped table -- and sends a reader hunting
for data that does not exist, which is the confusion decision 23's prefix was
introduced to stop. `cache.` keeps DNSM visibly a third category beside the
player's `save.` and the shipped tables' bare names. The guard says `is not set`
rather than `is not cached` so that `cache.X is not cached` never appears.

Measured: 2,409 `save.DNSM` sites plus 140 `save.DummyNumbersStatManager` --
the same container under its full name, prefixed the same way. The two spellings
are **not** unified, because nothing available proves they are one attribute
rather than two; that is a naming override's job, not this task's.

**C. Three transforms are wider than the brief's counts, and none of them is a
widening.** Each is the same proof as the form the brief names, and the
maintainer took all three.

- `.indexOf(y) != 0` on a provable string, 4 sites: the exact negation of the
  `== 0` prefix test, with the same type proof. Without it those four sit in the
  residue count beside their rewritten twins.
- Bare `"" + x` as well as `("" + x)`, 135 sites beyond 335: the same coercion
  with no brackets round it, almost all of them subscripts.
- `else:` holding an `if` that has its own `else`, 15 sites beyond 22. In the
  source that else body holds exactly **one** statement -- the `if`, whose
  `else` is part of it. The survey counted 22 because rendered by indentation
  the inner `else:` reads as a second statement. Reading the brief's rule
  correctly gives 37.

Later, and for the same reason: `INDEX_TESTS` had to include `<=` and `>`,
because the compiler writes `0 <= x.indexOf(y)` as readily as
`x.indexOf(y) >= 0` and the de-yoda flip that makes them look alike runs on
text, after the tree has stopped asking. One real membership test was sitting in
the residue count until this was fixed.

**D. `index-search` does not reach zero, and the remainder is a real question
rather than an unfinished transform.** 27 rules and 38 sites survive. 33 sites
across 23 rules use the position as a *value* -- `y[x.indexOf(t)]`, "which
player am I" -- which is asking where something is, not whether it is there. 4
sites compare against something that is not a sentinel. 1 site,
`Breeding.crystalmob_DropMulti`, is `t.indexOf("Crystal") == 0` where `t`'s type
cannot be established, and `== 0` means "starts with" for a string and "is the
first element" for an array.

The residue pattern is left matching every `.indexOf(` rather than narrowed to
the comparison-shaped ones. Narrowing would make the count smaller and less
true: these are still a JavaScript idiom in a page that claims to be pseudocode.

**E. `Object.keys(x).length` is `len(x)`; a bare `Object.keys(x)` is `keys(x)`.**
The stated call decision 64 asked for. Counting an object's keys is asking how
many it has, and the intermediate list is JavaScript's way of counting rather
than part of the question. 27 of the 31 sites are the `.length` form.

A consequence worth naming: `call` and `keys` were being recorded in `calls` and
printed in the **Uses** line of 74 rules, as though `f.call(this, x)` were a
piece of Idleon. They are now excluded by name.

**F. `write_all`'s decipherer is required, not defaulted.** The `--version`
contamination the brief describes had two doors. `cli/logic.py` gets a check --
refuse when `--version` names anything but the installed build, and print which
bundle was read either way. `logic/markdown.py` gets no check at all: the
argument that made it possible was removed, so the bundle is always a caller's
decision. A structural fix cannot be forgotten and a check can.

This also surfaced a test that had been passing for the wrong reason:
`test_writing_every_page` wrapped the call in `except Exception: pytest.skip`,
so a signature error read as "game not installed" and the suite stayed green.

**G. Phase 3 ships the proposal side only.** `tools/logic_inputs.py`,
`docs/logic-inputs.md` and an empty `overrides/logic_inputs.toml`. The applier
waits for a round with confirmed entries in it: renaming inputs rewrites rule
bodies, which moves the diff baseline the way decision 52 describes, and that
deserves its own measured change rather than a dormant code path.

The proposed name is derived from the container and shown beside the evidence,
which is the shape the maintainer chose over "state the container only". The
container prefix is **required** for a match: without it `e[t]` reads as
evidence that `t` indexes a container called `e`. That cost 11 of 141
candidates, and all 11 were decision 22's failure mode exactly.

---

## Task 19: the logic diff says what changed

148. **A changed fragment is read as a sentence with its maths under it, and a
     fragment with no settled reading keeps its raw form.** The maintainer,
     2026-08-26, choosing this layout over a one-line form and over appending
     the prose to the fragment.

     Everything a reading needs is already in the fragment: the leading operator
     says how the term joins, the call says which bonus it is, and the annotator
     has already resolved the index. `+ (Companions(171 = Armadillo) +
     CardBonus(14 = +{% Crystal Mob Spawn Chance))` becomes *"Companions 171
     (Armadillo) and CardBonus 14 (+{% Crystal Mob Spawn Chance), additive"*,
     with the fragment printed underneath.

     **The maths stays.** The maintainer: *"if there is any math involved ...
     include that."* A reading is a way into the expression, not a replacement
     for it -- a reader checking the page against the bundle needs the
     expression.

     **The fragment is parsed whole, and one unaccounted token means no
     reading.** That is why it is a parser and not a set of patterns: a sentence
     covering half an expression reads as complete, which is worse than the
     expression. Measured on 1.19 -> 1.20: **32 of 67 term changes read as prose**
     and the count of both is printed, so a pass the next patch outgrows is
     visible rather than silent (decision 41's reasoning, applied to the diff).

149. **A call keeps the name the bundle gives it; only shapes with a settled
     meaning are named.** The maintainer, 2026-08-26. `Companions`, not
     "Companion"; `CardBonus`, not "Card bonus". An English word per call would
     be a hand-maintained file saying what the bundle already says, and the
     bundle's spelling is what a reader can find in the rule pages.

     The *arithmetic* is named, and only where it is provable on the parse tree:
     `* (1 + X / 100)` is a percentage bonus, `* max(1, X)` a multiplier floored
     at 1, `+ N * X` additive at N per unit, `1 / (1 + X / 100)` a percentage
     reduction. A fragment that parses but is not one of those gets no reading --
     "some arithmetic happened to a bonus" is not worth a sentence, and guessing
     which kind is decision 22 in a new place.

     Spacing the tokeniser opened inside the game's own placeholder syntax is
     closed again (`+ { %` back to `+{%`). That is the presentation; the game's
     text is not reworded.

150. **A compiler temporary renamed between builds is not an edit, and the fix
     is at the source.** The maintainer, 2026-08-26: *"they should not be there
     from the start, try and source where they come from."*

     Sourced: `pb` and `qb` are the minified *type* argument of
     `__cast(expr, Type)`, reshuffled every build. The rule-level comparison
     already masks such names (`diff/canonical.MINIFIED`); the term-level one did
     not, so a rule that changed for a real reason also reported every temporary
     the compiler renumbered. Eight such edits between 1.19 and 1.20, none of
     them anything the game did. Masking the token before matching means they are
     never called edits: **75 term edits become 67, and the eight that go are
     exactly the renames.**

     `canonical.invented()` is deliberately narrower than `MINIFIED`. That
     pattern is a substring match and swallows `Lv0` (103 sites of real game
     data), `C2` and `W6`. A token is judged whole, and only when it carries no
     digits -- which covers every temporary in the corpus and spares the three
     that mean something. Fragments still *show* whatever the build wrote,
     because a reader checking the page against the bundle needs the name that
     is in it.

---

## Task 22: a rule shown whole is not yet a rule you can read

163. **A line of a rule shown whole carries one read of the game's data or the
     player's save.** The maintainer, 2026-08-27, choosing content over length
     after being shown both.

     Task 21's whole-rule fallback stopped the term matcher printing `* (1 +)`
     as a finding, which was right and not enough. Measured on
     `ArbitraryCode.KillPerKill`, 1.19 -> 1.20: **3,580 characters shown to find
     the 80 that changed**, as two unwrapped lines of 1,750 and 1,830. The
     change is one factor inserted in both branches of a ternary that repeats
     the whole product, and the character diff answered with two fragments
     neither of which is an expression -- the same cut-through-the-middle that
     produced `* (1 +)`, one level down.

     The rule is the maintainer's own *one mathematical object per line*,
     applied to the rule body. **A length threshold was offered and rejected.**
     Three worked cases fix it:

     | | |
     | --- | --- |
     | `cache.DNSM.SailzArtiBonusL[25] = 2 * cache.DNSM.SailzArtiBonusL[25]` | one line |
     | `cache.DNSM.HoleozDNm / 500` | one line |
     | `return max(0, save.Meals[0][73] - 75) * Summoning2("BonusAmountcook", t, 0)` | two |

     Length has nothing to do with it: the first two hold one read each and the
     third holds two. A bare `2` and a bare `500` are how a bonus is scaled, not
     a second bonus, so a factor that is only literals, inputs and maths rides
     along with the read above it -- which is also what keeps `/ 100` under the
     bonus it is a percentage of. The assignment target is not counted, or the
     first case splits on its own name appearing either side of its `=`.

     A read is a `save.`/`cache.`/`CustomLists.`/`CustomMaps.` prefix (decisions
     23 and 65, so the test agrees with what the page already says) or a call
     whose name is neither maths nor language. **A name in neither list counts
     as a read**, so a function the next patch introduces gets its own line
     rather than being folded silently into another bonus.

     Two alternatives were measured and dropped. *Anything that is not a bare
     number* agrees on all three worked cases but splits 95 lines the
     maintainer's rule leaves alone, every one of them arithmetic on an input.
     *Recursing into a factor's brackets* to break the nested additive chains
     made `KillPerKill` **worse** -- 2 changed lines became 5 -- because the two
     sides then split differently; the compiler writes a sum as a right-nested
     chain that never returns to depth zero, and there is nothing at the top
     level to break at.

     Result on the ten rules 1.19 -> 1.20 shows whole: `KillPerKill` 1,828
     characters on its longest line and 2 marked lines, from 1,828 and 2 whole
     lines; `POW_multi` 1,417 -> 123; `RooCatchFishQTY` 633 -> 194 and 2 marked
     lines -> 1. One gets noisier -- `Spelunk.ShopUpgBonus`, 53 marked lines ->
     62 -- and the maintainer took that: it is a wholesale restructure of a
     43-line procedure either way, and a second threshold to rescue it is the
     thing this rule just replaced.

     **The stored rule text is not touched.** `_rules.json` is what the logic
     diff compares and it is archived; decision 52 describes that boundary, it
     cost 260 rules once, and a capture whose bundle Steam has overwritten
     cannot be re-derived to undo it. Asserted by a test over every rule of the
     installed build, both that the file is byte-identical and that joining a
     wrapped line's pieces rebuilds it word for word.

164. **The slicer is not taught about a repeated subexpression, because one
     rule needs it.** Task 22, 2026-08-27, the measurement the brief asked for
     before building.

     `KillPerKill` falls back to the whole rule only because it is a ternary
     repeating the entire product in both branches, and `RoyalG(...)` is a
     genuine term the slicer would otherwise have found. Of the **10 rules
     shown whole on 1.19 -> 1.20, exactly 1 is that shape**; the other nine are
     restructured procedures with no tree to slice. So the wrapping is the whole
     fix, and a matcher taught to see through a repeat would earn its
     complexity on one rule.

---

## Task 27's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 27, 2026-08-27.

**Part A's premise did not survive measurement: seven tenths of the "loop
variables" are the rule's own inputs.** The brief scoped 378 of 539 computed
indices as loop variables wanting a span. Re-derived over the rendered statement
tree with scope, on 1.20a's 1,070 rules: of **698** `save.` subscripts whose
index has that shape, **504 (72%) are the rule's own input** -- `t` 447, `i` 51,
`s` 6 -- **109** are assigned earlier in the rule, **62 (9%)** are a loop
variable with a derivable bound, 18 are free, and 5 are the counter of a loop
the range idiom never converted.

`save.Ninja[floor(t)]` is not a span. It is one slot chosen by the argument the
caller passed, and a span there would be precisely the confident wrong claim
decision 22 exists to forbid. So **the 504 are Part C's**, not Part A's: naming
the input is what makes them readable. The maintainer took this over rendering
them as "chosen by input t", which would add width to 504 sites for something
the rule's own `inputs:` header already says.

The brief's regular expression also could not see the second bracket of a
two-dimensional read, so every `save.Holes[11][28]` counted once. Over the whole
corpus there are **3,744** subscripts on a `save.` path, of which 2,538 are a
bare literal.

**A resolved span substitutes its bound inline and carries no footnote.**
`save.TowerInfo[9 + s]` under `for s in range(floor(save.TowerSlots))` renders
`save.TowerInfo[9..8 + save.TowerSlots]`; a literal bound resolves fully, so
`range(4)` gives `save.TowerInfo[9..12]`. Chosen over the brief's
`[9..9+n]  (n = save.TowerSlots)`: a binding note in the middle of a formula is
a second thing to read, and Task 26 is separately making the changelog one term
per line, which a footnote would break. `range(N)` is `0..N-1`, so the span's
upper end is `offset + N - 1` and never one slot wider than the loop.

**Part E runs before Part A, and still lands on its own commit.** The span pass
only reaches loops the range idiom converted, and Part E converts 179 more
headers. Running A first would have measured its ceiling against a corpus whose
loops were still broken across three lines, and reported an understatement
nobody could act on. The brief's reason for putting E last -- its own
golden-corpus review, unmixed with another part's -- is a property of the
commit, not of the position, and is kept.

**The minified engine classes name themselves, so Part D infers nothing.** The
bundle carries `X.__name__ = "fully.qualified.Name"` for **1,075 classes, and
not one minified letter is bound to two of them**. That answers the brief's
"confirm `c` is one namespace before treating it as one" with a proof rather
than an assumption, and it removes decision 22's objection entirely: `new l()`
is `haxe.ds.StringMap` because the bundle says so.

| | is | sites |
| --- | --- | ---: |
| `c` | `com.stencyl.behavior.Script` | 211 |
| `n` | `js.Boot` | 415, untouched (decision 61) |
| `D` | `com.stencyl.utils.Utils` | **35, uncounted by the brief** |
| `u` | `FirebaseStorage` | 36 of 47; the other 11 are locals |
| `y` | `StringTools` | 4 |
| `l` | `haxe.ds.StringMap` | 24 |
| `V`, `ph`, `Jb` | `B2Vec2`, `B2EdgeShape`, `haxe.ds.IntMap` | 3 |
| `Q`, `ja`, `M` | `scripts.ItemDefinitions4/5/6` | 3 |

**The receiver is dropped for `Script` and named for everything else.**
`c.randomInt(1, 6)` is `randomInt(1, 6)` -- Script is the game's own script
helper namespace and the receiver carries nothing. `Utils.contains`,
`StringTools.replace`, `FirebaseStorage.getServerVarLoad`, `new StringMap()`,
`ItemDefinitions4.get()` keep a name, because dropping it would put an engine
utility in the Uses line as though it were a piece of Idleon.

**The receiver is resolved per site on the parse tree, never by its letter.**
The brief's "dangerous twelve" resolve individually: `y.replace` x4 and
`a.toPhysicalUnits` x2 are the module bindings; `t.getAnimation` x2, `t.getX`,
`t.getCurrentFrame`, `t.indexOf` and `s.push` are **local values** -- actors, a
string, an array. A rule keyed on the letter would have turned five method calls
on a value into what looks like a plain function. Eleven of `u`'s 47 sites are
locals for the same reason.

**`Utils.contains(x, y)` is read as `y in x`, and `Utils.mapCount(x)` as
`len(x)`.** The same proof Task 11 used on `.indexOf`, one level more direct:
the bundle's own `contains` is a loop comparing each element and returning a
boolean, and `mapCount` counts `Object.keys(x.h)`. Read in the bundle, not
inferred from the name.

**A proposed input name lives in `overrides/logic_inputs.toml` with a verdict,
and only `confirmed` binds.** The same shape Task 24 settled for save slots, and
for the same reason: a generated document cannot hold hand-corrected data, and a
second file splits one subject in two. The 20 proposals in `docs/logic-inputs.md`
are transcribed in as `proposed` with their evidence. `logic --with-proposals`
shows them marked, inheriting Task 25's warning, which now names both kinds.

---

## Task 29's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 29, 2026-08-28.

**A span is a statement about the loop, and it goes on the loop's header.**
Task 27 resolved a computed index to the span of slots a loop walks and attached
it to the *read*:

```
for s in range(9):
    if save.TowerInfo[9..17] > 50:
```

At one iteration that reads **one** slot. The line said it read nine -- more
informative, and false, which is the trade this project does not make. The same
rule already showed the honest shape two loops down, where `save.Meals[0][s]`
needed no resolving and so was left alone.

Measured on 1.20a: **every span the pass can derive sits inside a loop body** --
24 sites on 18 lines across 10 rules, and **none outside**. A span is *derived*
from a loop, so the read was the only place it could appear and the only place
it was wrong. There was no correct outside-a-loop case to preserve; that was
checked rather than assumed.

So the read is left exactly as the compiler wrote it and the span is noted once,
after the header:

```
for s in range(9):    # walks save.TowerInfo[9..17]
    if save.TowerInfo[9 + s] > 50:
```

`#` was chosen as the marker because it **occurs nowhere in the 1,070 rendered
rules**, so it cannot be mistaken for anything the game wrote, and because
decision 39 already targets Python-like pseudocode. Dropping the span instead
was rejected: it was worth deriving, and the atlas will want it when a span's
slots are named.

**A span belongs to the loop whose variable proved it, not to the loop it sits
in.** A read inside an inner loop that indexes on the outer loop's variable is
noted on the outer header. Two reads of the same slots are one fact about the
loop and are noted once: 24 sites become **11 notes across 10 rules**.

**The inline map belongs to one rule, and a value never goes into a target.**
Task 29 part A, answering the design call the brief left open.

`rewrite()` cleared `_inlined` with the assignment that filled it:

```python
self._inlined = self._collect_inlinable(node) if self.inline else {}
```

`_collect_inlinable` renders every candidate value through `_node`, and `_node`
substitutes whatever `_inlined` holds -- on the right of that assignment, still
the previous rule's map. **19 of the 57 logic functions changed what a later
rule rendered as**, and it compounded, because a value collected through a stale
map was itself stale for the rule after that.

Three rules, each true on its own, replace it:

- **`_inlined` is cleared before collecting**, not by the assignment.
- **A value is substituted where a value is wanted, and never into an
  assignment's target.** A target is a place. Substituting there produced
  `me.getWidth(s) = me.getWidth(s)`, and where the two sides rendered
  differently, an assignment to a sum that no peephole could remove.
- **In statement position an assignment to an inlined name is a dead line and
  goes** -- the rule `_declarations` already applied to `var s = …`. It is done
  in `Statements._statement`, which is decision 46's seam: in *expression*
  position the same assignment is not dead, its value is what the expression
  evaluates to, so it stays and reads `s = <value>`. Task 27 measured the
  alternative -- dropping it in `_n_assignment_expression` -- and it emptied an
  operand, leaving `Thingies.SumStoneType` ending a line on a bare `or`.

A fourth fell out of measuring rather than out of the brief: **the inliner never
refused a value carrying `++`.** `h = t[u++]` and `_ = h` chain onto one
increment, so substituting stepped the counter twice. The peephole's own
collapse has refused this since Task 06; the inliner got away with it only
because the stale map usually left the name behind.

Measured on 1.20a: the corpus is **order-independent** -- 0 rules differ between
two decipher orders and the span counts agree exactly, from 2 rules and
mismatched counts before. **55 of 1,070 rules change**; lines assigning to a
computed expression fall 21 -> 19, the two genuinely nonsensical ones going.
`logic-diff` over the same bundle reports 0 added, 0 removed, 0 functions moved
and no edit with a number on either side.

**What the exported pages held was the more dangerous half.** The same rule
rendered two ways depending on how it was asked for:
`Summoning.GrimoireUpgTotal` printed
`cache.DNSM.GrimoireTotLV + save.Grimoire[r] = …` from the CLI -- visible
nonsense -- and `cache.DNSM.GrimoireTotLV += save.Grimoire[e++]` in
`_rules.json`, which reads perfectly and says the loop counter steps a second
time every iteration. It now reads `for r in range(len(CustomLists.GrimoireUpg)):`
with `+= save.Grimoire[r]` under it.

**A rule's `inputs:` header lists what that rule reads, and nothing else.** The
maintainer, 2026-08-28, after asking why `Breeding.ShinyBonusS` shows `t` as both
an input and a loop variable.

It shows both because the game does. The bundle writes
`for(t = e++, DNSM.PetszzBrDNq = t, s = 0, t = CustomLists.PetStats[…].length; s < t;)`
-- the compiler reusing the enclosing function's own parameter slot as scratch.
The rendering was faithful; the *header* was not, because it advertised `t` as
an argument the rule takes.

Measured on 1.20a, over 1,947 declared inputs across 975 rules:

| | |
| --- | ---: |
| never appear in their rule at all | **1,303 (67%)** |
| read and never written -- a genuine input | 561 |
| written before ever being read -- the slot recycled | 50 |
| read as the input, then reused | 33 |

The header lists 594 names now, from 1,947, and **493 of the 975 rules print no
`inputs:` line at all**. Three calls, each taken separately:

- **Unused names go.** Decision 59 added this header to explain the free
  variables in a body -- they are the dispatch function's parameters and the
  rewriter strips the wrapper, so they read as free. A name that never appears
  in the body explains nothing. A rule left with none prints no line rather than
  an empty one, which would say the question was asked and came back blank.
- **A name written before it is ever read goes silently**, like any other
  unused one. It was never the caller's argument: in `ShinyBonusS` the real
  input is `i`, and `t` is `for t in range(4)`. Marking it was offered and
  refused -- one rule for the header, not two.
- **A name read as the input and then reused stays, and says so**:
  `inputs: t (read, then reused as a counter)`. `DungeonCalc.RNGdropID` branches
  five ways on `t` before `t = 0` turns it into a counter, so dropping it would
  claim the rule takes nothing while it dispatches on its argument. 33 names,
  15 of them visibly reused on the page. Counting them as residue was offered
  and refused: residue is engine garbage the pass could not turn into game logic
  (decision 41), and this is a faithful rendering of what the game does.

**Presentation-layer, as decision 59 established.** `Deciphered.reused` carries
the flag for the two renderers and is not written to `_rules.json`, whose shape
the archive and the logic diff already depend on (decision 48). The saved
record's `params` narrows with the header, so the rule browser, the page and the
CLI all say the same thing.

---

**The suite's shared decipherer is annotated against its own build's sections.**
Task 31 moved thirty tests off the hard-coded `"1.19"` and onto the archive's
newest capture; `tests/conftest.py:real_decipherer` was the one it missed, and
it mattered more than the thirty.

The bundle there is always `load_bundle()` -- whatever Steam has on disk -- so
the version argument only ever chose which sections the *annotator* resolved
names in. Pinned to `"1.19"`, it was deciphering today's build while naming its
indices out of the previous build's tables: **the exact mismatch `cli/logic.py`
refuses at the command line**, running unremarked inside the suite.

It surfaced only when `generated/sections/1.19` was destroyed, and it surfaced
as a lie -- 17 tests skipping with *"game bundle not available"* while the
bundle loaded fine. Measured before repointing: **all 17 pass against `1.20a`
and not one asserts a 1.19 value**, which is what "the argument never chose the
corpus" means in numbers. 1,681 passed with 17 skipped becomes **1,698 passed
with none**.

---

## Task 26's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 26, 2026-08-28.

**A rule the term matcher cut through gets a second reading, off its own
wrapped line diff.** Decision 164 measured that exactly 1 of the 10 rules shown
whole was a repeated-subexpression ternary and concluded the wrapping was the
whole fix. The count was the right measurement and the wrong question: *which*
rules matters, and `KillPerKill` and `RooCatchFishQTY` -- one added factor each
-- were the two a reader most expects a sentence for, both opening their page
with *"the change could not be isolated to a term"*.

The fix is not a matcher taught to see through a repeat. It is the observation
that the **line** diff over the wrapped rule already lands on whole factors, and
that within one line pair `difflib` has one place to put the run where over a
whole rule it has several. So `changes()` pairs each changed line with the
near-identical line it rewrote (80% or better), and the ordinary token matcher
runs over that pair alone.

That is Parts C and E of the brief in one mechanism, and Part E's own example
falls out of it: `DamageDealed.Max` appends `* (1 + Companions(170 = Magician
Grub))` inside a `max(1, ...)` the top-level wrapping cannot reach, and the pair
matcher finds exactly that factor rather than printing two 200-character lines.

**The gate is that every edit must read as a sentence**, not merely balance its
brackets. The maintainer, 2026-08-28, choosing this over the looser test. The
line route is a fallback from the fallback and earns its place only by producing
something better than the rule: under bracket balance alone
`Summoning.AllMasterclassCostRedux` leaves the fallback and prints its old
ternary as one **Removed** line carrying four terms, which is the wall the bar
exists to remove.

Measured on 1.19 -> 1.20: **9 rules shown whole become 7**, six of them leaving
by this route and four joining from the rule below.

**A fragment holding one of the rewriter's own words is a term only when it
parses as a whole conditional clause.** Bracket balance has been the test since
Task 21 and it is not enough one grammar up: `if Spelunk("ShopUpgBonus", 51, 0)
>= 1 then 1000000000000000000000 else` closes every bracket it opens and is
plainly half a statement, printed in bold as a finding.

Measured over the archive's 48 adjacent pairs, 466 term edits: 208 read, 126 are
unbalanced cuts, **70 are balanced and hold a word**, 62 parse with no settled
reading, 20 neither. Of the 70, **13 are a whole clause and 52 are a slice
through one**; the remaining 5 parsed only because `_Parser.primary` accepted any
identifier-shaped token as a name, so a bare `and` or `return` read as a
reference to something called `and`. A keyword is refused as a name now.

**The parser learns one conditional clause, and the branch names itself while
its reads go one to a line.** The maintainer, 2026-08-28, asking why
`else if t >= 70 then round(max(0.6, 1 - StampBonus("GoldBallz") / 100) * ...)`
would not parse. Two refusals, both deliberate and only one of them about the
grammar: the maths parses whole already, and even stripped of its conditional it
gets no sentence, because decision 149 names four arithmetic shapes and all four
are bonuses. A price tier is not a bonus.

So the clause is parsed and the *condition* is the sentence -- `a branch for
t >= 70` -- and each read goes on its own line with the arithmetic that is only
about it, **copied from the build rather than described**:

    - **Added** a branch for `t >= 70`, reading:
      - `StampBonus("GoldBallz")` -- in `max(0.6, 1 - StampBonus("GoldBallz") / 100)`
      - `save.ArcadeUpg[floor(t)]` -- in `10 * save.ArcadeUpg[floor(t)]`
      - `save.ArcadeUpg[floor(t)]` -- in `pow(save.ArcadeUpg[floor(t)], 1.92)`

The context is derived, not chosen: the largest subtree still holding exactly
that one reference. Naming the arithmetic instead -- "capping the discount at
0.6" -- was offered and refused, because it means inventing a fifth reading and
that is decision 22 in a new place.

A clause that reads nothing gets no sentence: `if i == 0 then floor` is the
matcher's cut with a call's brackets missing, and "a branch that reads nothing"
is not a finding.

**Bracket recursion is back, conditional, and only where a rule is shown
whole.** Decision 163 measured blanket recursion and rejected it: `KillPerKill`
went from 2 marked lines to 5, because the two sides then split differently. The
objection was real and it was about *matching*. So `wrap(deep=True)` is a
**display** step used by the block a reader is actually shown, and the shallow
wrap stays what the line pairing matches on -- deepening the pairing cost
`DamageDealed.Max` and `Spelunk.SpelunkingEfficiency` their term readings, which
is decision 163's warning in the place where it applies.

Two things it breaks that the top level cannot. A line still carrying two reads
is split **inside its one outermost bracket group**, at the additive operators as
well -- a right-nested sum never returns to depth zero at the top level but does
inside the brackets, which is what turns `ResearchStuff.ResearchEXPmulti`'s
`return (1 + (A + (B + ...)))` from one 950-character line of 22 terms into 21
lines of one. And a **chain of branches** is split one clause per line, because
`return if A then X else if B then Y else Z` is a list of branches exactly as a
product is a list of factors.

Measured on 1.19 -> 1.20, terms on one rendered change line, counted on the
maths with the assignment target excluded (decision 163):

| Terms | Before | After |
| --- | ---: | ---: |
| 0 | 13 | 36 |
| 1 -- correct | 53 | 86 |
| 2 | 15 | 9 |
| 3 | 2 | 1 |
| 4 | 4 | -- |
| 5 | 2 | -- |
| 6 or more | **7** | **--** |

**30 of 96 lines carried more than one term; 10 of 132 do.** The ten are named
rather than hidden: four `TowerStats` lines where two reads sit inside one
factor and the line has two top-level bracket groups, so there is no single
group to descend into; three `Spelunk` lines where
`save.PlayerDATABASE[str(save.GetPlayersUsernames[0])]` is one read nested in
another's subscript; one `Summoning` condition holding two reads and a nested
`if`; and one term bullet, `save.RoyalG[3][2] * RoyalG("ArmoryUpgBonus", 79, 0)`,
which is genuinely one percentage reduction over two reads and already reads as
one sentence.

**An edit found in more than one place says so, and says only that.** A
conditional bonus is written into both arms of a ternary, so the compiler
produces it twice; `_dedupe` has always collapsed the pair and never said it
had. It reads `, twice` now. **Not "in both branches"**, which the brief's
example wrote and the fragment cannot support: a fragment does not know its
neighbours, which is the same reason `reading.moved` refuses to say where a term
went.

**The masker is one function.** `canonical.mask` is where a compiler temporary
is blanked, and the term matcher, the rule-level comparison and the whole-rule
line diff all reach it. Decision 150 warned about this in the abstract; the
whole-rule path proved it by being built afterwards and inheriting nothing.

## Task 33's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 33, 2026-08-28 and 2026-08-29. The whole task answers
one instruction from the maintainer: *"I want you to critically look at every
single output logic file and tell me if you think its human readable. We need
to make this package export human readable code."*

**The compiler's associativity brackets are dropped where a rule is shown
whole, and the sum's own bracket is not.** The maintainer, 2026-08-28, on being
shown twenty-one closing brackets stacked on one line: *"Those brackets are not
readable ... Goal number 1 with logic is to make it readable."*

`ResearchStuff.ResearchEXPmulti` chains 21 bonuses, and the compiler writes
`A + B + C` as `A + (B + (C))`, so the last addend arrived carrying every
closer at once. Re-wrapping alone could not help: the brackets are in the text
and the wrapping had promised to rebuild it word for word.

So `wrap(deep=True)` drops them -- **the one place a bracket the build wrote
does not survive**, and only inside a right-nested chain of `+`. Three limits,
each of them a wrong number avoided:

- **The chain's own bracket stays.** The line reads `1 + (A + B + ...) / 100`;
  flattening that one away as well gives `1 + A + B + ... / 100`, and the
  divisor then divides the last bonus rather than the sum.
- **Only `+`.** `A - (B + C)` is `A - B - C`, and redistributing a sign is an
  edit rather than a rewrap.
- **Display only, and only where a rule is shown whole.** The shallow wrap the
  line pairing matches on is untouched, and so is `_rules.json`.

The word-for-word rebuild becomes a narrower promise, asserted over every rule
of the installed build: **the tokens are the build's own and in order, and only
a bracket can go.** The changed line in `ResearchEXPmulti` is now
`+ Spelunk("ShopUpgBonus", 63, 0)` where it was two 950-character walls.

**A loop counter is called `index`, and it is the only name this package
invents.** Decision 22 says a minified name is not a name and refuses to guess
one. A counter is the single value in the corpus whose meaning is exhaustive
and comes from the code rather than from a guess: a counter over a range is an
index into whatever the body subscripts. 129 rules say so; the other 34 keep
their letter, because something after the loop still reads it and renaming only
the header would leave that read pointing at nothing. Numbered across the whole
rule, not per nesting level, so no two loops in one rule share a name.

**The rename runs last, after every pass that moves a statement.** Renaming
earlier changed what the collapse would fold: in `Breeding.ShinyBonusS` the
inner loop's bound stopped folding into its own header once it and the outer
counter were both called `index`, and the rule came out with two different
values under one name. The shape is settled first; naming is the last thing
that happens to it. Verified by rendering all 1,070 rules both ways: 0 differ
once names are blanked.

**A condition is written one way, whatever branch it came from.** Decision 60's
rule -- drop only a bracket that provably wraps the whole thing, never reason
about precedence -- had never been applied to a header, because the shorthand
pass only ever rewrote assignments. A real `if` arrives unbracketed and a
ternary arrives wrapped, so `WeeklyBoss.TaskQTY` asked the same question 26
times and bracketed it for the first 17. Whether a branch began life as a
ternary is not something a reader should be able to tell from the page. 172
bracketed conditions, none left.

That exposed an older bug in `diff.canonical.unbracketed`, which deleted the
bracket character and welded its neighbours: `elif (t == 1):` reduced to
`elif~ == 1:` where the bare spelling gave `elif ~ == 1:`. Ten rules differing
by exactly one bracket compared unequal, **inside the function whose whole
purpose is that they compare equal** (decision 40). Substituting a space fails
the other way, splitting `x):` into `x :`. Brackets are dropped as tokens and
the line re-rendered, so both spellings reduce to one.

**A comma list is one value in a value position and several statements in a
statement position, and the renderer asks for the one it means.** 17 rules were
rendered with a newline inside a bracket -- `for (i < round(...) and (n = i++`
on one line and `save.Sushi[5][n] >= 0)):` on the next. Neither line's brackets
balance, so neither is anything a reader can follow, and the peephole parses
this text back by indentation, so neither is anything a later pass can read
either. `_statement` already handled the statement reading itself; the one
caller still reaching the value handler from statement position was the `for`
initialiser, and it asks for what it means now.

**A returned ternary ladder of three arms or more is written out as if/elif.**
The maintainer, 2026-08-29, choosing this over leaving them as values.
`Minehead.Button_uHave` chains 59 arms into a single 2,568-character line. Two
arms are left alone: a choice between two values fits on a line, and unfolding
it into four would spend a reader's attention to say less. Once a ladder
unfolds, the whole of it unfolds -- chaining only the arms that themselves
qualified opened a ladder at the top and left the other 58 inline beneath it --
and arms are counted wherever the compiler wrote them, not down the else side
alone, or `Holes.WellOpal_cost` (`A ? (B ? x : C ? y : z) : w`) stays at 190
characters on one line. 90 rules; 2 three-arm chains left in the corpus, both
in value position where there is no `return` to hang branches from.

**An `||` chain of equality tests on one subject is a membership test.** The
maintainer, 2026-08-29. `Summoning.VaultUpgBonus` asks `t == 32 or t == 1 or
...` thirty times; it is one question, and one line a reader takes in at once.
The order stays the game's and so do its repeats -- that rule really does ask
`t == 999` twice, and dropping the second would be editing the game rather than
reading it. Folded only when **every** arm tests the same subject against a
literal, at four arms or more: an arm asking something else makes the chain a
different question, and folding the rest would hide that arm inside a list
where nobody would look for it. All three chains left in the corpus are refused
for exactly that reason. Done at the parse tree, where notation belongs
(decision 46).

**A label that names several slots of its section names none of them, and is
asked about instead.** The maintainer, 2026-08-29, choosing this over showing
the evidence (`[53 = read by TaskQTY]`) or leaving it. A ragged-section label is
worked out from where the game reads the entry, so it is really *the rule that
reads this slot* -- good evidence when one rule reads one slot, and no
identification at all when `WeeklyBoss.TaskQTY` reads `MapDetails` at 1, 53,
116, 158 and 205 and all five come out labelled `TaskQTY`. 23 names, 41 reads,
12 rules, none printed now. `docs/unknown-indexes.md` gains a third row kind so
the slot is asked about rather than quietly left blank. The test lives in
`repos.overrides` and both the page and the report ask it: a label the page
prints and the report calls unknown is worse than either alone.

**A long read a rule spells three times or more is named once, after what it is
made of.** The maintainer, 2026-08-29, choosing a line local to the rule over a
global shorthand. `WeeklyBoss.TaskQTY` answers 17 of its 26 questions with the
same 87 characters and a different final index. The name is the container the
read starts from -- `PlayerDATABASE_entry` -- not `chosen` or `this_player`,
which are guesses about meaning of the kind decision 22 refuses, and not the
last container the subscript consults on the way, which is `OptionsListAccount`
and names something else entirely.

Two guards, each asking about the thing it is about. A container write at or
above the read means the read before it and the read after it are different
values. A bare name assigned anywhere -- a local, a temporary, a loop counter --
means the read is not the same read each time, which is what keeps
`save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` where it is. Asking one
blunt question instead of these two refused 14 of the 15 reads worth naming,
because any rule writing any save field would have blocked every save read.

**Nothing in this task drops anything the game does, and that is measured
rather than argued.** `tools/against_bare.py` takes every `_customBlock_` call,
every `getGameAttribute` read and every string literal off the parse tree of
each branch and looks for it in that branch's own rendered text. Across all
1,070 rules it reports **0 missing** of each, after every change above.

## Task 37's decisions, awaiting numbers

Six decisions, five of them the maintainer's on 2026-08-29 and one of them the
maintainer overruling the brief's recommendation. All six are about **one read
having one name**: the page-against-bundle check draws a random value per read,
so a read spelled one way on the page and another in the bundle draws two
numbers and the rule cannot be compared at all. That safeguard is Task 35's and
is not weakened anywhere here -- every change below makes the two sides *agree
about a spelling*, never makes the check quieter about a difference.

**A convention is only unified alongside the case it must still keep apart.**
Every one below has a test making a read that is genuinely different, and
asserting the two do not collapse into one. A convention that merged two
different reads would let the two implementations agree about a mistake, which
is the single failure the whole comparison exists to prevent, and it would look
exactly like progress in the count.

**The bundle side reads the engine's class registrations itself rather than
importing `logic.engine_names`.** The maintainer, choosing this over the import
and over leaving 25 rules unchecked. The page names `u.getServerVarLoad("X")`
as `FirebaseStorage.getServerVarLoad("X")` by resolving `u` against the
bundle's own `X.__name__ = "..."` lines; `tools/value_bundle.py` dropped every
receiver and so named the read `getServerVarLoad("X")`. Importing the page's
resolver would have been shorter and exactly right per site -- and would have
put the one decision about what a receiver is called on both sides of a
comparison whose whole basis is that they were worked out apart. So it is read
again, and **deliberately dumber**: a flat scan with no scope walk, so where a
local shadows a class letter this side says `FirebaseStorage` and the page says
`u`. That is one rule, `Breeding.crystalmob_DropMulti`, where the dumb scan
resolves the rule's own input `t` to `Easing` -- and it is reported as spelled
differently on each side, which is loud, rather than quietly agreed about. The
cost is visible and bounded; a shared mistake would be neither.

**A loop the range idiom cannot count says `while cond:`.** The maintainer,
choosing this over teaching the checker to read the compiler's own spelling and
over leaving 31 rules alone. `for (cond):` names no variable, walks no
sequence, and leaves a reader to work out that the bound is the condition --
on a page that claims to be Python-shaped. The compiler wrote `for(setup; cond;
)` and `logic.rewrite_statements` hoists the initialiser above the loop long
before this, so what is left really is a while loop. **No construct is added to
the statement runner**: a `while` becomes the same `("loop", …)` a
`for … in range` already becomes, which is also what the bundle's own `for`
already becomes. The rename runs last, after every pass that reads a `for (`
header, and refuses a header still carrying a `;` -- one with work left in it
is a loop `while` cannot describe, and it keeps the compiler's spelling where
it is visible.

**The developer's cache keeps whichever of its two names the site used.** The
maintainer, overruling the brief's recommendation to render both as
`cache.DNSM`. The game reads the cache under `DNSM` and under
`DummyNumbersStatManager`, and the page prints the site's own spelling -- 132
sites in 7 rules use the long one. The cost, stated so it is not rediscovered:
where a rule writes the cache under one name and reads it under the other, one
slot is counted as two. **Both sides pay that identically**, so what the
comparison asks is unaffected; what is preserved is that the page says what the
bundle said at that site.

**`hasOwnProperty` is split the way `logic.guards` splits it, but only where
the container's root is provable.** The compiler has one way of asking whether a
map holds a key and the page has two, because the question means two things: of
the developer's cache it asks whether a value has been *worked out yet*
(decision 65's `is set`), and of anything else it asks whether the key is
*there*, which is membership. Mirroring the split is also what lets the check
run the 7 rules whose key is computed, which it used to refuse outright. The
limit is measured: a guard on a bare local keeps the cache's spelling, because
a local is where the compiler parks a container and only the runner's alias
table can say what it holds. Deciding from the unfollowed name cost **21 rules**
before it was measured, which is why the rule is "provable root or nothing"
rather than "not the cache". `RoyalG.HasOutpost` and three others stay
unchecked for it, and the maintainer chose that over moving the split into
`tools/statements.py`, which both sides share.

**An index annotation is stripped of the characters that end an argument.** The
maintainer, choosing the annotator over widening the checker's label pattern.
`Talent(1, 289 = WOAH, THAT WAS FAST!)` is the game's own name for talent 289
and the comma splits the argument the annotation sits inside, so anything
reading the page back sees three arguments where the rule has two. Widening the
pattern would have made it guess where an argument ends, which can eat a real
one. `,`, `)` and `]` all come off in `_tidy`, which is the single place a name
is made fit to sit inside a formula.

**`!x` is rendered `not x`, and `e++` alone on a line is rendered `e += 1`.**
Both are the compiler's spelling of something the page's own language already
has a word for: `not` appears in `not in`, `is not set` and `if not c then`, and
`+=` in every other counter. Four sites kept `!` and 17 kept `++`, and a reader
who met one had to know two spellings for one idea. The step is reworded **only
in statement position**, and that is the whole of why it is safe: which side the
operator sits on decides what the *expression* is worth, so `s = e++` and
`s = ++e` differ by one and both keep the compiler's spelling. `logic.residue`
still counts those, and its `uncounted-loop` flag now looks for `while`.
