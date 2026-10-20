# Dispatch prompt — standing update-day worker

| | |
| --- | --- |
| **Task** | The wiki side of one new game build, from the capture to the review |
| **Brief** | The build's checklist: `update-checklist --version <N>`, written to `.claude/context/updates/<N>-checklist.md` |
| **Model** | **Sonnet 5.5** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** for a large build, **S** for a hotfix |
| **Status** | Standing: replace `<N>` and `<PREVIOUS>`, then paste the block. Nothing else is written on the day. |

**Why this model.** Sonnet 5.5: the checklist states every finding with its section, the code nearest a broken fact and the call for each batch; what remains is reading that code and the changed rows, and repairing a reader to match.

**Why this effort.** `high`: a broken fact is repaired against the game's new code, and every page that goes live is diffed against the live page first. A hotfix with a short checklist can run at `medium`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: Update day for build <N> (the build before it is <PREVIOUS>).
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md
        (read it whole first; its "Update day" bullet is the order below)
LAST REVIEW: the newest file in .claude\context\updates\ before <N>.md -- read it
        before anything else: it says what broke, was slow and was missed last time.

1. THE BRIEF IS THE CHECKLIST. Run, in the main checkout (read-only):
         python -m idleonwikibot update-checklist --version <N>
   add `--patch-notes <file>` when the maintainer pasted notes. Every section is a
   piece of work. A section that says NOT RUN is a finding: say why before going on.
   Nothing here starts `update`, an extract or a wiki write by itself: the maintainer
   starts every run.

2. ASK BEFORE WRITING CODE. Group the checklist into the repairs it implies (a model
   reading too few columns, a fact to re-point, a rename, a picture batch) and show the
   maintainer each repair on the real rows or code, with the one you would choose.
   Wait for the answer. A repair beyond the checklist is restated and filed, not built.

3. REPAIR in a worktree branched from `main` (never link into it, never --force):
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-update-<N> ../wt-update-<N> main
   - Read build <N> with `--sections-root C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections`.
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

5. REVIEW, last: write `.claude/context/updates/<N>.md` in two minutes: what broke,
   what was slow, what was missed (a finding the checklist did not show is the most
   valuable line). Commit it with the work. The next update reads it first.

LEAN. The maintainer's usage is limited: fewest tool calls, batched scripts, short
reports. REPORT formally: what was done, not done, measured; no first person.
```

- **CODE THAT LASTS**: read the guide's "Code that lasts" first. Use the core library (subjects, GameTable, shapes, `run_rule`, the wiki client and commands) instead of writing your own; read from the game instead of typing; no one-off scripts for lasting work; every change should make the next build's update faster. Your diff is reviewed at merge for exactly this.
