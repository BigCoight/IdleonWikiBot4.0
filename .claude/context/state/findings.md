# What past workers found while building

Measurements and gotchas the finished tasks turned up. Read when you are
about to touch something one of them already learned about.

## What the workers found while building

Moved out of the decisions log on 2026-08-25 when it was split by subject. These
are measurements, not decisions, and measurements live here.

### Task 04 — splitting the runner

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

### Task 03 — gathering the diffs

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

**Task 15's measurements, against build 1.19, matched the brief's own table
exactly:** 55 `save.<container>[<literal>]` containers, 52 of them not the
name of a shipped section, 1,794 call sites across those 52, and 24 ragged
indices still unidentified after filtering live against
`overrides/section_indexes.toml`. All four came out of a mechanical pass over
`exported/1.19/logic/_rules.json` and `docs/unknown-indexes.md` -- no figure
was hand-checked against the earlier hand-written document, and all four
agreeing with it independently is the actual verification that the earlier
counting was sound.

`logic/rules.py` changed shape mid-task, from another worker's concurrent
edit: `load_rules` now returns `RuleRecord` (with `.formula`, `.calls`,
`.state`, `.params`) rather than a bare string. `tools/questions.py` reads
`.formula`; `.state` -- the rewriter's own list of `save.` reads per rule --
was not used, because the version of `_rules.json` on disk at the time
predates the field (`RuleRecord.from_json` reads an old bare-string capture
with every list empty), so `.state` is currently always empty. Once a rebuilt
`_rules.json` carries it, `.state` is the more direct source for the same
analysis and worth switching to.

### Task 07 — the local app

Not numbered: another worker (Task 09, porting) was live in the tree the whole
time this ran -- see `MASTER_STATE.md`'s "Task 07 is done" for the four
decisions this produced and their reasoning; this section is measurements only.

**`RuleRecord` is the same class Task 15 found itself depending on mid-flight**
(see the entry directly above this one) -- the two tasks' concurrent edits to
`logic/rules.py` and `tools/questions.py` landed compatible with each other by
the time both were done, verified by the full suite passing (475 tests) against
the merged working tree, not by coordination between the two sessions.

**Verified against the real 1.19 bundle, not only fixtures.** Re-ran
`logic --version 1.19 --markdown` after the schema change: 997 rules written,
264 still residue-flagged (matching the count already on record), 740 of them
with at least one call recorded and 691 with at least one state read -- the
first time either number has existed anywhere, since `_rules.json` previously
kept only the rendered text. `logic-diff 1.18 1.19` re-run afterward still
reports the same 278 changed / 3 added / 540 unchanged split as before the
change, confirming `diff.logic.diff_rules` (untouched) does not see the schema
change at all -- only the two call sites that read `.formula` out of it do.

**The data↔logic cross-reference (question 2) hits 34 of 61 repositories on
the real archive**, checked both ways it can fire: a resolver call
(`overrides/logic_ids.toml`) and a direct `Section[42]` read. Sample: `Cards/
CardRepo` links to `Stuff2.CardsCollected` and `Stuff2.UniqueCardsInGame`.

**The archive's own 1.18 and 1.19 both predate `RuleRecord`** -- captured
before this task ran, so `rules.json` on disk for both is still the flat
`function.rule -> str` shape. `RuleRecord.from_json` reads it back as a
body-only record rather than raising, and `rule_browser_context.detailed`
reports `False` so the page can say so, rather than showing empty Uses/Reads
fields with no explanation. Re-capturing either would show the new fields; this
task did not do that capture, deliberately -- the existing "re-capture 1.19"
item was already waiting on Task 09's first porting batch landing, and this
task ran while it was still in flight.

**`jinja2` was declared in `requirements.txt` ("Wiki output") but imported
nowhere in the tree before this task** -- grepped to confirm before asking.
Decisions 31 and 42's "no new dependency" reasoning assumed an existing usage
to match voice against; there was not one, so `templates/app/*.html` is the
first jinja2 usage in the codebase, not a continuation of an existing pattern.

