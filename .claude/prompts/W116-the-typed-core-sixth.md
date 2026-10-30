# Dispatch prompt — Task W116, sixth session

| | |
| --- | --- |
| **Task** | W116 — The typed core (sixth session) |
| **Brief** | [`.claude/tasks/W116-the-typed-core.md`](../tasks/W116-the-typed-core.md) |
| **Handoff** | [`.claude/handoff/W116.md`](../handoff/W116.md) on `task-W116` |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready**: continue on `task-W116` in `wt-W116`; the tree is clean, everything is committed. |

**Why this model.** Opus: the archived artefacts' typed readers are a design over old captures whose
manifests and exports differ by build (which fields are optional is read from the archive, not guessed),
and `core/diff/data.py` types the changelog's comparison of exports, read by the wiki side. Both must keep
every page and export identical.

**Why this effort.** `high`: two hubs left with real design, then the closing proof and the READY report
(`any_types` and `health` before and after, the W115 files listed). M: piece 5 and half of piece 6 are
done; what is left is two files and their callers, the log, the change note and READY.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W116 — The typed core, sixth session, on its branch
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W116-the-typed-core.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\handoff\W116.md
RULINGS: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\context\decisions\typed_core.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. Work in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W116,
   branch `task-W116` (`git branch --show-current` must say so). Merge `main` into it first if
   `main` has moved. Never create another worktree, never link into or out of it, never remove
   it, never `--force`. Do not touch `wt-sources` or `wt-W115`. The tree is clean. Tools run from
   the main checkout's venv: ..\IdleonWikiBot4.0\.venv\Scripts\python.exe -m (ruff, mypy, pytest).

1. READ the handoff whole (its "Fifth session", "Left" and "Know before you start" sections are the
   state and the plan), then the rulings (the maintainer's; do not reopen them: the last two settle
   method tables and archived artefacts), then the brief. Ask only what the code cannot answer, showing
   each option on real rows and saying which you would choose. Keep going until you are blocked, out of
   context, or done.

2. ORDER, each piece committed when green:
   a. Check `test_derivation_is_a_pure_function` at the parent commit (handoff, "Know before you start").
   b. Archived artefacts as typed models (ruling "Archived artefacts"): `ArchivedVersion` gets one typed
      reader per artefact (the manifest's sections as `ManifestSections`, a field optional only where an
      archived capture lacks it, read from `archive/` across every build; the rules as rule records; the
      assets manifest as asset records; the data export by repository name), its ~15 callers read
      fields, and `read` no longer returns `Any`. No narrowing (`mapped`, `listed`, `records`) outside
      the homes in `shortcuts.RAW_HOMES`, and no home added.
   c. `core/diff/data.py`: typed, its callers changed only where its new types force it.
   d. The two `Any`s the handoff leaves (the facts memo's values, `part.py`'s `**options`): do not work
      around them; name them at READY for the maintainer.
   e. `output-compare task-W116 --facts` from the main checkout (no `--scratch`, or a short one): every
      data page and export identical. A difference is fixed, never explained away.

3. RULES that bite here:
   - A game row reaches its model through `from_row`/`from_entry`/`from_record` or a declared section; a
     value for a typed field from a parallel list goes through the converter of that field's own type. A
     rule's result reaches a typed field through `real` or `whole`. Never get around a type error with a
     dict.
   - What counts as Any under the hook: `Callable[..., X]` (use a Protocol), `isinstance(x, A | B)`
     (write the tuple), `float ** float` (`math.pow`), a lambda's parameters, `ast.literal_eval`,
     `typing.get_args`, `vars()`. A new file holds no Any. Do not dodge a pattern by renaming.
   - Every commit lowers, to what is measured, never raising: tests/shortcut_cases.toml,
     tests/banned_pattern_cases.toml, tests/any_type_cases.toml (package files and test files measured
     in separate mypy runs), the `any:<layer>` rows and `subject_shortcuts` of
     core/tools/checks/ratchets.toml, a loose tests/test_file_sizes.py or tests/subject_shape_cases.toml
     row; then `python -m idleonwikibot library`. No row is added to any exception list, and no home to
     any check, without the maintainer's go. The dead-function guard refuses a library piece committed
     before its first user.
   - A commit that stashes the rest of the tree starts from an empty index (`git reset`); after a
     refused commit check `git stash list` before the next.
   - getattr only in facts/; cast is banned (one listed case in combined.py); reads by a name held in
     data go through models/_core/field_reads.py.
   - Run only the test files a change touches, in the background, in parallel (`-n`); never the whole
     suite; never wait on tests except the last run before READY. Check a new failure at the parent
     commit before treating it as yours.
   - Python files under 400 lines, functions under about 60.
   - Never --no-verify. Never push. Never merge your branch into main.
   - Nothing shipped names a task, a decision number or an assistant.
   - No wiki writes: this task makes none.

4. FINISH. Write `.claude/logs/W116.md` (Hardcoded / Likely needed elsewhere; include for the architect
   to file: type the 316 method tables' rows (144 subject files); take the wiki spellings out of the
   repositories, starting with the three listed wiki-override cases; the raw-section scanner matching
   the method name on any receiver; the labelling generator's loop presets still writing
   `self.section()`) and `.claude/changes/W116.md` (`bump:` minor; `format:` from comparing one export's
   keys old and new; `renderer:`; where the suite ran and what it skipped; no task, decision or
   assistant named) in the last commit. Report READY in the form `.claude/standards/merge_review.md`
   gives, with the `any_types` package total before (26,901) and after, `health` before and after, the
   W115 files touched (the handoff lists piece 5's seven subjects), and the points left for the
   maintainer (whole sections read as `Shipped` in the generic core tools; the extractor's evaluator
   typed as a hub's forced change; the facts memo's values; `part.py`'s options; the allowed homes this
   task added, `core/wiki/curves.py` and `core/wiki/row.py`). Update the handoff instead if the session
   ends first.

LEAN. Usage is limited: fewest tool calls, batched scripts, narrow reads, short reports. Formal,
not narrative.

SCOPE. The brief is the whole task. A request beyond it is restated to the maintainer and filed by
the architect, not built. No background agent or workflow that writes without the maintainer's
explicit go.
```
