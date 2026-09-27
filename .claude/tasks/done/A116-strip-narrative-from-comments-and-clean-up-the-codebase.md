# Task A116 — Strip narrative from comments and docstrings, and clean up

The maintainer, 2026-09-07: *"another task that cleans up code, removes
narrative from all comments and an overall cleanup"*.

**The standard already forbids this.** `.claude/standards/coding_style.md`, under
*Comments and docstrings*:

> *A docstring answers **what this does, what it guarantees, and what it
> refuses**. Present tense, about the code as it is. **A reader who has never
> seen this project's history must be able to read the module and use it
> correctly.***

So this is enforcement, not a new rule — and reading that section first is what
keeps the task from overshooting.

## The scale, measured 2026-09-07

| | lines | |
| --- | ---: | ---: |
| Python in `idleonwikibot/` | 96,463 | 713 files |
| docstring lines | 25,450 | **26%** |
| comment lines | 7,031 | 7% |
| **prose together** | **32,481** | **33%** |

Narrative markers inside that prose:

| | occurrences | files |
| --- | ---: | ---: |
| first person (*we*, *our*, *us*) | **148** | 63 |
| past-tense discovery (*turned out*, *used to*, *nobody had*) | **69** | 60 |
| `decision N` references | 11 | 8 |
| dated observations | 8 | 6 |
| `Task N` references | 3 | 3 |

The heaviest files: `diff/changelog.py` 474 docstring lines, `wiki/data_pages.py`
469, `repos/overrides.py` 461, `extract/scene_code.py` 455, `wiki/changes.py`
**48% of the file**.

## The line, and it is not length

**The standard says formal is the target, not short** — *"a module that does
something subtle keeps its paragraph, written as specification."* So this is not
a deletion pass. What goes is **history**; what stays is **the rule**.

- *"`intToWiki` filtered, which meant a field nobody had thought to list changing
  was invisible"* — history. The rule is that a hidden field is counted.
- *"A minified name is not a name"* — the rule. Stays.

**A reason is not narrative.** Why a name is refused, why a sort needs a total
order, what breaks if an assertion changes — those are live constraints and the
codebase is right to carry them. Rewrite them in the present tense about the
code; do not delete them.

## What the standard keeps, explicitly

Do not touch these, and do not argue with them:

- **`Args:` / `Returns:` / `Raises:` blocks** — the interface, always stay.
- **A comment on a test saying what would go wrong if the assertion changed** —
  a live constraint, not history.
- **`overrides/*.toml` headers** — written for a person editing by hand, and
  they keep whatever that person needs, **evidence and dates included**.
- **`#:` attribute documentation** on dataclass and model fields.
- Write `--` for an em dash; the codebase is consistent about it.

## The one rule that governs the whole task

> *"A fact that exists only in a docstring is moved there before the docstring
> loses it."*

**Nothing is deleted that is the only record of a fact.** If a docstring is the
only place a measurement lives, it goes to `.claude/context/` or a decision file
first. A cleanup that loses a finding has cost more than it saved.

## The overall cleanup

Alongside the prose, and second to it:

- **Dead code**: anything imported by nothing but its own tests. `formula.Bonus`
  was exactly that and Task A83 removed it; find the rest and say what each was
  for before removing it.
- **The file-length cap.** `core/tools/reports/questions.py` at 1,643 lines
  against a stated 400 is Task A114's, so leave it — but report any other file
  over the cap rather than fixing them all here.
- **Do not reformat.** `ruff` decides layout; a diff full of whitespace hides
  the edits that matter.

## Acceptance

- **The five marker counts re-taken, before and after**, and every remaining
  occurrence justified — some will be legitimate.
- **No behaviour changed.** Tests, `ruff`, `mypy --strict` clean, **test count
  unchanged**, and every artefact byte-identical: a full export either side,
  compared file by file. This is the check that makes a 32,000-line prose edit
  safe.
- **Every fact relocated rather than dropped**, with a list of what moved and
  where.
- **The heaviest eight files done first**, so the work can stop at any point and
  still have been worth it.
- `format: false`, `renderer: false` — and both measured, not assumed.

## If you need more

`.claude/standards/coding_style.md` §*Comments and docstrings* is the
specification, and it names the good examples already in the tree as the target
register. `.claude/context/decisions/` is where a fact goes when a docstring
loses it.
