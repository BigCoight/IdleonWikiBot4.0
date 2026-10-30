# Dispatch prompt — Task W116, continued

| | |
| --- | --- |
| **Task** | W116 — The typed core (second session) |
| **Brief** | [`.claude/tasks/W116-the-typed-core.md`](../tasks/W116-the-typed-core.md) |
| **Handoff** | [`.claude/handoff/W116.md`](../handoff/W116.md) on `task-W116` |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**: continue on the existing branch `task-W116` in `wt-W116`. |

**Why this model.** Opus: the Section conversions are now well specified (the machinery and rulings exist), but pieces 4 to 6 still choose types: the evaluator's `GameValue` through `core/extract/evaluate*.py`, generic `Subject`/`Table`/`Shown`, and the fact records. Those choices fit hundreds of importers without changing behaviour.

**Why this effort.** `high`: 281 files of conversions, each world folder proven by its touched tests and the guard's count falling, then three typing pieces proven by byte-identical output. L: about 12 world-folder commits plus three pieces.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W116 — The typed core, continued on its branch
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W116-the-typed-core.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\handoff\W116.md
RULINGS: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\context\decisions\typed_core.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. Work in the existing worktree
   C:\Users\AJZul\Desktop\IdleonWork\wt-W116 on branch `task-W116` (pieces 1 to 3 and
   the Section machinery are committed there). `git branch --show-current` must say
   `task-W116`. Merge `main` into it first if `main` has moved. Never create another
   worktree, never link into or out of it, never remove it, never `--force`.
   Do not touch `wt-sources` or `wt-W115`.

1. READ the handoff whole, then the rulings, then the brief. The rulings are made
   (option A for Combined rows; a Combined names its row once through one listed
   cast; Section declarations name their model in the call; Texts/Numbers for plain
   values; rule sections through Build.section; one problem wording; tests' Any
   counts listed). Do not reopen them. Ask only what the code cannot answer, showing
   each option on real rows and saying which you would choose.

2. ORDER, each piece committed when green:
   a. Section conversions, one commit per world folder (and one for core/), until
      `scan_raw_sections()` finds none outside the extractor and the rule layer.
      Each commit: the folder's touched tests, ruff and mypy on the changed files,
      the raw-section and Any lists lowered to what is measured.
   b. Piece 4 (rules), piece 5 (subjects: change W115's files only where a hub's new
      type forces it, and list them at READY), piece 6 (facts, part, diff/data,
      archived_version).
   c. `output-compare task-W116` (add `--facts` once core/extract changed): every data
      page and export identical. A difference is fixed, never explained away.

3. RULES that bite here:
   - The commit hook checks every staged file against tests/any_type_cases.toml,
     tests included; a new file holds no Any. No row is added to any exception list
     without the maintainer's go; counts are only lowered, to what is measured.
   - getattr only in facts/; cast is banned (one listed case in combined.py);
     reads by a name held in data go through models/_core/field_reads.py.
   - Run only the test files a change touches, in the background; never the whole
     suite; never wait on tests except the last run before READY.
   - Python files under 400 lines, functions under about 60.
   - Never --no-verify. Never push. Never merge your branch into main.
   - Nothing shipped names a task, a decision number or an assistant.
   - No wiki writes: this task makes none.

4. FINISH. Write `.claude/logs/W116.md` (Hardcoded / Likely needed elsewhere) and
   `.claude/changes/W116.md` (`bump:` minor; `format:` from comparing one export's
   keys old and new; `renderer:`; where the suite ran and what it skipped; no task,
   decision or assistant named) in the last commit. Report READY in the form
   `.claude/standards/merge_review.md` gives, with the `any_types` package total
   before (26,901) and after, and `health` before and after.

LEAN. Usage is limited: fewest tool calls, batched scripts, narrow reads, short
reports. Formal, not narrative.

SCOPE. The brief is the whole task. A request beyond it is restated to the
maintainer and filed by the architect, not built. No background agent or workflow
that writes without the maintainer's explicit go.
```
