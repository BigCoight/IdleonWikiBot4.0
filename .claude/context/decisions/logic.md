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
    and that is a property of the archive, not a bug.** Decision 40 has the diff
    normalise both sides so a reformat cannot read as a game change. Measured on
    1.19: of 514 rules the pass rewrote, the canonicaliser converges 254 -- every
    single-line rule, whose reformat is notation the canonicaliser reproduces on
    text (flip the literal to the right, `&&`→`and`, `indexOf`→`in`). The other
    260 are multi-statement, and their reformat is *structural* -- a loop rewritten
    as a range, an alias folded away -- which needs the parse tree the rewriter
    had and an archived text no longer carries. So a version captured before this
    task and one captured after will still report those 260 as changed when
    compared across that one-time boundary; they cannot be reconciled without the
    old bundle, which is gone.

    This is not a hole in decision 40. Every capture from this task onward is
    produced by the same pipeline (`store/update.py` calls `write_all`), so two of
    them compare with no spurious change -- the identical-rule case reduces to
    identical text. The boundary bites once, between the pre-existing captures and
    the first new one, and only for the structural rules. The alternative --
    reproducing the structural transforms on archived text -- was rejected: it
    would mean re-deriving a parse tree from text the rewriter flattened, which is
    the plausible-looking reconstruction the first principle forbids.

    **One follow-up is left for the `store` owner.** The changelog reads
    `_rules.json` from the *archive* (`store/report.py`, `Artefact.RULES`), not
    from `exported/`. This task regenerated `exported/1.19/logic/` in the new form
    -- which is what `logic-diff --version` reads -- but the archive still holds
    the old-format 1.19 captured during Task 01. The next `update` compares the new
    build against the last capture, which is 1.19, so to spare that one comparison
    its 260 structural false-changes, re-capture 1.19 from the regenerated
    `exported/1.19` (its bundle is the only one still installed; the others cannot
    be regenerated). Left to the store owner rather than done here because the
    archive is local and mid-change under decision 50, and re-capture is its
    concern, not the logic pass's.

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
    values.** the maintainer, 2026-08-25: *"DNSM doesn't exist on the save .. that's usually
    where the developer caches calculated values so he doesn't recalculate them
    on every game loop."*

    This corrects decision 23, which gives the `save.` prefix to everything read
    through `getGameAttribute` except `CustomLists` and `CustomMaps`. The rule
    was right about where the data comes from and wrong about what it means: the
    prefix says "this is the player's saved state", and for DNSM that is false.

    The scale, measured: **302 of 997 rules touch it**, across **2,242
    `save.DNSM.<key>` sites and 262 distinct keys**. That is more mislabelled
    sites than any single transform in Task 11 corrects. `DNSM` expands to
    **`DummyNumbersStatManager`** -- the bundle uses both spellings as
    `getGameAttribute` keys, 6,329 call sites for `DNSM` and 994 for the long
    form -- and "Dummy" is this codebase's word for scratch state, as in
    `DummyList` and `dummyMonsterNODE`. **1,040 of DNSM's keys end in `DN` or
    `zDN`**, which reads as a "do not save" convention and corroborates the maintainer
    directly.

    Two consequences beyond the label:

    - **The `hasOwnProperty` guard is a memoisation check.** 55 of the 65 guards
      in the corpus target `save.DNSM` specifically. `if !hasOwnProperty(DNSM,
      "AtomBonCalc1")` is not a property test, it is *"if this has not been
      computed yet, compute it"*. Task 11 should render it as the cache-miss it
      is rather than as a membership test, which would be technically correct and
      still tell the reader the wrong thing.
    - **Task 10's save-slot analysis needs re-reading against this.** It counted
      1,885 numbered-slot reads across 55 attributes. DNSM's keys are named
      rather than numbered so it is probably not in that count, but "55
      attributes" and "55 DNSM guards" agreeing exactly is close enough to want
      checking rather than assuming.

    **What is not settled:** which of the other 120 `save.<container>` names are
    genuine save state and which are caches. That cannot be read off the bundle
    and is now the first entry on the developer question list.
