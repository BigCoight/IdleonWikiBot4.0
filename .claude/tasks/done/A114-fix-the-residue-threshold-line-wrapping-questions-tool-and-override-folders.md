# Task A114 — Raise or answer the residue threshold, fix line wrapping, split the questions tool, move the wiki-only overrides

**Absorbs the three findings tasks A112 and A113 left**, plus the test 112's new
rules broke. Unrelated to each other and merged anyway, because a worker reloads
the project's context on every spawn. The three briefs stay at
`.claude/tasks/done/` and each is read in full:

- `a-wrapped-rule-line-loses-its-indent.md`
- `the-questions-tool-is-sixteen-hundred-lines.md`
- `the-wiki-only-overrides-are-in-two-folders.md`

**Part 1 is why `main` is red.** Do it first.

---

## Part 1 — The engine-namespace threshold, after 79 new rules

`tests/test_residue.py::test_a_named_engine_class_is_no_longer_a_leaked_namespace`
asserts `counts(...)["engine-namespace"] <= 6`. On `main` it is now **22**.

**Task A112 took the corpus from 1,499 rules to 1,578**, and the new ones carry
residue the bound was measured before. The test is `TestTheRealCorpus`, so it
**skipped in 112's worktree** — the documented trap that a worktree checks out
almost no `generated/` — and only fires here.

**The number is not the question.** The bound exists because a minified receiver
is a namespace nobody named, and 95 rules once carried one. Either the 16 new
ones are the same thing the comment already excuses — *"methods on values the
formula computed, an actor, a string, an array, which have no name to give
them"* — in which case the bound moves and the comment says why; or they are a
new shape and the bound stays.

**Acceptance.** Every one of the 22 accounted for: which are the original 6,
which are new, and what each receiver is. The bound moved with a reason, or the
rules fixed. **Do not raise it to make the suite pass.**

---

## Part 2 — A wrapped rule line loses its indent

`logic/report.py:_wrap_line` keeps a line's indentation in the continuations it
writes and drops it from the first one. **Console view only**, and not from task
A112 — it was found while reading what 112 added.

**Acceptance.** The first line keeps its indent, shown on a wrapped rule before
and after. Nothing written to a file changes.

---

## Part 3 — Split the questions tool

`core/tools/reports/questions.py` is **1,643 lines against a stated cap of 400**.
It was 1,505 before 113 added 138, so the cap has been over for a long time and
this is not new — but it is four times the limit and is still the natural home
for the next kind of question.

**The residue argues against the obvious split** and that argument is worth
reading before choosing one: it is one document, and the module docstring is
that document's specification — eleven kinds of question, one vocabulary rule
that outranks all of them, and two renderings.

**Acceptance.** Under the cap, or a recorded decision that the cap does not
apply to a file that is one document, with the reason. **The generated report is
byte-identical either way** — that is the check that makes any split safe.

---

## Part 4 — The wiki-only overrides are in two folders

113 created `overrides/wiki/` for `number_templates.toml`, whose claim is *this
is how the wiki writes something we already hold* — about the wiki, not the
game, wrong only on a published page, and needing evidence about the wiki's own
templates.

**Three files already make that claim from `tables/`**: `wiki_pages.toml`,
`wiki_prose.toml` and the third the residue names.

**Acceptance.** One folder holds that claim, or the split is recorded as
deliberate with the rule for which goes where. Every reader of the moved files
updated, and their contents unchanged — this is a move, not an edit.

---

## Across all four

Tests, `ruff`, `mypy --strict` clean; test count has not fallen. Residue goes in
`.claude/tasks/<slug>.md` unnumbered, and say so in the report.

**Note, not part of this task:** `wiki/Template_SlabGrid_cell.wiki` is untracked
in the main checkout and makes `test_wiki_titles` fail. It belongs to whoever
left it there and is not yours to commit or delete.
