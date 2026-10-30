# Dispatch prompt — Task W116, fourth session

| | |
| --- | --- |
| **Task** | W116 — The typed core (fourth session) |
| **Brief** | [`.claude/tasks/W116-the-typed-core.md`](../tasks/W116-the-typed-core.md) |
| **Handoff** | [`.claude/handoff/W116.md`](../handoff/W116.md) on `task-W116` |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**: continue on `task-W116` in `wt-W116`; the tree is clean, everything is committed. |

**Why this model.** Opus: the sections left are no longer the mechanical pattern. The server payloads need a
typed raid day that four shared helpers (`Raids`, `add_loot`, `add_lineup`, `add_offers`) take in place of
`dict[str, Any]`; the NPC dialogue definitions need models of a PascalCase payload read through several
`Any` helpers; `repos/_core` and `core/` are hubs other code reads. Pieces 4 to 6 then choose types
(`GameValue` through the evaluator, generic `Subject`/`Table`/`Shown`, fact records) that fit hundreds of
importers without changing output.

**Why this effort.** `high`: 69 raw reads in 43 files, with the server plan written in the handoff but its
helpers still to design, then three typing pieces, each proven by touched tests, falling lists and
byte-identical `output-compare --facts`. L: about six folder commits plus three pieces; likely more than one
session again.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W116 — The typed core, fourth session, on its branch
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W116-the-typed-core.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\handoff\W116.md
RULINGS: C:\Users\AJZul\Desktop\IdleonWork\wt-W116\.claude\context\decisions\typed_core.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. Work in the existing worktree C:\Users\AJZul\Desktop\IdleonWork\wt-W116,
   branch `task-W116` (`git branch --show-current` must say so). Merge `main` into it first if
   `main` has moved. Never create another worktree, never link into or out of it, never remove
   it, never `--force`. Do not touch `wt-sources` or `wt-W115`. The tree is clean.

1. READ the handoff whole (its "Third session" and "Left" sections are the state and the plan), then
   the rulings (the maintainer's; do not reopen them), then the brief. Ask only what the code cannot
   answer, showing each option on real rows and saying which you would choose.

2. ORDER, each piece committed when green:
   a. The sections left, one commit per folder, until `scan_raw_sections()` finds none outside the
      extractor and the rule layer: `plumbing/server` (the handoff's plan: a `Section` with `entry=` for
      each list inside a payload, `Value(ServerReading, ...)` for a single reading, a typed raid day for
      the shared helpers, a leaderboard place read by `from_row`), the other plumbing files (assets, text
      readouts, fonts, display names, game lists), the NPC dialogue definitions, `gaming_import_repo` and
      `harp_note_repo`, `repos/_core`, then `core/`.
   b. Piece 4 (rules), piece 5 (subjects: change W115's files only where a hub's new type forces it, and
      list them at READY), piece 6 (facts, part, diff/data, archived_version, `core/store/limited_specials`
      and `limited_specials_history_repo` with it).
   c. `output-compare task-W116 --facts`: every data page and export identical. A difference is fixed,
      never explained away.

3. RULES that bite here:
   - A game row reaches its model through `from_row`/`from_entry` or a declared section, its positions
     declared on the model (`column`, `held`); a value for a typed field from a parallel list goes through
     the converter of that field's own type (`number_of`, `whole_of`, `flag_of`, `numbers_of`, `wholes_of`;
     `number_or_none`, `whole_or_none`, `maybe_number_of` where the field allows nothing).
     `test_converters_fit_their_fields` checks each. `model_validate` outside the model layer is banned;
     never get around a type error with a dict.
   - Before choosing a type, read the section's leaf types and keys across every build in the main
     checkout's `generated/sections`; text is `Texts`, mixed text and numbers `PlainRows`, names
     `GameTexts`. A payload model declares every key the extractor writes (`extra="forbid"` holds), with a
     default only where the old read had one; test cuts carry trimmed payloads.
   - Game text is spaced by the model layer (`DisplayText`, `GameTexts`), never by hand in a repository;
     no repository or model loads an `overrides/wiki/` file. Both are listed shortcut layers whose counts
     only fall.
   - A comprehension in a `build` that also runs a rule counts as a hand-run rule; keep it in a helper.
   - The commit hook checks every staged file against tests/any_type_cases.toml, tests included; a new
     file holds no Any (`ast.literal_eval`, `typing.get_args`, `vars()` are Any: read through
     `models/_core/field_reads.py` or `ast.unparse`). The dead-function guard refuses a library piece
     committed before its first user. No row is added to any exception list without the maintainer's go;
     counts are only lowered, to what is measured.
   - A per-folder commit stashes the rest of the tree: start each from an empty index (`git reset`), and
     after a refused commit check `git stash list` before the next.
   - getattr only in facts/; cast is banned (one listed case in combined.py); reads by a name held in data
     go through models/_core/field_reads.py.
   - Run only the test files a change touches, in the background, in parallel (`-n`); never the whole
     suite; never wait on tests except the last run before READY. The known failures are in the handoff.
   - Python files under 400 lines, functions under about 60.
   - Never --no-verify. Never push. Never merge your branch into main.
   - Nothing shipped names a task, a decision number or an assistant.
   - No wiki writes: this task makes none.

4. FINISH. Write `.claude/logs/W116.md` (Hardcoded / Likely needed elsewhere; include for the architect
   to file: take the wiki spellings out of the repositories, starting with the three listed wiki-override
   cases) and `.claude/changes/W116.md` (`bump:` minor; `format:` from comparing one export's keys old
   and new; `renderer:`; where the suite ran and what it skipped; no task, decision or assistant named)
   in the last commit. Report READY in the form `.claude/standards/merge_review.md` gives, with the
   `any_types` package total before (26,901) and after, and `health` before and after. Update the
   handoff instead if the session ends first.

LEAN. Usage is limited: fewest tool calls, batched scripts, narrow reads, short reports. Formal,
not narrative.

SCOPE. The brief is the whole task. A request beyond it is restated to the maintainer and filed by
the architect, not built. No background agent or workflow that writes without the maintainer's
explicit go.
```
