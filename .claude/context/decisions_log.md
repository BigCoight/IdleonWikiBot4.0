# Decisions log

Decisions AJ made, with the reasoning, so they are not relitigated. Newest last.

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
10. **Detailed docs**, and maintainability by others after AJ stops: "Hopefully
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
23. **`save.` prefix on player-state reads** (AJ: "a prefix like save or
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

Settled 2026-08-24, after the survey recorded in `current_state.md`. AJ: *"some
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
    bitten by — 510 of 994 rules once "changed" and 13 really had. AJ chose the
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
    standalone document.** AJ: *"we will need to write it to the wiki at some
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
    not left as residue.** AJ's quoted rule renders `if e = save.DNSM` then a
    newline then `!hasOwnProperty(…)`: a sequence (comma) expression used as an
    `if`/`for` condition, which `_n_sequence_expression` splits with newlines and
    so breaks the head. It is a pre-existing rewriter bug rather than one of the
    five named transforms, but the acceptance rule cannot read as pseudocode while
    it stands, and the fix -- hoist the leading assignments out as their own
    statements before the `if`, keep the last element as the condition -- overlaps
    the container-alias and short-circuit work anyway. Leaving it in the residue
    count was rejected: it would fail the one acceptance criterion AJ named by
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

50. **The archive is local: `archive/` is gitignored.** AJ's decision, taken on
    2026-08-24 after the archive had been built, seeded and committed, and it
    reverses the storage half of 25, all of 34's first clause, and 35. The
    repository holds the code that captures a version and reads one back; the
    captures live on disk and nowhere else.

    **The reason is AJ's and is not recorded here.** It should be -- a decision
    with no argument behind it is the kind that gets reopened at the next
    inconvenience, which is what this file exists to stop. One line from AJ
    completes it. What can be recorded is what the choice costs, measured rather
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
