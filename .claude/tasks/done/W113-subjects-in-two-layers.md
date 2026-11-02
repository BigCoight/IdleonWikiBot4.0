# Task W113 — Subjects in two layers: game joins exported, pages declared

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: a subject is declarations only, over repositories; `views/` is dissolved. Game data joined with its rules becomes Combined repositories (exported); a rule run over a bot-chosen range and a page's own assembly are declared on the subject's tables. The pilots (Arcade, Bonuses, the Caverns, on W102's branch) end smaller than before W102 began, then every other subject follows in the same shape. Takes over W102's rollout.

RULES: [`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md) ("The pilot review", "Two layers, not three"); [`standards/merge_review.md`](../standards/merge_review.md), "How a worker tests": never wait on tests; `.claude/rules/subjects.md`, `repositories.md`.

**Branch from `task-W102` (7a590dad0), not `main`**: W102's pilots are not merged. Its first fix: `tests/test_rule_formula.py::test_every_cost_page_prices_from_its_rule_on_every_build[arcade_cost_rule:ArcadeCost]` fails with `TypeError: compile() arg 1 must be a string` (the 53 `test_export` registry failures are listed known). Merge `main` into the branch as it moves.

Measured at filing (task-W102 at 7a590dad0):

- Pilot lines in `subjects/` plus `views/`: Arcade 355 -> 497, Bonuses 554 -> 742, the Caverns 1,341 -> 2,067 (25 files). The target is below the "before" numbers.
- Models written twice: every View model and its subject row (`Collectible`/`CollectibleRow`, `Rupie`/`RupieRow`, `Jars`/`JarsRow`, and on); the Caverns has 36 row classes and 17 `of()`.
- `CavernValuesView.assemble` hand-builds one row of eight unrelated blocks: a rule naming foes past the list, a jar-cost lookup by index, endings filtered by kind, `HarpStringStep` copying `HarpString`, `made` derived, an invented `HarpNote(note=0)`, `round()`, `or ""`, the typed `RUPIES`.

The worked example (the maintainer, 2026-10-28) the Caverns' values become:

```python
class Caverns(Subject):
    grids          = Values(CavernGrids,        key="name",  under="grids")
    bravery_lines  = Values(BraveryLineRepo,    group="kind", under="braveryLines")
    justice        = Values(JusticeEndingFacts, key="kind",  under="justiceEndings")
    harp_strings   = Values(HarpStringRepo,                  under="harp.strings")
    harp_notes     = Values(HarpNotePrices,                  under="harp.notes")
    harp_rules     = Values(HarpRulesRecordFacts,            under="harp.rules")
    jars           = Values(Jar,                             under="jars.jars")
    collectibles   = Values(JarCollectible,                  under="jars.collectibles")
    bell_odds      = Values(BellMethodOddsRecordFacts,       under="bellOdds")
```

The work, in order:

1. **The library pieces**, each with a test: `Values`/`Table`/`Keyed` taking `under=`, `key=`, `group=`; a declared `Join(..., on=)` source; a `Sampled(rule, steps=...)` source for a rule run over a range; a display type (`SpacedText`, `ItemId`, a typed curve) published by the writer so no second model is needed. Typed curves (no `dict[str, Any]` curve anywhere) are part of this.
2. **The pilots** rebuilt on them: the Combined split (the Caverns' Gambit, measurements, monuments, Lamp, schematics, Cove, majiks, Fountain, Justice, jars with prices, Bravery foes with their names; Arcade's buckets), fact records a Combined row carries moved to `models/`, every View either Combined or a declaration, `views/` and its rules file, checks and docs removed, `views.md` folded into `subjects.md`/`repositories.md`. Proven by `output-compare --facts` identical data pages, except the changes listed below.
3. **Shown to the maintainer** with before/after file and line counts per pilot. Stop for sign-off.
4. **Every other subject**, one per commit, in the same shape (113 modules, 1,343 shape departures at filing), each with its test on a cut fixture (never `generated/`).

Data-page changes owed (each listed in the dry run; a module change is sandboxed, shown, and saved only with the maintainer's go, module before data):
- `Module:Arcade`: isPercent, func, x1, x2 and reducedCosts leave the bonus rows (costToMaxReduced instead).
- `Module:Caverns`: the harp's first note (no invented row 0) and any key `under=` cannot keep.
- No changelog or History upload for the new Combined tables: the maintainer picks those later.

READ: the decision and rules above; `.claude/handoff/W102.md` and `.claude/logs/W102.md` (on task-W102); `repos/_core/view.py`, `core/wiki/subject.py`, `core/wiki/table.py`, `core/wiki/row.py`; `views/`; `docs/library.md`.

TOUCH: `subjects/**`, `views/**` (to remove), `repos/**`, `models/**`, `core/wiki/{subject,table,row,curves}.py`, the shape checks, their tests, `docs/`, `.claude/rules/`.

NOT: facts' readers (W111); test speed (W112); the long-test splits (W109); wiki writes without a go.

OPEN QUESTIONS: none on the shape. Ask only what the code cannot answer, on real rows.

DONE WHEN: the pilots are signed off and every subject is declarations only over repositories, with no `views/`, no duplicated model, no hand-built row method, no `Any` curve; the size and shape ratchets lowered; `.claude/logs/W113.md` written; the ready message sent in the form `standards/merge_review.md` gives (it may come per stage: after the pilots, then after the rollout).
