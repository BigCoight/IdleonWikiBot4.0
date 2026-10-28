# Task W102 — Every subject rebuilt once: no hardcoding, typed rows, joins in repositories

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: as little hardcoding as possible in every subject and repository, and every override row and typed value in the package existing only because it must: the game does not hold it, or it is the wiki's or the bot's own choice, named once with its reason. Everything the game holds is read from it.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`context/review/register.md`](../context/review/register.md) (section 2 and 3), [`standards/merge_review.md`](../standards/merge_review.md). The maintainer, 2026-10-27: "I want all overrides and constants only there if they must be there."

Measured on `main` after W100 (2026-10-27):

- `overrides/tables/constants.toml`: 370 declared module-level numbers in `subjects/` and `repos/`: 209 game claims (typed, with a check), 101 bot parameters, 57 pending, 3 wiki choices.
- 2,052 named UPPER_CASE module constants across the package (repos 434, facts 406, subjects 237, core/wiki 212, core/tools 137, core/extract 135, core/store 105, …): the guard sees only those in `subjects/` and `repos/`.
- 3,118 inline numeric literals other than 0, 1, -1, 2 and 100, in 710 of 1,894 files (facts 751, models 562, subjects 455, repos 401, core 1,000+). Some are code anchors (an index in the game's code a fact matches), some are game values the guard never sees.
- 142 override files: 105 checked against each build, 39 not checkable (the wiki's choices, layout, places, the version list, the NPC knowledge). The register's O3 rows (talent names, gem shop, enemy pages, 128 of 188 stat names found in the game's text) were not dropped row by row.

**What the maintainer wants (2026-10-27), which this task serves:** constants are allowed; what is not allowed is a value that goes stale after an update with nothing saying so, and a wiki missing information with nothing saying why. So:

1. **One place per piece of game knowledge.** What the game's code holds is a fact (read each build). What the code cannot give lives in a shared constants file, once. Code imports it by name; no game value is typed twice, and a wrong value is fixed by changing one line.
2. **Constants files split by place**, the same `area/system` tree as the code (`overrides/constants/<area>/<system>.toml`, or the shape the task proposes), replacing the one `constants.toml`. Each entry: its value, its kind, where it came from, and the check that refuses a build contradicting it.
3. **Stale and missing are reported, never silent.** On every `update`, the run's summary lists: each constant a new build contradicts (with the check that caught it); each fact that failed to read; and each wiki table or field that came out empty or shorter than the build before, with the reason (a held repository, a refused fact, a constant out of date). A missing value on the wiki always traces back to one line in that report.

**The example the maintainer gave (2026-10-27):** `subjects/caverns/layers.py` copies two of the game's formulas into Python (`efficiency_shown`: `0.25 * 20000 * _scale(cavern) * 1.8**layer`; `resource_required`: `_scale(cavern) * 200 * 2.2**layer`). `overrides/tables/ported_rules.toml` lists 28 such copied rules with the text each depends on, but `core/wiki/ported_rules.contradicted` is read only by `update-checklist`: a changed rule is a line on a checklist, and the old numbers still reach the wiki. That is the failure this task removes:

- **No formula is copied: a formula is a fact, and the subject reads the fact.** Each of the 28 ported rules becomes a rules fact (`facts/world7/table_rules.py`'s `rules_fact`, as `DIVINITY_BLESSING_RULE` is for the Divinity calculator): the build's own rule, read every build. The subject asks its repository for the rule (`repo.rule(FACT, "MotherlodeEffBase")`) and evaluates it with the inputs its table varies (the layers cleared), or publishes it as a calculator formula. A changed formula then shows in the facts history and the changelog's rule prose; one that no longer reads is a refused fact, which holds the page with its reason. `ported_rules.toml` ends empty, or holds only a rule `run_rule` cannot evaluate, with why.
- **A copy that must stay holds its page.** Where a rule's text no longer matches, the version records a problem on the repository or subject that copies it, so the data page is held (not sent) and `update`'s summary names the rule, the page and the text that changed.

**The standard (the maintainer, 2026-10-27): as little hardcoding as possible in every subject and repository.** Not only numbers: a formula copied from the game (the Caverns layers), a list of names, a label, an index into a section, a count, a threshold, a column position, a unit conversion the game defines. For each, in this order:

1. **Read it**: a section, a fact (a shape over the game's code), `run_rule` for a formula, a repository another subject already has.
2. **Derive it**: from something already read (a count from a list's length, a position from a name's index, a range from the data's own bounds).
3. **Keep it, once**: only where neither is possible, in the shared constants file of its place, named, with why the game cannot give it and the check that refuses a build contradicting it.

The target is per file, not per list: each subject and repository is gone through whole, and the change note gives, per area, the typed values before and after and every one kept with its reason. A value kept twice is a finding; a value kept without a reason is a failure.

**Game knowledge spelled in more than one place is hardcoding too.** The maintainer's example (2026-10-27): `subjects/arcade.py`'s `_arcade_curve` maps the game's scaling functions (`add`, `decay`, `intervalAdd`) to a `Module:PerLevel` curve by hand. The same game knowledge is written three more times: `models/formula.py` (the evaluator, one lambda per function), `models/common/level_curve.py` (`LevelCurve` from a function name), and `core/wiki/curves.py` (`scaling_curve`, which says `intervalAdd` has no notation while Arcade publishes one; the copies already disagree). The fix: the game's scaling functions are known in one place (`models/formula.py` with `LevelCurve` built from it), a row's curve is its model's `bonus_curve` (`BonusCurved`), and one writer in `core/wiki/curves.py` turns a `LevelCurve` into the `Module:PerLevel` shape. Every subject publishes through it; `_arcade_curve`, `scaling_curve`'s own mapping and `bonuses.py`'s `intervalAdd` branch go. Search the package for every other spelling of a game function name, stat code, scaling kind or screen label outside its one home, and fold each the same way.

**The hardcoding patterns, measured in `models/`, `repos/` and `subjects/` (2026-10-27), each with its one home.** The extended guard reports each pattern's count per area before and after.

| Pattern | Count | Home instead |
| --- | ---: | --- |
| Typed numbers (module constants and inline values) | 370 declared, 3,118 inline package-wide | read, derived, or one constants file per place |
| Copied game formulas | 28 in `ported_rules.toml` | rules facts the subject evaluates |
| Game vocabulary spelled again (scaling functions, stat codes, screen labels) | e.g. 4 copies of the scaling functions | its one home (`models/formula.py`, the stat names, the screen's fact) |
| Wiki file names typed (`"X.png"`) | 141 | the picture index (`PictureIndex`), never a typed file |
| Regex over game text | 118 | a shape or the syntax tree where it reads code; one shared text reader where it reads a description |
| Typed lists of names or labels (4+) | 76 | a section or fact; a wiki choice once, in its place |
| Typed lookup tables (dicts of names) | 24 | a section, a fact, or one override file with evidence |
| An id prefix tested (`startswith("Cards")`) | 16 | the item's own type or kind from the item data |
| Nested numeric indexes into a table (`row[3][12]`) | 14 | `section_indexes` names, through the repository |
| Time units typed (60, 3600, 86400) | 10 | one units module |
| Wiki pages or anchors typed (`"Alchemy#Liquid_Shop"`) | 2+ | the page names override, or the place's page |
| A specific game id compared | 1+ | a property of the row, never its id |
| Lua modules typing game facts (world names, headers, captions) | see register H5 | a published list the module reads |

What to do:

- **The guard covers everything.** Extend `core/tools/checks/constants_scan.py` from module-level numbers in `subjects/` and `repos/` to every layer (`core/`, `facts/`, `models/`) and to inline literals in a value position (an argument, a comparison, a return, an arithmetic operand). A code anchor (a literal a shape matches in the game's code) is its own kind. Report the count per kind before changing anything.
- **Each game value takes one of four forms**, in this order of preference: read from the game (a shape, `run_rule`, a section); a game claim with its check, only where no read is possible, with why; a named bot parameter or wiki choice in one place per system, with its reason; a code anchor. "Pending" ends at zero.
- **Game claims become reads where the game holds them.** A claim with a check is still a typed number; each of the 209 is read if it can be.
- **Every override row is read, ruled or kept with its reason.** The O3 rows dropped where they equal the game's text; each `NOT CHECKABLE` file confirmed as the wiki's or the bot's choice; each checked file's rows compared with what the game now holds.
- One world (or area) per commit; every commit proven with `output-compare`. A read that would change a page is listed, not applied, for the maintainer.

## Part two: every subject publishes typed rows (was W105)

The maintainer, 2026-10-27: "Subjects should have their own model"; and W102 and W105 are one pass, since both open every subject. Each subject is gone through once, for all of: its hardcoding (part one), its row models, and its joins.

Measured on `main` (2026-10-27): 3,948 `Any` / `object` annotations: `dict[str, Any]` 1,160, `list[dict[str, Any]]` 787, `: Any` / `-> Any` 778, `[Any]` / `Repository[Any]` 288, `Mapping[str, Any]` 87, `object` 78. By layer: subjects 1,206, repos 597, facts 528, core/wiki 430, the rest in core.

- **A row model per published table**, beside its subject in the subject's place (`subjects/<area>/<system>/`), built from the columns the table already declares (`core/wiki/subject_declare.py`, `Table`): one source for the columns, the row model and the data page's keys, not three. The subject fills the model; the data page is written from it. A misspelled field is a type error.
- **The Lua side checked against it.** A test reads each subject module's field reads (the `one.<field>` a module draws) and fails where a module reads a field the row model does not have.
- **Repositories typed by their model** (`Repository[Model]`, never `Repository[Any]`); **facts return their declared model** (`Fact(gives=…)`), not raw records; text and number helpers take the types they handle (`GameText | str`, `float`), not `object`.
- **Long signatures go with the dicts.** The 47 functions taking more than 6 parameters take one typed object instead (a row model, a context), and a test keeps new ones out.
- **The ratchet.** A test counts `Any` and bare `object` per layer and fails when a layer's count rises; the counts only shrink. Legitimate uses (the wiki API's JSON, the game code's parse tree, the JSON writer) are named in one list with why. `models/` and `repos/` reach zero first.
- One subject (or area) per commit, each proven with `output-compare`: every data page byte-identical.

## The design it starts from

[`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md): load, check, join (Combined for game data, View for a page's joins) and shape, each with one home; the maintainer's rulings and the rules from the design's review. **Build it first on three subjects** (Arcade with `arcade_beyond`, a table-heavy subject, a bonus list), show the maintainer the before and after of each for sign-off, then roll out one subject per commit.

## Part three: subjects only shape rows

Resolving, joining and validating belong to repositories and the override loaders; a subject turns rows into its table and nothing else. The maintainer's example, `arcade_beyond` (`subjects/.../arcade.py`), does four jobs in one function: it reads an override raw (`load("arcade_currencies")`, string keys, casts), validates it by a substring search over an item serialised to JSON, joins it with the item repository, and formats numbers with a fourth copy of `whole_or_float`, raising `FactMissing` for what is an override contradicted by the build. The shape it takes:

- the repository yields typed rows with the join done (`ArcadeLevelStepRepo`: `level: int`, `price: float`, `multiplier: float`, `currency: str`);
- the override loads into a typed model once, one shape per file (two shapes become two variants), and its evidence check is an override claim run on every update, naming the field it reads;
- a field that needs a cast at every use is a model bug, fixed in the model;
- the subject is a comprehension over the repository into its row model.

Every subject's joins, override reads and validations move into its repositories and loaders in the same pass.

## Part four: repositories and models, in the same pass

Measured 2026-10-27, each fixed while the subject's repositories are open:

- **Dead casts.** `Count` is already `int` and `Numeric` `float` (`models/_core/types.py`), so `int(step.level)`, `float(step.price)` and the 26 `int(str(...))` / 8 `float(str(...))` in repositories go.
- **Sentinels read once.** A typed `Unreachable` (or similar) number beside `MaybeNumeric` reads the game's "nothing reaches this" values (`worship_rules_repo`'s `{"999", "9999"}`) for every field; no repository parses its own.
- **Named server and section codes.** `zipped(fields, ("I", "B", "A"))`, `COMPANION_ID = 0`: the server document's fields and column positions get names where the game's other sections get theirs (`section_indexes`).
- **Shared code lives in `repos/_core`**, not in another repository's module (`add_offers(repo, rows, fields, payload, model)`, called across repositories).
- **One-row repositories**: `RulesRepository` owns the single key; the 25 `ONLY = "..."` constants go.
- **No test hooks in production classes**: the 5 `history_root: ClassVar` go; a fixture points the history folder once.
- **Problems from declarations**: the 298 hand-written `self.version.problem(f"...")` become the declared requirements of the subject design, with one message form.
- **Typed section reads**: the 305 raw `self.section(...)` reads in 253 files return their section's model, ending the casts downstream.
- **Docstrings that say something**: the 47 that only repeat the class name (`"""TournamentShopItem."""`) say what the rows are and where they come from.
- **The near-identical `own_curve`s** (58 model files) fold into `LevelCurve` with the scaling functions (part one).

## Before the next subject

- **Make the shape a test, so no subject slips** (the maintainer, 2026-10-27): `tests/test_subject_shape.py` checks every subject module by its syntax tree: tables declared as `Table(<View or repository>, row=<Row>)` with no string method names; every row model typed, with no `Any`; no `needs(`, `FactMissing`, `raise`, `load(` of an override, `int(` / `float(` casts or `re.` calls in the subject; row models in the subject's file or its View module. Today's subjects not yet rebuilt are its exception list, which only shrinks: each subject W102 rebuilds leaves it, and a new subject can only be written in the shape. Its counts go into `health` (W108).
- **`new-subject` writes the shape** (`core/wiki/subject_draft.py` and its draft modules): a new subject starts as declared tables, typed rows at the top, and a View module, never the old free-function form.

- **First, fix what the Arcade merge broke on old builds** (`tests/KNOWN_FAILURES.md`): `test_rule_formula.py[arcade_cost_rule:ArcadeCost]` and `test_cost_formula.py::test_every_arcade_curve_is_the_games_scaling` read nothing on 1.00 and 1.00f. The page was proven on 1.24 only.
- **Prove each subject on an old build too**: `output-compare` on the newest build and on one early build (1.00), since the changelog, the History and these tests read every archived build.

## Spelunking

- Spelunking (`subjects/world_7/spelunking/`, 55 shape departures) is rebuilt early, so W110 can move `Module:Spelunking` onto GameTable first (the maintainer asked about it).

## How to test (the maintainer, 2026-10-27: the tasks ran a lot of useless tests after every change)

- **After each change:** ruff and mypy on the touched files, and only the tests of the subject or repository changed (its own test module, found by name or by `git grep` for the module it tests). Nothing else.
- **Once per subject or area, before its commit:** `output-compare` with `--facts`, once. Not after every edit.
- **At a handoff and at ready:** the touched test files of the whole branch, once.
- Never the full suite. A test that is slow and unrelated to the change is not run to "be safe".

- **Long functions in this layer** (W101's L4 list, `tests/test_file_sizes.py`): those in subjects, repositories and models are split here, by what their parts do.

READ: `idleonwikibot/core/tools/checks/constants_scan.py`; `idleonwikibot/overrides/tables/constants.toml`; the override folders' READMEs; `idleonwikibot/facts/shapes/`; `idleonwikibot/core/logic/run_rule.py`.

TOUCH: `idleonwikibot/**`, `tests/**`.

NOT: moves and splits (W101, merged). The Lua side of the row models is checked, not rewritten.

OPEN QUESTIONS: none; a value whose kind is unclear goes to the master with its evidence.

DONE WHEN: the extended guard runs in the tests and lists no pending value; `constants.toml` is split by place with one loader; `update`'s summary lists stale constants, failed facts and wiki tables that shrank or emptied, each with its reason (tested on a build pair where one changed); the override READMEs and `constants.toml` hold only reads' fallbacks, claims with their reasons, and named choices; each world's commit names its `output-compare`; `.claude/logs/W102.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.

HANDOFF: this is several sessions. When a session's context runs low, stop at a green commit and write `.claude/handoff/W102.md` on the branch: the areas done (their before/after counts and `output-compare` results), the one in progress and its next step, the guard's counts per kind, the baseline commit, and anything learned. Commit, push, and send `W102 HANDOFF task-W102 <head>`.
