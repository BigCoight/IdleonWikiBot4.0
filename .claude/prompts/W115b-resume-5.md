# Dispatch prompt — Task W115 (resume 5)

| | |
| --- | --- |
| **Task** | W115 — Subjects rebuilt on the machinery |
| **Brief** | [`.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md`](../tasks/W115-subjects-rebuilt-on-the-machinery.md) (on main) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready**, resuming `task-W115b` in `wt-W115b`, the Bonuses pilot uncommitted in the tree; handoff `.claude/handoff/W115b.md`, "Resume here (2026-10-31, fourth session)". |

**Why this model.** Opus: what is left before the Bonuses commit is a design step. `BonusEntry` has to be made from the face it extends instead of copied field by field, and a stat list's place has to carry its parts so that the wiki's place words move to `views/`. After that comes a merge of main's new `views/` rule into this branch's own `views/`, then the monuments, step 2a and the second stop. None of this is mechanical repetition.

**Why this effort.** High: every step is proven against the 1.24 page (only the Lamp's formula strings and the 36 Jelly curves may differ from main), and the commit hook's lists only fall. Two rounds of guard refusals this session came from reading too little before editing.

**Why this size.** L: the copied-fields redesign and the merge are one session's work; steps 3 to 5 follow.

## Dispatch (one line, per `.claude/WORKER.md` on main)

```
Do task W115, go. Resume task-W115b in C:\Users\AJZul\Desktop\IdleonWork\wt-W115b: read .claude/handoff/W115b.md there first ("Resume here", fourth session); the Bonuses pilot is uncommitted in that tree, keep it; stash@{0} and stash@{1} stay. Run only the test files the handoff names, in the background.
```
