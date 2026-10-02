---
task: W23
bump: minor
format: false
renderer: false
---
- **`wiki-update`** builds the 57 data pages, compares each with the live page
  by parsed value (build label excluded; whole floats and numbers beyond a
  double compared as the wiki writes them), and with `--upload` sends only the
  pages that differ, null-edits only the `Data:` pages that store their Cargo
  tables, purges the articles that show them (followed through modules,
  templates and the templates that query the tables) and parses the system
  articles and a sample of 50 others for `class="error"`, `<BAD NUMBER>` and
  `1 in INF`. Without `--upload` it prints the plan.
- **A page is held, not sent**, when its newest revision is not the logged-in
  account's (the run stops before anything is sent, naming every such page),
  when the live page is on another build, or when it holds a key the build
  lacks. `--skip`, `--take-over` and `--include` take comma-separated titles.
- **`wiki-data` no longer uploads**; it writes the pages under `exported/`.
- **Docs.** `publishing-to-the-wiki.md` lists all 57 data pages; the new
  `tests/test_wiki_data_pages.py` check compares the list with the
  `title="Module:X/data.json"` literals and `len(data_pages.BUILDERS)`.
  `guide.md`, `workflow.md` and the generated `commands.md` give the command.
- **`core/wiki/data_tables.py`** holds the walker the docs test used (which
  tables a data page fills); the walker ignores a store name written after
  `note=`.
- **`Wiki`** gains `revisions`, `embedded_in`, `search_text`, `purge`,
  `rendered`.

**Measured** against the live wiki with the 1.22 build, 2026-10-02: 40 pages
the same, 4 changed, 4 on another build, 8 that would drop a key, 1 last saved
by an editor (`Module:Companion/data.json`). No `wiki-update --upload` was run.

**Wiki writes, each with the maintainer's go:** `Template:TableNotes` (rev
99443), `Template:NPCInfobox/Box` (99444), `Module:ItemBox` (99445),
`Module:Enemy` (99446), and a `{{TableNotes}}` line on 19 articles whose data
has a notes page. Readers purged: 361 (TableNotes), 116 (NPCInfobox), 162
(EnemyInfobox), 2,281 (ItemInfobox), 0 failed. After: the bar on 19 of 19
articles and on 25 of 25 sampled pages of each of item, NPC and enemy; 0
errors, 0 `<BAD NUMBER>`, no leaked braces.

`format: false`: no repository, model or export code changed. `renderer:
false`: no rendered logic text moved.

**Suite.** Run in `wt-W23`, which has no `generated/`: 4,388 passed, 422
skipped (1.02, 1.04c, 1.20a, 1.20d, 1.21, 1.22 builds), 2 failed: the
title-case test on `Template:CompanionTable/price`, which fails on `main` too,
and `test_each_documented_page_fills_the_tables_it_says`, fixed afterwards and
re-run with `test_wiki_data_pages.py`, `test_wiki_update.py` and `test_cli.py`:
41 passed. `ruff check idleonwikibot tests`: clean. `mypy`: 80 errors in 7
files, the count `main` has; none is in a file this task touched.
