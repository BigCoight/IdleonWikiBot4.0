# Dispatch prompt — Task W115 (resume 6)

| | |
| --- | --- |
| **Task** | W115 — Subjects rebuilt on the machinery |
| **Brief** | [`.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md`](../tasks/W115-subjects-rebuilt-on-the-machinery.md) (on main) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**, resuming `task-W115b` in `wt-W115b` at `b3864d60d`, tree clean; handoff `.claude/handoff/W115b.md`, "Resume here (2026-10-31, fifth session)". |

**Why this model.** Opus: what is left is design. The picture index moves out of the machinery into `views/`, which may import nothing from `core/wiki`, yet today it reads the wiki through `core/wiki/client.py`. The Bonuses get a joining view (`BonusEntryRepo` + `BonusRows` + pictures, declared), a typed `Shown[S]` in `core/wiki/row.py` that every page's rows inherit, and row models for groups and places. After that come the Caverns' monuments and their leftovers.

**Why this effort.** High: each step is proven against the 1.24 scratch page (it must stay identical), and the guards on `views/` and `core/wiki` refuse what they count. This session lost rounds to refusals it could have read ahead (the views shortcut scan, the ratchets, the subject shortcut counts).

**Why this size.** L: the picture move and the joining view take a session; the monuments and the Caverns leftovers follow.

## Dispatch (one line, per `.claude/WORKER.md` on main)

```
Do task W115, go. Resume task-W115b in C:\Users\AJZul\Desktop\IdleonWork\wt-W115b: read .claude/handoff/W115b.md there first ("Resume here", fifth session) and the review .claude/review/bonuses-and-caverns-review.md in the main checkout; stash@{0} and stash@{1} stay. Run only the test files the handoff names, in the background.
```
