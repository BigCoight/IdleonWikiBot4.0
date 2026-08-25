# Decisions log

Decisions the maintainer made, with the reasoning, so they are not relitigated. Newest last.

## Project shape

1. **Complete rewrite of 3.0, but port the models.** Same data, not byte-identical.
2. **Keep**: both JSON exports (keyed and ordered), the TypeScript export, the
   wikitext output ("for now — I hope to migrate away at some point"), and all the
   enums ("that was nice on the typescript side and for data validity").
3. **Drop**: `builds/`, `codesplitting.py`, `_parserTests`, and the wiki-scraping
   repos (sets and notes).
4. **Keep `NpcHeadRepo`**, including the random MMM / starsign assignment — "it was
   a running joke". Seeded from the NPC's name so it is stable.
5. **Not a package.** A codebase, pip for deps.
6. **Fail loudly and fast is a pillar**, stated twice.
7. **Prefer no regex** — meaning against JavaScript. Regex over text we generated
   ourselves is fine.
8. **One module per concept, snake_case filenames.**
9. **Placeholders**: ignored in dict JSONs, kept in list JSONs.
10. **Detailed docs**, and maintainability by others after the current maintainer stops: "Hopefully
    others can maintain it after I am no longer maintaining it."

## Technical

11. **tree-sitter over esprima** — esprima is pure Python, last released 2020, too
    slow for 24 MB.
12. **pydantic v2 from the start** — "I tried to update to latest but it broke
    everything so lets rewrite with v2 in mind."
13. **Instances over class methods** for repositories.
14. **Automatic repository discovery** — "Yes automatic is a great idea!"
15. **Automatic camelCase aliasing**, not hand-written aliases.
16. **Ordering preserved everywhere** — "sometimes ordering matters due to the
    nature of the code."
17. **`Meta` is not declared on the base `Model`.** Doing so triggers Pylance
    `reportIncompatibleVariableOverride` on every subclass. Keys are validated
    against `META_KEYS` at class creation instead, which also catches typos like
    `mach_on` that Pylance never would.
18. **Compare at model level**, with per-model opt-outs — "there are special cases
    where I don't want to compare the model's items and the model as a whole, see
    the recipedata."
19. **Section discovery by prefix**, not a hardcoded list. 3.0's hardcoded five
    item modules silently missed 481 items when `ItemDefinitions6` appeared.

## Logic and naming

20. **Decipher the game's if/else logic into readable form**, write it to
    `exported/`, not `docs/`. Remove scientific notation. Human-readable variable
    names where possible.
21. **The index atlas is cyclical**: names learned from the logic feed back so
    `HolesInfo[42]` reads `HolesInfo[42 = BellCosts]`.
22. **Minified names are not names.** Calling entry 35 of Spelunky "N" is worse
    than admitting it is unidentified, because it looks like an answer. Filtering
    took verified indices from a false 465 to a real 145.
