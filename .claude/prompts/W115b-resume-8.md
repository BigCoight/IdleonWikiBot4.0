# Dispatch prompt — Task W115 (resume 8)

| | |
| --- | --- |
| **Task** | W115 — Subjects rebuilt on the machinery |
| **Brief** | [`.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md`](../tasks/W115-subjects-rebuilt-on-the-machinery.md) (on main) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**, resuming `task-W115b` in `wt-W115b`, tree clean; handoff `.claude/handoff/W115b.md`, "Resume here (2026-11-02, ninth session)". |

**Why this model.** Opus: what is left is design across the bonus flow:
- The equipment totals move onto the item model and are read by both the resolver and a view.
- `BonusTermRepo` starts building its rows from the game's code, which means extending a code fact to every block a term calls.

Each step needs a shape the maintainer signs off first.

**Why this effort.** High:
- Every change is proven against the 590 repositories' rows (`dump_repos.py` against `repos_head.json`).
- The commit gate refuses list rises from a module split or a duplicated method: read them ahead.

**Why this size.** L: the totals and the first code-built rows take a session. The fact extension and the resolver reading `BonusTermRepo` follow, then step 2a and READY.

## Dispatch (one line, per `.claude/WORKER.md` on main)

```
Do task W115, go. Resume task-W115b in C:\Users\AJZul\Desktop\IdleonWork\wt-W115b: read .claude/handoff/W115b.md there first ("Resume here", ninth session) and the design note .claude/context/drafts-W115/bonus-terms-design.md; ask the maintainer the totals' shape before code; no wiki writes or sandbox pass without the maintainer's go; stash@{0} and stash@{1} stay. Run only the test files a change reaches, in the background.
```
