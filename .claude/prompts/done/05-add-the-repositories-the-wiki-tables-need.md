# Dispatch prompt — Task 5

| | |
| --- | --- |
| **Task** | 5 — Add the repositories the wiki's hand-written tables need |
| **Brief** | [`.claude/tasks/05-add-the-repositories-the-wiki-tables-need.md`](../tasks/05-add-the-repositories-the-wiki-tables-need.md) |
| **Model** | **Opus** |
| **Effort** | **`medium`** — `/effort medium` |
| **Size** | **L** |
| **Status** | **Done 2026-09-28**, awaiting merge. Run as three parallel parts in one worktree, `wt-05` on `task-05-add-the-repositories-the-wiki-tables-need`; the architect integrated, ran the full checks and committed. |

**Why this model.** The names are settled, but each list still has to be read against the bundle: which entry of a composite list, which positions are filler, where a defect claim holds. A wrong column binding reads well and publishes a wrong value.

**Why this effort.** `medium`: the evidence and the columns are already written in the mapping, so the work is mostly binding and testing them. **Size L**: 32 repositories and 9 changes. It runs as three parts because they share no file and each loads only its own area.

**Why no question round.** The maintainer approved the mapping's names on 2026-09-28 ("your names should be fine"). Anything the data contradicts is reported, not asked mid-part.

Each part's prompt is the block below with `<PART>`, `<NEW>` and `<OWNED>` filled from the brief's table.

---

```
You are a worker on IdleonWikiBot 4.0, Task 5 part <PART>, in the worktree
C:\Users\AJZul\Desktop\IdleonWork\wt-05 (branch task-05-add-the-repositories-the-wiki-tables-need).
Two other parts work in the same worktree at the same time on other files.

BRIEF: .claude/tasks/05-add-the-repositories-the-wiki-tables-need.md
MAPPING: .claude/context/state/wiki-table-sources.md (summary tables, and the
appendix block for each need: list, evidence row, row counts, columns, unlabelled
positions).
GUIDE: docs/adding-a-data-type.md, .claude/standards/coding_style.md.

YOUR REPOSITORIES: <NEW>
YOUR EXISTING FILES: <OWNED>

RULES
- Write only: new files for your repositories (model under idleonwikibot/models/<area>/,
  repository under idleonwikibot/repos/<area>/, one test file
  tests/test_task05_part_<part>.py), and the existing files listed as yours.
  Edit nothing else. No git commands; the architect commits.
- Python: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.venv\Scripts\python.exe,
  run from the worktree root (imports resolve to the worktree).
- Plain sections: `python -m idleonwikibot new-repo <Model> --section <Name>
  --area <area> --category <cat>` writes a first draft; move its test into your
  test file. Composite lists (`Research[n]`, `NinjaInfo[n]`, `Spelunky[n]`,
  `RANDOlist[n]`, `RandoListo2[n]`) are written by hand like
  idleonwikibot/repos/world7/button_task_repo.py.
- Names: the mapping's repository, model and field names. A position the mapping
  lists as unlabelled keeps a neutral name (`x1`, ...), and its question goes in
  your report in game terms: section, position, three sample values, what the
  bundle does with it.
- Before changing an existing repository for a defect the mapping reports,
  confirm it from the data and the bundle (unpacked 1.22 bundle:
  C:\Users\AJZul\AppData\Local\Temp\claude\C--Users-AJZul-Desktop-IdleonWork-IdleonWikiBot4-0\41757f7e-2313-4a20-8adf-c2e987bc376c\scratchpad\N_1.22.js).
  A test that expects the old behaviour changes deliberately; say what the new
  expectation is.
- Sections exist for 1.22, 1.20d, 1.20a under generated/sections/. A list absent
  from an older build is handled the way existing repositories handle it.

TESTS, in your file: per repository, the row count on 1.22 (the mapping's game
count) and the mapping's evidence row read back through the model. Run your file,
then these, which load every repository on older builds:
  tests/test_export.py tests/test_display_names.py tests/test_number_templates.py
  tests/test_port_coverage.py tests/test_changelog_hiding.py
  tests/test_unread_sections.py tests/test_app_crossref.py
(with -p no:cacheprovider). Then ruff check and mypy on your files. A failure in
one of those caused by another part's file is not yours: name it in the report.

REPORT (final message), formal, no first person, no account of how things were
found: each repository and change with its row count on 1.22; the test and
lint results pasted; the unlabelled positions as developer questions in game
terms; any mapping claim the data contradicted; files written.
```
