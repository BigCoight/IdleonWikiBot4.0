# Dispatch prompt — Task W116, seventh session

| | |
| --- | --- |
| **Task** | W116 — The typed core (seventh session) |
| **Brief** | [`.claude/tasks/W116-the-typed-core.md`](../tasks/W116-the-typed-core.md) |
| **Handoff** | [`.claude/handoff/W116.md`](../handoff/W116.md) on `task-W116` |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready**: continue on `task-W116` in `wt-W116`; the tree is clean, everything is committed. |

**Why this model.** Opus: the labelling generator round-trips (it writes a repository, then recognises its
own output by rebuilding it and comparing syntax trees), and it must now write and recognise a repository
with no `build`, inside a file already over the size limit. `core/diff/data.py` types the changelog's
comparison of exports over `current_keyed` and `combined.recompose`, which hold the `Any` it rests on, and the
wiki side reads its result. Both must keep every page and export identical.

**Why this effort.** `high`: two pieces with real design left, then the closing proof and the READY report.
M: pieces a, b and the maintainer's additions are done and proven; what is left is the generator, one hub
file and its callers, the log, the change note and READY.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W116 — The typed core, seventh session, on its branch
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W116-the-typed-core.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\handoff\W116.md
RULINGS: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\context\decisions\typed_core.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. Work in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W116,
   branch `task-W116` (`git branch --show-current` must say so). Merge `main` into it first if
   `main` has moved. Never create another worktree, never link into or out of it, never remove
   it, never `--force`. Do not touch `wt-sources` or `wt-W115`. The tree is clean. Tools run from
   the main checkout's venv: ..\IdleonWikiBot4.0\.venv\Scripts\python.exe -m (ruff, mypy, pytest).

1. READ the handoff whole (its "Sixth session" and "Left (seventh session)" sections are the state and the
   plan), then the rulings (the maintainer's; do not reopen them), then the brief. The sixth session's
   rulings are in the handoff's table and belong in the rulings file too: move them there. Ask only what the
   code cannot answer, showing each option on real rows and saying which you would choose. Keep going until
   you are blocked, out of context, or done.

2. ORDER, each piece committed when green:
   a. The labelling generator (`core/tools/labelling/builds.py`, `existing.py`): the default build (a
      repository with one declared row section and no `build` holds that section's rows, keyed by `row_key`)
      broke it. It writes `row_key = "<key>"` and no build for the flat and dict shapes, and reads a class
      with no build and one row section as generated, its key `row_key`. `test_labelling_existing` passes
      again; `existing.py` does not grow (it is over 400 lines and listed).
   b. `core/diff/data.py` typed: `diff_keyed` over the export's typed shape (`ExportedData` rows:
      `dict[str, dict[str, Json]]` by repository key); `repos/_core/renamed.py` `current_keyed` and
      `combined.recompose` typed where it rests on them; callers changed only where its new types force it.
   c. The two `Any`s the handoff leaves (the facts memo's values, `part.py`'s `**options`): do not work
      around them; name them at READY for the maintainer.
   d. `output-compare task-W116 --facts` from the main checkout (`--scratch C:/oc116`, short): every data
      page and export identical. A difference is fixed, never explained away.

3. RULES that bite here:
   - A game row reaches its model through `from_row`/`from_entry`/`from_record` or a declared section;
     `from_entry` takes game data still in its JSON form only; a model made from typed values is built by its
     constructor. A value joined onto a row is a declared section's `joined=`, never `model_copy(update=)`;
     a list's keys are a `Membership`. A rule's result reaches a typed field through `real` or `whole`.
     Never get around a type error with a dict.
   - What counts as Any under the hook: `Callable[..., X]` (use a Protocol), `isinstance(x, A | B)`
     (write the tuple), `float ** float` (`math.pow`), a lambda's parameters, `ast.literal_eval`,
     `typing.get_args`, `vars()`. A new file holds no Any. Do not dodge a pattern by renaming.
   - Every commit lowers, to what is measured, never raising: tests/shortcut_cases.toml,
     tests/banned_pattern_cases.toml, tests/any_type_cases.toml (package files and test files measured
     in separate mypy runs; a test run also reports the package files it imports: count only its own), the
     `any:<layer>` rows and `subject_shortcuts` of core/tools/checks/ratchets.toml, a loose
     tests/test_file_sizes.py or tests/subject_shape_cases.toml row; then `python -m idleonwikibot library`.
     No row is added to any exception list, and no home to any check, without the maintainer's go. The
     dead-function guard refuses a library piece committed before its first user.
   - A commit that stashes the rest of the tree starts from an empty index (`git reset`); after a
     refused commit check `git stash list` before the next.
   - getattr only in facts/; cast is banned (one listed case in combined.py); reads by a name held in
     data go through models/_core/field_reads.py.
   - Run only the test files a change touches, in the background, in parallel (`-n`); never the whole
     suite; never wait on tests except the last run before READY. Check a new failure at the parent
     commit or on main before treating it as yours.
   - Python files under 400 lines, functions under about 60.
   - Never --no-verify. Never push. Never merge your branch into main.
   - Nothing shipped names a task, a decision number or an assistant.
   - No wiki writes: this task makes none.

4. FINISH. Write `.claude/logs/W116.md` (Hardcoded / Likely needed elsewhere; include for the architect
   to file: type the 316 method tables' rows (144 subject files); take the wiki spellings out of the
   repositories, starting with the three listed wiki-override cases; the raw-section scanner matching
   the method name on any receiver; the 31 listed `model_copy(update=)` cases and the 2 hand memberships to
   convert) and `.claude/changes/W116.md` (`bump:` minor; `format:` from comparing one export's keys old and
   new; `renderer:`; where the suite ran and what it skipped; no task, decision or assistant named) in the
   last commit. Report READY in the form `.claude/standards/merge_review.md` gives, with the `any_types`
   package total before (26,901) and after, `health` before and after, the W115 files touched (the
   handoff lists them), and the points left for the maintainer (whole sections read as `Shipped` in the
   generic core tools; the extractor's evaluator typed as a hub's forced change; the facts memo's values;
   `part.py`'s options; the allowed homes this task added, `core/wiki/curves.py` and `core/wiki/row.py`; a
   manifest without `sha256` no longer reads as the text "None"). Update the handoff instead if the
   session ends first.

LEAN. Usage is limited: fewest tool calls, batched scripts, narrow reads, short reports. Formal,
not narrative. Write edit scripts to files (the shell refuses some here-documents).

SCOPE. The brief, with the maintainer's additions the handoff records, is the whole task. A request beyond
it is restated to the maintainer and filed by the architect, not built. No background agent or workflow that
writes without the maintainer's explicit go.
```
