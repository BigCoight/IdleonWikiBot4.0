# Dispatch prompt — Task W116, fifth session

| | |
| --- | --- |
| **Task** | W116 — The typed core (fifth session) |
| **Brief** | [`.claude/tasks/W116-the-typed-core.md`](../tasks/W116-the-typed-core.md) |
| **Handoff** | [`.claude/handoff/W116.md`](../handoff/W116.md) on `task-W116` |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**: continue on `task-W116` in `wt-W116`; the tree is clean, everything is committed. |

**Why this model.** Opus: piece 5 makes `Subject`, `Table` and `Shown` generic over their row, which every
subject module inherits, and makes the data page `Json`; piece 6 types fact records, page parts and the
changelog's data, read across the wiki side. Both choose types that fit hundreds of importers with no output
change. The 44 `model_validate` cases are mechanical once `Model.from_record` exists, but that piece is a
model-layer design too.

**Why this effort.** `high`: three pieces, each proven by touched tests, falling lists and the closing
`output-compare --facts`, plus the READY report with `any_types` and `health` before and after. L: 44
cleanup sites in 41 files and two typing pieces; it may need a sixth session, which updates the handoff.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W116 — The typed core, fifth session, on its branch
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W116-the-typed-core.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\handoff\W116.md
RULINGS: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\context\decisions\typed_core.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. Work in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W116,
   branch `task-W116` (`git branch --show-current` must say so). Merge `main` into it first if
   `main` has moved. Never create another worktree, never link into or out of it, never remove
   it, never `--force`. Do not touch `wt-sources` or `wt-W115`. The tree is clean. Tools run from
   the main checkout's venv: ..\IdleonWikiBot4.0\.venv\Scripts\python.exe -m (ruff, mypy, pytest).

1. READ the handoff whole (its "Fourth session", "Piece 4" and "Left" sections are the state and the
   plan), then the rulings (the maintainer's; do not reopen them: the last one makes every listed
   `model_validate` case this task's), then the brief. Ask only what the code cannot answer, showing each
   option on real rows and saying which you would choose. Keep going until you are blocked, out of
   context, or done.

2. ORDER, each piece committed when green:
   a. The `model_validate` cleanup, one commit per folder, until "model built from a dict" in
      tests/banned_pattern_cases.toml is empty: a dict literal through `Model.from_entry({...}, **extra)`;
      a code fact's record model through a new `Model.from_record(record, **extra)` in
      `models/_core/base.py` (fields read through `models/_core/field_reads.py`, as `from_attributes`
      reads them), committed with its first user; the curve models (`LevelCurve`, `PerLevel`) from JSON
      by their own `from_entry`.
   b. Piece 5: `core/wiki/subject.py`, `row.py`, `blocks.py`, `table.py`: `Subject.read` and `rows_of`
      return typed rows, `Table[R]` and `Shown[R]` generic over the row model, `payload() -> dict[str,
      Json]` (module keys and `built_by` too). Change W115's files only where a hub's new type forces it,
      and list them at READY.
   c. Piece 6: `core/extract/facts.py` (`as_record`, `Fact[...]`, the memory keys), `core/wiki/part.py`,
      `core/diff/data.py`, `core/store/archived_version.py`.
   d. `output-compare task-W116 --facts`: every data page and export identical. A difference is fixed,
      never explained away.

3. RULES that bite here:
   - A game row reaches its model through `from_row`/`from_entry` or a declared section; a value for a
     typed field from a parallel list goes through the converter of that field's own type (`number_of`,
     `whole_of`, `flag_of`, `numbers_of`, `wholes_of`; `number_or_none`, `whole_or_none`,
     `maybe_number_of` where the field allows nothing). A rule's result reaches a typed field through
     `real` or `whole` (`core/extract/arithmetic.py`); a binding map is `dict[str, Evaluated]`. Never get
     around a type error with a dict.
   - What counts as Any under the hook: `Callable[..., X]` (use a Protocol, as `Answer` and `MathFunction`
     do), `isinstance(x, A | B)` (write the tuple `(A, B)`), `float ** float` (`math.pow`), a lambda's
     parameters, `ast.literal_eval`, `typing.get_args`, `vars()`. A new file holds no Any. A named helper
     that answers a rule's call matches the banned "rule fed by hand" pattern (`answering(`): do not dodge
     a pattern by renaming.
   - Every commit lowers, to what is measured, never raising: tests/shortcut_cases.toml,
     tests/banned_pattern_cases.toml, tests/any_type_cases.toml (the changed files, tests included), the
     `any:<layer>` rows of core/tools/checks/ratchets.toml, a loose tests/test_file_sizes.py row; then
     `python -m idleonwikibot library` (docs/library.md is guarded). docs/sections.md is regenerated on
     main after the merge, since this worktree holds no extracted builds. No row is added to any
     exception list without the maintainer's go. The dead-function guard refuses a library piece
     committed before its first user.
   - A per-folder commit stashes the rest of the tree: start each from an empty index (`git reset`), and
     after a refused commit check `git stash list` before the next.
   - getattr only in facts/; cast is banned (one listed case in combined.py); reads by a name held in data
     go through models/_core/field_reads.py.
   - Run only the test files a change touches, in the background, in parallel (`-n`); never the whole
     suite; never wait on tests except the last run before READY. The known failures, and the ones that
     fail at the commit before piece 4, are in the handoff: check a new failure at the parent commit
     before treating it as yours.
   - Python files under 400 lines, functions under about 60.
   - Never --no-verify. Never push. Never merge your branch into main.
   - Nothing shipped names a task, a decision number or an assistant.
   - No wiki writes: this task makes none.

4. FINISH. Write `.claude/logs/W116.md` (Hardcoded / Likely needed elsewhere; include for the architect
   to file: take the wiki spellings out of the repositories, starting with the three listed wiki-override
   cases; the raw-section scanner matching the method name on any receiver; the labelling generator's
   loop presets still writing `self.section()`) and `.claude/changes/W116.md` (`bump:` minor; `format:`
   from comparing one export's keys old and new; `renderer:`; where the suite ran and what it skipped; no
   task, decision or assistant named) in the last commit. Report READY in the form
   `.claude/standards/merge_review.md` gives, with the `any_types` package total before (26,901) and
   after, `health` before and after, the W115 files touched, and the points the handoff leaves for the
   maintainer (whole sections read as `Shipped` in the generic core tools; the extractor's evaluator
   typed as a hub's forced change). Update the handoff instead if the session ends first.

LEAN. Usage is limited: fewest tool calls, batched scripts, narrow reads, short reports. Formal,
not narrative.

SCOPE. The brief is the whole task. A request beyond it is restated to the maintainer and filed by
the architect, not built. No background agent or workflow that writes without the maintainer's
explicit go.
```