23. **`save.` prefix on player-state reads** (the maintainer: "a prefix like save or
    something"). Also fixes a latent bug where `Research` — both a save attribute
    and a shipped table — could be labelled with the wrong meaning.
24. **Size coincidence is not evidence.** 127 asset families match some
    repository's row count exactly; `MineH` matching `StatueRepo` at 32 apiece is
    meaningless. A binding needs the game's own code plus a size that fits.

## Archive and patch day

Settled 2026-08-24, after the measurements recorded in `current_state.md`. These
close every question that was open above; the section that listed them is gone.

25. **Superseded in part by 50 -- the archive is no longer committed.** The
    half that stands is that the project is a git repository; the half that
    does not is that `archive/` is in it. Kept in full because the measurements
    are still the ones a future proposal to gzip would have to beat.

    **The archive is committed to git as raw JSON, not gzipped.** This is two
    decisions. First, the project becomes a git repository — it was not one, so
    the `.gitignore` was describing rules nothing enforced and the manifests it
    claims to preserve survived only because nobody deleted them. Second, the
    archive is stored uncompressed. The brief proposed gzip and argued it "keeps
    `git diff --stat` legible"; measured, that reasoning points the other way.
    Committing 1.18 then 1.19 cost 364 KB marginal as raw JSON against 572 KB
    gzipped, because consecutive builds are near-identical and git deltas them,
    while a gzip stream defeats delta compression and costs its full size
    forever. Raw is smaller in history *and* readable in a diff. The price is
    working-tree size — 7.8 MB per version rather than 869 KB — and that is
    accepted.
26. **The full keyed export is archived, not a per-row digest.** A digest halves
    the data artefact and can only say *which* rows changed. The values are the
    point of a changelog, and once Steam has overwritten the bundle they cannot
    be recovered, so the cheaper option is cheap in a way that cannot be undone.
27. **Labels stay manual (`--label 1.20`); `sha256` is the identity and the Steam
    buildid is recorded alongside.** The labels are for humans and match the
    wiki. They are explicitly not an ordering: `sections/` already holds `1.18`
    and `1.19` beside `2.28`, `2.32` and `2.35`, two numbering schemes in one
    directory. Capture order is the only usable ordering, which is what "compare
    to the last" means.
28. **`update` prints the report and writes `docs/changelog/<label>.md`.** The
    comparison can always be re-run from the archive, but a report that only
    reaches the scrollback accumulates nothing.
29. **Every version is retained.** At 364 KB apiece, pruning would discard the one
    thing that cannot be regenerated to save an amount that does not matter.
30. **Asset images are kept in a content-addressed blob store, seeded with every
    image at the first capture.** The brief proposed archiving "the images that
    changed in this capture", and that does not work. Those bytes come from the
    *current* pak, so they are the *after* image; the *before* belongs to the
    previous version, whose pak Steam has overwritten. It would be present only
    if the previous capture happened to store the same asset, which requires the
    asset to have been redrawn in the patch before as well. The scheme would have
    produced after-only images while appearing to produce a comparison — the
    plausible-looking value the first principle forbids.

    What works instead: store every distinct image once under its content hash,
    which `_assets.json` already records for all 17,936 assets. Any version's
    bytes are then reachable from the hash in that version's manifest, so
    before/after works from the second capture onward. Measured on 1.19: 16,232
    distinct image blobs, 38.6 MB. That is a one-off seed; later captures store
    only blobs not seen before. PNGs are already deflated, so git cannot shrink
    it and the 38.6 MB is permanent. Per-patch churn is **not** measured — only
    one asset manifest has ever been captured — so the "a few hundred KB per
    patch" in the brief is an assumption. Measure it at the second capture and
    record the real figure here.

31. **The patch-day view is an HTML changelog opened in a browser, read-only.**
    Not tkinter, not a served page, not Textual. It needs no new dependency —
    `jinja2` is already used for the exports — no event loop and no window code,
    and it renders the one thing the terminal cannot: the before and after of a
    redrawn asset, side by side, which decision 30 is what makes possible. It
    stays a view over the archive and calls the same functions the CLI calls.
    Triggering `update` from it was rejected: a long-running job with progress
    reporting is most of the work and none of the value.

## The archive as built

Settled 2026-08-24 while implementing Task 01, after the measurements recorded
beside each one. Decisions 25-31 said *what* the archive holds; these say what it
is called, how it is written, and what was found while writing it.

32. **The code is `store/`; the data is `archive/`.** The brief draws the archive
    at `archive/index.json`, `archive/<label>/` and `archive/blobs/`, and a Python
    package of the same name cannot share the directory. Renaming the data was the
    obvious alternative and was rejected: `archive/` is the path in the acceptance
    criteria and the one a human opens, while the package name is only ever typed
    in imports. `store/archive.py`, `store/blobs.py`, `store/capture.py` reads as
    "the store manages the archive", which is what it does.
33. **`data.json` is written with the project's own `compact()` encoder, and keyed
    by the category-relative path.** Two parts.

    On the encoder: measured by committing 1.18 then 1.19 into a throwaway
    repository and running `git gc --aggressive`, the marginal cost was 369,365
    bytes minified, 377,119 at `indent=1`, and 380,807 with `compact()`. So the
    readable form costs 11 KB per version over the unreadable one, against a
    working tree of 7.07 MB rather than 4.86 MB. `export/json_export.py` already
    argues the case for `compact()` -- "it keeps a version-to-version diff
    readable, which is the whole point of committing this output" -- and decision
    25 committed the archive for exactly that reason. Using a different encoder
    for the archive than for the export it mirrors would mean the two diff
    differently, which is the cost that actually matters.

    On the key: `Worlds/6/JadeUpgradeRepo`, not `JadeUpgradeRepo`. The stem alone
    loses the category, and `RepoDiff.category` wants it. Note that the existing
    `diff_exports` derived the category as `path.parent.name`, which is wrong for
    a nested one: `Misc/Equinox/DreamChallengeRepo.json` gave `Equinox` and
    dropped `Misc`. Nothing reads `RepoDiff.category` yet, so this was latent
    rather than live, but the archive would have baked it in. The relative path
    carries the whole category and splits back into the two fields exactly.
34. **Superseded in part by 50 -- the blobs are not committed.** The sharding
    and the verification stand and are what the code does.

    **Image blobs are committed, sharded two hex characters deep, and verified on
    every write.** 38.6 MiB of already-deflated PNGs that git cannot shrink and
    never releases. Keeping them out of git and gitignored was the alternative;
    it was rejected because the blobs are the one part of the archive that cannot
    be regenerated from anything, and a store that only exists in one working tree
    is one disk away from the loss decision 30 exists to prevent.

    Sharded because 16,232 files in one directory is unpleasant to list and
    nothing is gained by flatness. Verified because the manifest's hash is
    `sha256` truncated to 16 hex characters, and a store keyed on 64 bits that
    silently served the wrong image would be precisely the plausible-looking
    value the first principle forbids. Re-reading a present blob to confirm its
    bytes costs about 38 MB of reads per capture, which is nothing next to
    extraction.
35. **Superseded by 50.** The archive commit was made and then dropped; the
    repository holds one commit, the source.

    **Two commits: the source, then the archive.** The blob seed is 39 MB and the
    codebase is 15,000 lines; landing them together makes the first entry in
    `git log` a single undifferentiated import. No remote, and nothing pushed.
36. **mypy now covers `store`, `logic` and `export` as well.** `coding_style.md`
    claimed mypy ran over `logic`, `export` and `tools`; `pyproject.toml` listed
    only `extract`, `models`, `repos`, `cli.py` and `tests`, so three packages
    were escaping it. Measured: `logic` and `export` already pass, and `tools`
    fails on four errors, all in `tools/port.py`. The first two were added
    because they cost nothing and the standards document was already asserting
    it. `tools/` was left out because `port.py` is a one-off 3.0 port generator
    that MASTER_STATE puts out of scope, and fixing it here would be scope
    bought with someone else's budget.
37. **The five already-extracted versions are back-filled; the 93 historical
    bundles are not.** `archive capture` imports a version that is already in
    `sections/` and `exported/`, which is what puts 2.28, 2.32, 2.35, 1.18 and
    1.19 into the archive and gives `changelog` two entries to compare on the
    day it is written.

    What turned up while checking this: the "old bundles cannot be re-fetched"
    constraint is about *future* patches. `IdleonWikiBot3.0/codefiles/` and the
    `-master` copy hold **93 historical bundles** between them, from
    `idleon120.txt` dated May 2021 through `idleon2.52.txt` and on to
    `idleon1.04` .. `idleon1.19`. Bundle size is monotonic across them
    (2.52 at 44.6 MB, 1.04 at 45.0 MB, 1.19 at 47.75 MB), which both dates the
    renumber -- it happened after 2.52 -- and confirms that capture order for the
    five is 2.28, 2.32, 2.35, 1.18, 1.19, running backwards from label order.
    Back-filling all 93 is possible and will never be cheaper than now, but it is
    hours of pipeline, roughly 650 MB of working tree, and many old bundles will
    fail to build repositories against today's models. That is its own task, not
    a clause in this one. None of the 93 has a `default.pak`, so none of them can
    ever carry assets or hashes.

## Logic simplification and the app

Settled 2026-08-24, after the survey recorded in `current_state.md`. The maintainer: *"some
lines are still engine garbage"* and *"the first math in some of the files is a
bunch of intermediate maths to get a final value. It's not much easier than the
original right now."*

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
42. **A GUI is wanted after all — a local web app on stdlib `http.server`.** This
    revises decision 31, which chose an HTML file and no app. What changed is
    scope: a page opened from `file://` cannot fetch its own JSON, so browsing 997
    rules and 4,683 rows means pre-rendering everything into enormous HTML. A
    local server removes that limit for the cost of one command, stays stdlib, and
    needs no new dependency. Decision 31's actual reasoning — no toolkit, no event
    loop, no window code, no dependency — all still holds; only the delivery
    changed.
43. **Three views: the patch changelog, a rule browser, and a data browser.** No
    asset browser. The rule browser is the one that pays for itself twice, because
    it is how the residue from decision 41 gets looked at.
44. **The app absorbs the changelog page, but the changelog stays renderable as a
    standalone document.** the maintainer: *"we will need to write it to the wiki at some
    point so keep that point open."* So the renderer is a function that produces a
    document, and both the app view and the file on disk call it. Nothing about
    the changelog may assume a server is running, or the wiki export will have to
    be written twice. Wiki publication itself is not built now — the seam is.
45. **The app is read-only, but it hashes the installed bundle and says when a
    build is not yet captured.** Decision 31 rejected triggering `update` because
    background execution and progress reporting are most of the work and none of
    the value; that reasoning is unchanged. Reporting an uncaptured build removes
    most of the reason to want the button.

## Logic simplification, the mechanism

Settled 2026-08-24 while dispatching Task 06, after the survey in
`current_state.md`. Decisions 38-41 said *what* to build; these say *where* the
code lives and *how* it stores what it finds.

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

50. **The archive is local: `archive/` is gitignored.** the maintainer's decision, taken on
    2026-08-24 after the archive had been built, seeded and committed, and it
    reverses the storage half of 25, all of 34's first clause, and 35. The
    repository holds the code that captures a version and reads one back; the
    captures live on disk and nowhere else.

    **The reason, given 2026-08-25:** *"I dont think it belongs to be committed
    since the package generates all the data."* That is the argument the entry
    was missing, and it holds -- the repository is the thing that makes captures,
    so committing its output is committing a derived artefact.

    It also has a consequence the decision did not anticipate. If the reason to
    keep captures out of git is that they are generated, then what genuinely
    deserves keeping is the *input* they are generated from -- the bundle. See
    decision 71. What can be recorded is what the choice costs, measured rather
    than guessed:

    - The repository drops from 41.13 MiB packed to 300.79 KiB. All of that
      difference is the archive, and 38.6 MiB of it is the blob seed.
    - Each further version would have cost about 381 KB of history, because
      consecutive builds are near-identical and git deltas them.
    - `archive/` is now the only thing in the project with no second copy.
      `sections/` and `exported/` are gitignored too, but those rebuild from the
      installed game with two commands. A capture does not rebuild from
      anything: Steam overwrites the bundle in place, and `archive/blobs/` holds
      the only surviving copy of any art a later patch redraws. Losing the
      working tree loses the one thing the whole task exists to preserve, so the
      directory wants a backup that is not this machine.

    Two things fell out with it. `.gitattributes` is gone -- it existed only to
    stop `core.autocrlf` rewriting the archive's line endings on checkout, and
    nothing checks the archive out any more. `docs/changelog/` stays committed:
    it is small, it is the human-readable record, and decision 28 is untouched.

## Logic simplification, as built

Settled 2026-08-25 while implementing Task 06, after the measurements recorded
beside each one.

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

## The port gap

Settled 2026-08-25 while triaging Task 09, after the measurements recorded in
`current_state.md`. Written by the Task 09 worker under a marked heading rather
than claimed against the running numbers, per MASTER_STATE's rule about
concurrent appends; 52 was the highest in the file at the time.

53. **The port source is the fork at
    `C:/Users/AJZul/Downloads/IdleonWikiBot3.0-master/IdleonWikiBot3.0-master`,
    165 repositories, and it is the denominator coverage is measured against.**
    There are two 3.0 trees on disk and the brief measured the wrong one.
    `Desktop/IdleonWork/IdleonWikiBot3.0` is the maintainer's own, 120 repositories, stopped
    at the 2.28 era; the fork is a **strict superset** -- `set(own) - set(fork)`
    is empty -- and carries the World 6 and 7 tables the game has since added.

    The choice was already made in practice and only needed stating: eight 4.0
    repositories exist *only* in the fork (`BubbaUpgradeRepo`,
    `ZenithMarketRepo`, `LegendTalentRepo`, `CoralReefUpgradeRepo`,
    `OrionUpgradeRepo`, `ResearchGridBonusRepo`, `BigFishBonusRepo` and the
    spelunking `UpgradeRepo`), so they were ported from it. Measuring against the
    120 would report those eight as having no source at all and would hide 45
    real targets. The cost accepted is that the fork is someone else's work and
    its newer repositories have not been checked by the maintainer; the triage answers that
    by evidencing each row rather than trusting the fork's shape.

    This corrects the brief's headline: the gap is **111 fork repositories with
    no same-named 4.0 class**, not 78, and 4.0 has 61 repository classes, not 59
    -- two files hold two repositories each, which is also how three already-ported
    repositories went on being reported as outstanding.

54. **The tracker measures coverage over every fork repository; the triage that
    lets it do so is hand-maintained in `overrides/port_map.toml` and is
    machine-verified on every run.** `docs/still-to-port.md` answered "what did
    the generator choke on", which is a different question from "what is
    missing" and a much smaller one. Measured: of 165 fork repositories the
    generator recorded 38 and dropped **127 before any record** -- 51 as already
    ported and 76 through six unrecorded `continue`s. It also listed three
    repositories that had since been ported, because its already-ported test
    matched model-module stems rather than repository classes.

    Renames and deliberate drops are a human's judgement, so they go in TOML with
    `overrides/`'s usual `evidence` field, not into Python. What is *not* left to
    prose is the check: a claimed rename must name a 4.0 repository that exists
    and that reads at least one section the fork repository read, or the report
    raises. Name similarity is not evidence, and this is the failure the brief
    called the worst outcome available -- `EnemyRepo` -> `MonsterRepo` and
    `PostOfficeRepo` -> `PostOfficeUpgradeRepo` were both plausible and both
    wrong. Verified renames: `DungItemRepo` -> `DungeonItemRepo`,
    `DungEnhanceRepo` -> `DungeonEnhancementRepo`, `EnemyDetailsRepo` ->
    `MonsterRepo`, `TalentNameRepo` -> `TalentRepo`.

55. **`tools/port.py` is no longer throwaway, which answers Task 08's first open
    question.** It was excluded from the refactor on the grounds that it was a
    one-off with 39 repositories left in it. There are 111, the generator can now
    emit none of them without help, and it is the only thing that knows what the
    fork contains -- so it is the instrument the coverage number is measured
    with, and it has to be readable. Its silent `continue`s are the defect, not
    its length.

56. **The three aggregators are ported as real 4.0 repositories.** `ItemRepo`,
    `EnemyRepo` and `SourceRepo` join other repositories into one nested model.
    4.0 already has the mechanism -- annotated dependency attributes resolved
    topologically -- so an aggregator is an ordinary repository whose sections
    tuple is empty. Leaving the join to whoever consumes the export was rejected:
    it would move a decision about what an item *is* out of the place that can
    fail loudly about it. They are late work regardless: `SourceRepo` alone has
    **16** dependencies, not the eight the brief says, and 347 lines. `ItemRepo`
    will be built without `notes` and without the wiki `itemSet`, because both
    come from repositories decision 3 drops; the absence is recorded on the row
    rather than filled with an empty value.

57. **`SpecificItemRepo` keeps its 20 subtypes.** The fork dispatches on
    `typeGen` into `ArmourItem`, `WeaponItem`, `ObolItem`, `StampItem` and 16
    others. One model with every field optional would be a much smaller port and
    is exactly the widening `coding_style.md` forbids -- and it would flatten the
    TypeScript interfaces decision 2 keeps deliberately. One model per file, a
    discriminated union on `typeGen`.

58. **The next batch after the item repositories is the enemy group**, and the
    NPC group waits. Eight repositories -- `DropTableRepo`, `EnemyTableRepo`,
    `SubTableRepo`, `BossDetailRepo`, `EnemyNavRepo`, `MapDataRepo`,
    `DungEnemyRepo`, `DetDropsRepo` -- plus `MapNameRepo` and `MapPortalsRepo`,
    which `MapDataRepo` needs. It has a foundation the NPC group does not:
    `MonsterRepo` is already ported and is what all eight key off.

## Task 10 — the identification backlog (numbers not yet assigned)

Settled with the maintainer on 2026-08-25, during Task 10's question round. Written under a
heading rather than as numbered entries because Task 09 was appending to this
file at the same time and both would have reached for the next number, which is
the collision that already happened once at 46. **The architect should number
these A–D as 59–62 or wherever they land.**

**A. The scene table is read into `_scenes.json`, and `AssetRepo` gains a fourth
naming route.** `extract/scenes.py` mirrors `extract/resources.py`: a pass in the
runner writes `sections/<v>/_scenes.json`, and the repository reads it through the
ordinary section mechanism. Rejected: a `SceneRepo` exporting the map list as data
in its own right, and binding the `scene-` family through
`overrides/asset_families.toml`. Both were offered and both are more than the
brief asked for -- the second in particular would put a hand-written binding in
front of a table the game itself ships, which inverts the evidence order the
override file exists to record. The route sits *ahead* of the family route in
`AssetRepo.build` for that reason: `scene-15` also splits into the family
`scene-` at index 15, and the game's own answer must win.

**B. Twenty proposals per review round, and a short round beats a padded one.**
`tools/asset_families.py` now opens `docs/asset-families.md` with a "This round"
section of the twenty best-evidenced candidates, each with its evidence and a
ready-to-paste TOML stub, above the full ranked table. A candidate only enters a
round if the bundle builds its filename by name somewhere; padding the twenty out
with the next-best size matches would fill the round with exactly the coincidences
decision 24 exists to keep out. 53 of the 325 qualify today, so the rounds run out
of evidence before they run out of families -- which is the honest shape and is
why the tool says so rather than always printing twenty.

**C. The 372 numbered save-state slots are recorded as a dead end.** Written up in
`docs/architecture.md` as a settled limit rather than left as a backlog item that
might one day close. The measurement that decides it: three of the 55 attributes
share a name with a shipped section, and in those three the slots the logic
actually uses fall *inside* the shipped table's row count 13 times out of 14. So
the obvious method -- match the attribute to the same-named table and take its row
names -- produces confident wrong labels on well-behaved-looking data and trips a
bounds check only once. Naming these needs the game's *writes*, which is a
different analysis over a different part of the bundle, and that is where any
future attempt starts.

**D. The three suspected off-by-ones stay as they are, and stay open.** the maintainer:
"leave them for now, lets come back to it". `Spelunky[34] = SmokeMeat_Multi`,
`Spelunky[37] = CharismaBonus` and `HolesInfo[52] = MeasurementBonusTOTAL` keep
their bindings and their `evidence = "rule"`, and the note stays on the board.
Recorded so the next worker knows this was deferred deliberately and does not
re-derive it as a fresh finding.

## Logic rule inputs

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

## Expression simplification and input naming

Settled 2026-08-25, after Task 06 landed and the remaining noise was surveyed.
The maintainer: *"I want a new one to try and simplify the actual expressions"* and *"It
should also try and name input variables better, but that may need another job."*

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

## Corrections and new findings, 2026-08-25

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

66. **Every image blob in the archive is a gzip stream saved under a `.png`
    name.** Found 2026-08-25 after the maintainer reported that no PNG would open.

    Measured: **all 16,232 blobs** begin `1f 8b 08`, which is gzip, not
    `89 50 4e 47`. Decompressing one yields a valid 525x152 PNG, so nothing is
    lost -- but no image viewer can open any of them, and side-by-side art was
    the entire justification for the 38.6 MB store (decision 30).

    The cause is that `default.pak` stores its assets compressed and
    `Pak.read()` returns what is stored. The module already knew this for two
    files -- its docstrings say `resources.mbs` and `scenes.mbs` come back
    "still gzipped" -- and the knowledge was never applied to images.

    A second question falls out and is genuinely open: `extract/runner.py`
    hashes `pak.read(asset)`, so the content hash covers the *compressed* bytes.
    A future build that recompresses an unchanged image at a different setting
    would then report it as redrawn. Task 14 owns both.

67. **Findings that cannot be settled from the bundle go to
    `docs/questions-for-the-developer.md`.** the maintainer, 2026-08-25: the developer holds
    the master documentation, so a cohesive list can be asked in one go rather
    than a question at a time.

    This is a working agreement, not a task. Anything a worker cannot resolve
    from the game's own data -- a slot with no name, a family with no evidence,
    a container whose nature is undecidable -- is written there with what is
    already known and what specifically is being asked. The bar is the same as
    `overrides/`: a question carries its evidence, so the developer is asked to
    confirm or correct something rather than to explain from scratch.

## Task 04 — runner split, worker's findings

Not numbered: per the hazard note in `MASTER_STATE.md`, numbering in this file
is the architect's to assign. Recorded here so the reasoning is not lost.

**The resource and scene passes independently re-read the asset manifest,
rather than being handed the asset pass's already-parsed list.** The brief's
pseudocode showed `resource_pass(bundle.data, ...)` taking the raw bytes, and
that reading turned out to matter: the pre-split `_extract_assets` returned
early with only its own `SectionResult` when the manifest failed to parse,
never calling `_extract_resources` at all -- so a manifest failure produced one
failed section in `_manifest.json`, not two, silently omitting the resources
entry rather than recording it as failed. That contradicts the project's own
"recorded as failed, not skipped" pillar (`coding_style.md`), and the brief
independently names this exact coupling as "the smell" the split exists to
remove. `resource_pass` and (once Task 10's scene table landed mid-task, see
below) `scene_pass` now each call `read_manifest` themselves and report their
own failure. This changes `_manifest.json`'s contents only in the case where
the manifest cannot be parsed at all, which no captured version has ever hit --
verified byte-identical against 1.19, where the manifest parses -- and costs a
few thousand extra dict lookups against an extraction that also parses a 36 MB
bundle.

**Landed while Task 10 was in flight, and had to be redone once.** `MASTER_STATE.md`
flagged this exact seam in advance -- "04 and 10 meet at a seam" -- and it was
real: Task 10 committed a fourth pass (`_extract_scenes`, using
`extract/scenes.py` and `extract/pak.py`'s `scene_table`) to `extract/runner.py`
on `main` partway through this task, after this worker had already read the
pre-Task-10 file and wired up a first split with only three passes. Overwriting
`runner.py` with that first split would have silently deleted Task 10's work.
Caught by `git status`/`git log` before anything was committed; the split was
redone against the post-Task-10 `runner.py`, adding a fourth module,
`extract/scene_pass.py`, matching `resource_pass.py`'s shape exactly (including
the independent-manifest-read decision above, which Task 10's bolted-on
`_extract_scenes` had inherited from `_extract_resources`).

**Two of the brief's stated constraints do not hold, measured by grep.**
`ASSETS_SECTION` and `RESOURCES_SECTION` are not imported from
`extract/runner.py` by `repos/misc/asset_repo.py` -- that file defines its own
copy of `RESOURCES_SECTION` (and, since Task 10, `SCENES_SECTION`) as a bare
string literal, importing nothing from `extract`. Likewise `repos/version.py`
does not import `load_section` or `_safe_filename` -- it reads
`<version>/<section>.json` directly with its own `section()` method. The actual
constraint is narrower than stated: `store/capture.py` imports
`ASSETS_SECTION`, `RESOURCES_SECTION` and `DIGEST_LENGTH` from
`extract.runner`, and `cli.py`, `store/update.py` and the tests import
`extract_bundle`, `ExtractionReport` and `load_section` from there. All of
those keep working -- `extract/runner.py` re-exports the constants via
`__all__` -- so nothing broke, but the brief's named reason for keeping them at
that import path was not the real one.

`_safe_filename` was renamed to `safe_filename` (module `extract/sections.py`,
no leading underscore) because it is now used across a module boundary --
`extract/sections.py`'s own section pass and `extract/runner.py`'s
`load_section` -- and a leading underscore signals module-private, which it no
longer is.

68. **A worker commits its own task before reporting.** Added to the template as
    step 7 on 2026-08-25. Until now nobody did, and it showed: three finished
    tasks sat uncommitted at once on 2026-08-25 -- 49 files against three commits
    in `git log` -- and Task 04's five new modules were still loose in the working
    tree after it had marked itself done on the board.

    That is a real exposure rather than untidiness. `archive/` is gitignored by
    decision 50 and has no second copy, so an uncommitted working tree is the only
    copy of the work, and a stray `git checkout` takes all of it.

    The step is deliberately placed **after** the documentation updates, so the
    commit carries the brief, the decision log and the board entry alongside the
    code. A commit that changes behaviour without the reasoning beside it is the
    thing this project's whole documentation habit exists to prevent.

    Pushing stays out. There is no remote, and whether to have one is still open.

## Task 03 — the diff package, worker's findings

Not numbered: per the hazard note in `MASTER_STATE.md`, numbering in this file
is the architect's to assign. Sequencing was already settled -- Task 06 landed
first (decision 49), so this task moved the *finished* `logic/diff.py`,
canonicaliser included, into the package. Three things came up that the brief
did not anticipate; all three were resolvable by measuring the actual import
graph and the actual line counts rather than needing a preference call, so this
worker proceeded rather than blocking on them, and records the reasoning here.

**`logic/diff.py` had grown to 600 lines, not 374, because Task 06 added a
~250-line notation canonicaliser (decision 40) after the brief was written.**
The brief's own `tokens.py` -- self-contained, fiddly, worth reusing on its own
-- already argues for the split; the canonicaliser is the same shape again, at
roughly the same size, so it earns the same treatment. New module:
`diff/canonical.py` (`MINIFIED`, `normalise`, `unbracketed`, and the flip/fuse/
membership machinery decision 40 describes), 249 lines. Trimmed twice to land
under the package's 250-line cap without cutting any of the reasoning the
docstrings carry -- shorter sentences, not fewer facts.

**`write_rules`/`rules_of`/`load_rules`/`RULES_FILE` went to a new
`logic/rules.py`, not `diff/` and not `store/`.** The brief guessed they might
be archive concerns for Task 01's owner to claim. Measured by grep instead:
`store/capture.py` only ever wants the `RULES_FILE` constant, to build a path,
and `store/report.py` only wants `diff_rules`, the actual comparison. It is
`logic/markdown.py` -- squarely inside the `logic/` package, writing the
pipeline's own output -- that calls `rules_of` and `write_rules`. Leaving them
in `diff/` would have made `logic/` reach into the comparison package for its
own artefact: backwards from every other dependency in the tree, and the
opposite of what moving code into its own package is for. `logic/rules.py`
sits beside `logic/residue.py`, the other sidecar-artefact module of exactly
this shape. `diff/logic.py` imports `load_rules` from it for
`diff_logic_versions` -- one direction, `diff` depending on `logic`, matching
the existing `from logic.report import Decipherer` import the module already
had.

**The `render()` signature question the brief explicitly delegated ("decide
deliberately... say which you chose and why") was resolved by leaving every
`render()` exactly as it stood.** The brief offered two options -- move the
per-diff limits to construction time, or have the protocol carry them -- and
this worker chose neither: `cli.py`'s four standalone commands
(`sections-diff`/`assets-diff`/`logic-diff`/`data-diff`) expose `--limit`,
`--context`, `--full`, `--names-only` as genuine per-invocation CLI flags an
operator chooses at the command line, not fixed per-comparison defaults --
moving them into the constructors would only relocate the same parameter while
coupling *what changed* to *how much to print*. `Comparison.render(self) ->
str` only needs to be callable with zero arguments, which was already true of
all four (confirmed by `mypy --strict`, and now by
`tests/test_diff_package.py`, which builds a real `list[Comparison]` out of all
four and lets mypy check it structurally rather than trusting the brief's own
claim on faith).

**`store/report.py`'s `Changelog` was left as it stands, not rewritten to use
`diff.CombinedReport`.** Its own docstring already names this task as "where a
shared shape belongs, if one is wanted" -- but `Changelog` does more than loop
over comparisons: it handles a `MissingArtefact` per comparison (a capture that
never held what it needs, which must render as "not comparable", never as "no
changes"), and produces both a terminal report and a markdown page. Rewriting
that around the new minimal protocol would be a second, riskier change bundled
into a "moves, not rewrites" task, for a file `MASTER_STATE.md`'s Files column
for this task never named. `diff/__init__.py` instead gained a smaller,
genuinely new `CombinedReport` -- comparisons in, one render loop out -- as the
brief's design table asks for ("the Comparison protocol, and a combined
report"), and `store/report.py` only had its four import lines updated to the
new module paths. The acceptance criterion ("changelog renders all four
through one loop") was, on inspection, already true of `Changelog.render()`
before this task touched it -- it loops over pre-rendered `Comparison` bodies
today, which is a different (and older, private) `Comparison` dataclass from
the one this task added to `diff/__init__.py`; the coincidence of names is
noted here so nobody conflates the two.

**Found while verifying the real pipeline, not caused by this task:**
`logic-diff 1.18 1.19` now reports 278 changed rules, against the 13 quoted
everywhere else in these documents. `diff/canonical.py` is a byte-verbatim
copy of the algorithm this task moved, so nothing about *how* rules compare
changed -- only *which* rule sets are being compared. This is decision 52's
named boundary: the archive's 1.19 capture is in the post-Task-06 format,
1.18's is not, so the 260 rules whose reformat was structural rather than
notational cannot converge until both sides are re-run through the current
pipeline. 1.18's bundle is not one of the 93 fully-gone historical ones --
it survives as `idleon1.18.txt` in the 3.0 fork's `codefiles/` (decision 53) --
so re-capturing it is possible, just not done by this task. Recorded here so
whoever next runs `logic-diff` on these two versions does not re-diagnose it
as a bug in the move.

69. **The 3.0 fork moves to `Desktop/IdleonWork/`, beside this project.** Settled
    2026-08-25, closing the question Task 09 raised. It had been in `Downloads/`,
    which is not a place things are kept, while being both the port source and
    the denominator of the coverage number -- clear it and
    `tools/port_coverage` cannot run at all.

    No Python hardcodes the path: `survey` and the coverage report take it as an
    argument. So this is a move plus the paths quoted in `tech_stack.md`,
    `current_state.md` and the Task 09 brief, not a code change.

70. **The archive stores the bundle, not what the bundle generates.** Settled
    2026-08-25, following straight from decision 50's reasoning -- if captures
    are kept out of git because the package generates them, then the thing worth
    keeping is the *input*.

    Measured, the input is also cheaper than its outputs. `N.js` is 23.5 MB and
    gzips **5.5:1 to 4.2 MB**; the manifest, rules and data it generates are
    7.8 MB raw per version. So a bundle is smaller than the artefacts it
    produces, and it produces them -- the reverse is impossible.

    What a capture holds from now on:

    - `bundles/<label>.js.gz` -- 4.2 MB, regenerates the manifest, the rules and
      the data whenever they are wanted
    - `blobs/` -- images, kept because a bundle **cannot** regenerate them. They
      need `default.pak`, which is 41 MB, does not compress, and is only ever
      available for the currently installed build.

    The derived JSON is dropped for new captures. `changelog` extracts from the
    archived bundle when it needs artefacts that are not on disk.

    **The four existing historical captures are grandfathered.** 2.28, 2.32, 2.35
    and 1.18 came from codefiles and have no bundle archived, so they keep their
    derived JSON -- it is all they have. The archive is therefore mixed by
    design, which is exactly the case decision 36's "a capture records what it
    lacks" was written for.

71. **Only archive from here forward. The 93 historical bundles are not
    back-filled, and Task 13 is cancelled.** The maintainer, 2026-08-25: *"All
    old bundles that before the current should not be archived. We should only
    archive from now on."*

    The four captures already in the archive stay -- they cost about 30 MB, they
    are already there, and 1.18 is the only thing 1.19 can currently be compared
    against. Nothing is deleted; nothing more is added.

    This closes decision 37's "possible and never cheaper than now" as
    deliberately declined rather than deferred. The bundles remain on disk in the
    3.0 tree if that is ever revisited, and decision 70 makes revisiting cheap --
    it would be a copy-and-compress rather than 93 pipeline runs.

72. **`NpcHeadRepo` keeps 3.0's rolled values as overrides; only NPCs added later
    are rolled fresh.** The maintainer, 2026-08-25: *"make overwrites for the
    ones that exist already, but all new ones should be randomly generated."*

    This closes the question decision 4 left open. 3.0's `doMMM` and `doStarsign`
    called `random.choice` on an unseeded global, once, only for NPCs with no
    wiki page -- so the values were rolled once and are not reproducible from the
    code. They survive in the 3.0 tree's exported `NpcHeadRepo.json`: **95 NPCs,
    94 with a maiden name and star sign, 95 with a birth weight.**

    Lifting that table into `overrides/` keeps every value the wiki already
    shows, which reseeding would have changed. A new NPC has nothing to preserve,
    so it gets a fresh assignment seeded from its name, stable thereafter, as
    decision 4 describes.

