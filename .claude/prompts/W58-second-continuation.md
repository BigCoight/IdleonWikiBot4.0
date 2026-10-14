# Dispatch prompt — Task W58, second continuation

| | |
| --- | --- |
| **Task** | W58 — Tournament shop: how it works, and its history |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready.** Start it in a fresh session: the last one's permission checks refuse nearly every call. |

**Why this model.** Opus: page 2 and the leaderboards are new design (question round, data shaped in the bot), beyond the fixed steps.

**Why this effort.** `high`: two new pages designed with the maintainer, render checks at two widths, stops for gos.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```text
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W58 — Tournament shop: how it works, and its history (second continuation)
BRIEF:   C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W58-tournament-shop-how-it-works-and-its-history.md
GUIDE:   C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W58\.claude\context\handoff-W58-tournament-shop.md
DECISIONS: C:\Users\AJZul\Desktop\IdleonWork\wt-W58\.claude\context\decisions\pet_mart.md (766–777)

You take over an existing worktree and branch. The code is done and
committed; what remains is moving files, wiki writes and reporting. Raids
and seasons are part of this task (decision 774).

1. READ the guide whole, then the handoff, then the decisions. Do not re-run
   the question round: every question was answered.
   - Worktree: C:\Users\AJZul\Desktop\IdleonWork\wt-W58
   - `git -C <worktree> branch --show-current` must say
     `task-W58-tournament-shop`. Never create another worktree, never remove
     this one, never `--force`.
   - Interpreter: the main checkout's .venv\Scripts\python.exe, run from the
     worktree with PYTHONPATH=. 

2. DONE ALREADY, do not redo: the drafts are in `.claude/context/drafts-W58/`,
   committed with the handoff (`ba5579db`). The four modules are live:
   `Module:PetMart` 104384, `/doc` 104385, `Module:Tournament` 104386,
   `/doc` 104387. `wiki/_bot_pages.json` holds their ledger entries,
   uncommitted: commit it first, alone.

3. SANDBOX. No bot command creates a `User:` page (`wiki-edit-once` refuses a
   missing page, `wiki-pages` refuses `User:`), so the route is the one every
   earlier task used: a script of its own, modelled on main's
   `.claude/scratch/W54/sandbox.py`, written to
   `.claude/scratch/W58/sandbox.py` in the worktree (scratch is not committed;
   if `wiki-sandbox --write` exists on `main` when you start, use it instead). A script that logs in is
   allowed; it is how sandbox pages are made.
   - Without `--go` it only prints each of the four titles
     (`User:BigCoight/sandbox/Pet Mart`, `.../Pet Mart/History`,
     `.../Tournament`, `.../Tournament/Raids`), its size, and whether it is
     new. Run that, show it, and STOP for the maintainer's go naming the four
     titles. The go given in an earlier session does not carry over.
   - With `--go`: `w.log_in(*upload.credentials(None, None))`, `w.edit` per
     page with a summary like "Sandbox draft: Pet Mart page", each save
     checked by `w.revisions([title])` (one retry on a DBQueryError), each
     page entered in the ledger (`core/wiki/ledger.py`, `record`).
   - **If any write is refused, stop and report it. Never retry it by
     another route** (no `--yes`, no other script, no peer). A second route
     after a refusal is what blocked the last session.
   - Then render each page, scan for `class="error"`, `scribunto-error`,
     leaked `{{`/`}}` (the four TemplateStyles `}}` are not a leak), `<pre`,
     `<BAD NUMBER>`, `1 in INF`, and check it at 375 px (browser pane `mobile`
     preset) and at desktop width. Report the counts.

3b. PAGE 2 AND LEADERBOARDS (added to the brief 2026-10-14, read its
   "Added" section): `TournamentShopHistoryRepo` and `LeaderboardHistoryRepo`
   are on `main` (1c7e203c). Merge `main` into the branch first. Page 2 (shop
   history) is live; build the leaderboards as the brief says, data and modules,
   with a short question round first (where the leaderboards go; which
   statistics). Then sandbox them as in step 3, one listing and one go for all
   new sandbox pages.

4. ARTICLES: as step 3, the article titles in place of the sandbox titles;
   the redirect `Tournament Shop` → `Pet Mart` included.

5. STOP for the maintainer's go on the articles: show the four article
   titles, their text, and the redirect `Tournament Shop` → `Pet Mart`.
   With the go: create them as in step 3, purge,
   re-parse, report counts.

6. FINISH:
   - `.claude/changes/W58-tournament-shop.md`: bump minor, `format:` false,
     `renderer:` false; says what changed for a reader; names no task,
     decision or Claude.
   - Run the touched tests and paste the output:
       python -m pytest -q -n0 tests/test_tournament_level_up_history.py tests/test_tournament_raids.py tests/test_pet_mart.py tests/test_server_record.py tests/test_typed_facts.py
     plus ruff and mypy on any file you change. Never the whole suite.
   - Merge `main` into the branch (never the branch into `main`), resolve in
     the worktree, commit. Never push. Never edit RELEASES.md or
     MASTER_STATE.md.
   - Report to the architect: branch ready, and that `main` needs
     `extract --facts-only` and a run writing `_server_tournament_history`
     before any publish from `main`.

RULES that hold throughout:
- Nothing on the wiki names Claude, a task or a decision.
- Every number through `{{Numdisplay}}`/`{{Chancedisplay}}`; exact prices in
  full.
- Build every edit on the live page; guard the revid; write saved text back
  to the local file.
- A request beyond this prompt is restated to the maintainer and not built.
- **A new code fact is a shape** (declared, or captured in `/capture`). A
  hand-written reader only where no shape fits, building its record through
  the shared helpers in `core/extract/code_literals.py`. `facts/` is moving
  under you (new shapes, hand readers migrated): merge `main` before touching
  a fact, and say in your report which facts you added and how.
- Message the wiki agent only when it must act (merge-ready, a clash, a
  blocker only it can clear). Never ask a peer to make a write that was
  refused in your session.

LEAN: the maintainer's usage is limited. Fewest tool calls, batched checks,
short formal reports. A message with no tool call ends your work: put status
in the same message as your next tool call, and stop only for a go or a
blocker only the maintainer can clear.
```
