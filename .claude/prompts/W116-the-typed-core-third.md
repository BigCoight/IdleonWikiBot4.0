# Dispatch prompt — Task W116, third session

| | |
| --- | --- |
| **Task** | W116 — The typed core (third session) |
| **Brief** | [`.claude/tasks/W116-the-typed-core.md`](../tasks/W116-the-typed-core.md) |
| **Handoff** | [`.claude/handoff/W116.md`](../handoff/W116.md) on `task-W116` |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**: continue on `task-W116` in `wt-W116`; the tree holds uncommitted, tested work to commit first. |

**Why this model.** Opus: what is left is the design half. The `_maps` and server-history payloads need models
of the extractor's and the server's own formats; the labelling generator must write declared sections and
still recognise its own output; pieces 4 to 6 choose types (`GameValue` through the evaluator, generic
`Subject`/`Table`/`Shown`, fact records) that fit hundreds of importers without changing output. The
remaining section conversions are mechanical once the patterns in the handoff are followed, but they are
interleaved with those choices.

**Why this effort.** `high`: about 130 raw reads in roughly 70 files, a generator and its round trip, three
typing pieces, each proven by touched tests, falling lists and byte-identical `output-compare --facts`. L:
about eight folder commits plus three pieces; likely more than one session again.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W116 — The typed core, third session, on its branch
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W116-the-typed-core.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\handoff\W116.md
RULINGS: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\context\decisions\typed_core.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. Work in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W116,
   branch `task-W116` (`git branch --show-current` must say so). Merge `main` into it first if
   `main` has moved. Never create another worktree, never link into or out of it, never remove
   it, never `--force`. Do not touch `wt-sources` or `wt-W115`.
   The tree holds uncommitted work (world_7, talents, cards, enemies, events, general, items, the
   forge, the column mappings, the `model_validate` ban). `git status` shows it; do not discard it.

1. READ the handoff whole, then the rulings, then the brief. The handoff's "Rulings of the second
   session" are the maintainer's and are made: copy them into the rulings file in your first commit.
   Do not reopen them. Ask only what the code cannot answer, showing each option on real rows and
   saying which you would choose.

2. ORDER, each piece committed when green:
   a. Commit the tree's work: run the touched tests of each folder once (background), then one
      commit per folder (world_7, talents, cards, enemies, events, general, items), then the column
      mappings and the ban. Each commit holds only its folder's changes, the other folders set aside,
      and the four lists (`tests/any_type_cases.toml`, `tests/shortcut_cases.toml`,
      `tests/banned_pattern_cases.toml`, `idleonwikibot/core/tools/checks/ratchets.toml`) lowered to
      what that tree measures; run `python -m idleonwikibot library` when the library changes.
   b. The labelling generator (`core/tools/labelling/builds.py`, `existing._generated_key`) writes
      declared sections and `add_rows`, and recognises them; `test_labelling_existing` passes.
   c. The sections left, one commit per folder, until `scan_raw_sections()` finds none outside the
      extractor and the rule layer: npcs and `general/maps/map_layout_repo.py` (models for the
      `_maps` payload), plumbing (models for the server `HISTORY`/`TOURNAMENT` payloads, the game
      lists, fonts, text readouts, assets), account, the harp notes and gaming import, `repos/_core`,
      then `core/`.
   d. Piece 4 (rules), piece 5 (subjects: change W115's files only where a hub's new type forces
      it, and list them at READY), piece 6 (facts, part, diff/data, archived_version).
   e. `output-compare task-W116 --facts`: every data page and export identical. A difference is
      fixed, never explained away.

3. RULES that bite here:
   - A game row reaches its model through `from_row`/`from_entry` or a declared section, its
     positions declared on the model (`column`, `held`); a value for a typed field from a parallel
     list goes through the model's own types (`number_of`, `whole_of`, `flag_of`, `numbers_of`,
     `wholes_of`). `model_validate` outside the model layer is banned; never get around a type error
     with a dict.
   - Before choosing a plain-value type, read the section's leaf types across every build in the
     main checkout's `generated/sections`; text is `Texts`, mixed text and numbers `PlainRows`.
   - A comprehension in a `build` that also runs a rule counts as a hand-run rule; keep it in a helper.
   - The commit hook checks every staged file against tests/any_type_cases.toml, tests included; a
     new file holds no Any. No row is added to any exception list without the maintainer's go;
     counts are only lowered, to what is measured.
   - getattr only in facts/; cast is banned (one listed case in combined.py); reads by a name held
     in data go through models/_core/field_reads.py.
   - Run only the test files a change touches, in the background; never the whole suite; never wait
     on tests except the last run before READY.
   - Python files under 400 lines, functions under about 60.
   - Never --no-verify. Never push. Never merge your branch into main.
   - Nothing shipped names a task, a decision number or an assistant.
   - No wiki writes: this task makes none.

4. FINISH. Write `.claude/logs/W116.md` (Hardcoded / Likely needed elsewhere) and
   `.claude/changes/W116.md` (`bump:` minor; `format:` from comparing one export's keys old and
   new; `renderer:`; where the suite ran and what it skipped; no task, decision or assistant named)
   in the last commit. Report READY in the form `.claude/standards/merge_review.md` gives, with the
   `any_types` package total before (26,901) and after, and `health` before and after. Update the
   handoff instead if the session ends first.

LEAN. Usage is limited: fewest tool calls, batched scripts, narrow reads, short reports. Formal,
not narrative.

SCOPE. The brief is the whole task. A request beyond it is restated to the maintainer and filed by
the architect, not built. No background agent or workflow that writes without the maintainer's
explicit go.
```
