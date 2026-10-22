# Dispatch prompt — update day for 1.24

| | |
| --- | --- |
| **Task** | The wiki side of build 1.24 (Halloween event), from the checklist to the review |
| **Brief** | `.claude/context/updates/1.24-checklist.md` (written 2026-10-22) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** Start it in a fresh session. |

**Why this model.** Opus, not the standing Sonnet: the checklist's breaks are code traces, not readers to re-point: `Companions(149)` unbound refuses `StatBonusRepo` (742 rows to 0) and 22 data pages with it; three facts break on the new code (`event_box_drop`, `jelly_rules`, `tiny_cog_roll`); the build has no `_server_vars` (captured by `sweep`, not `update`), refusing six pages.

**Why this effort.** `high`: the bonus lists, items and sources all ride on these repairs, and every send is diffed against live under the new server-load rules. L: repairs, then batched sends with a go each, then the changelog.

**Known before you start** (from the checklist): the build was captured by `sweep`, so these were never written and must be before their sections run: `wiki-pictures --version 1.24`, `sprites --version 1.24`, the images export, the server snapshot (`_server_vars`), `generated/exported/1.24/changelog.md` (section 8, patch notes; the notes are in `archive/6a2fb3bbae93/1.24-patch-notes.md`). The event shop needs the Halloween 2026 edition (`EventShop: upgrade 40: a sale in an edition the table does not name`). Leaderboards' `board_name` goes to none on every history row: a lost field, not a game change. Four page moves (Falloween → Halloween; Real Civil Engineer Helmet → Engineer Helmet). Mind the guide's "Go easy on the wiki's server": small batches, widely used pages saved once.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: Update day for build 1.24 (the build before it is 1.23 (the wiki is on 1.23; 1.23a and 1.23b are captured hotfixes)).
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md
        (read it whole first; its "Update day" bullet is the order below)
LAST REVIEW: the newest file in .claude\context\updates\ before 1.24.md -- read it
        before anything else: it says what broke, was slow and was missed last time.

1. THE BRIEF IS THE CHECKLIST. Run, in the main checkout (read-only):
         python -m idleonwikibot update-checklist --version 1.24
   add `--patch-notes <file>` when the maintainer pasted notes. Every section is a
   piece of work. A section that says NOT RUN is a finding: say why before going on.
   Nothing here starts `update`, an extract or a wiki write by itself: the maintainer
   starts every run.

2. ASK BEFORE WRITING CODE. Group the checklist into the repairs it implies (a model
   reading too few columns, a fact to re-point, a rename, a picture batch) and show the
   maintainer each repair on the real rows or code, with the one you would choose.
   Wait for the answer. A repair beyond the checklist is restated and filed, not built.

3. REPAIR in a worktree branched from `main` (never link into it, never --force):
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-update-1.24 ../wt-update-1.24 main
   - Read build 1.24 with `--sections-root C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections`.
   - A fact is a shape (docs/adding-a-data-type.md); a new field is optional so the
     older build still loads.
   - Run only the tests of the files you changed, plus `ruff` and `mypy` on them.
     Never the whole suite.
   - Commit each green piece. Merge `main` into your branch when it moves. Never
     merge your branch into `main`, never push, never edit RELEASES.md.

4. PUBLISH in batches, each with the maintainer's go, in this order:
   a. pictures: one `wiki-files` call (the checklist prints it), shown first;
   b. data pages: `wiki-update --changed-only` (dry), show the printed diff of every
      page, ask, then `--upload`; chain the batches with `&&` so the first failure stops
      the rest;
   c. page moves for renamed rows, one go each;
   d. articles last, one-off edits built on the live page and revision-guarded.
   e. the changelog, last, after every fix is merged and facts regenerated:
      `wiki-changes <old> <new> --rebuild` (re-derived; the at-the-time comparison is
      refused for publishing). Clear every `HELD` repository (checklist 3c) and answer every
      `UNDECIDED` field first, or say why not. Then `wiki-upload --tree changes` dry, show
      the diff, ask, then `--upload`: `Module:Changelog/<new>/data.json`, then
      `Changelog/<new>` (one module call).
   Before each go, give a short change list a person can read: page, what changes,
   how many rows, any FLAG. After a batch, purge what transcludes the change and
   report counts (readers checked, errors found).
   Nothing on the wiki names Claude, a task or a decision. Numbers go through
   {{Numdisplay}} and {{Chancedisplay}}; no render may show <BAD NUMBER> or 1 in INF.

5. REVIEW, last: write `.claude/context/updates/1.24.md` in two minutes: what broke,
   what was slow, what was missed (a finding the checklist did not show is the most
   valuable line). Commit it with the work. The next update reads it first.

LEAN. The maintainer's usage is limited: fewest tool calls, batched scripts, short
reports. REPORT formally: what was done, not done, measured; no first person.
```

- **CODE THAT LASTS**: read the guide's "Code that lasts" first. Use the core library (subjects, GameTable, shapes, `run_rule`, the wiki client and commands) instead of writing your own; read from the game instead of typing; no one-off scripts for lasting work; every change should make the next build's update faster. Your diff is reviewed at merge for exactly this.
