# Decisions log

**An index. The decisions live in `decisions/`.**

Split by subject 2026-08-25, because every worker was reading all 72 decisions —
12,000 tokens — to find the handful that governed its task.

| File | Read it for |
| --- | --- |
| [`decisions/foundations.md`](decisions/foundations.md) | **always** — the pillars, the layout, how work runs |
| [`decisions/archive.md`](decisions/archive.md) | the archive, the store, the blobs, the paks |
| [`decisions/app.md`](decisions/app.md) | the changelog and the local app |
| [`decisions/logic.md`](decisions/logic.md) | deciphering and simplifying the logic |
| [`decisions/port.md`](decisions/port.md) | the 3.0 port gap |
| [`decisions/identification.md`](decisions/identification.md) | naming what the game does not name |

**Always read `decisions/foundations.md`.** Your dispatch prompt names the others
your task needs.

## Two properties that are deliberate

**Numbers are global across the files.** Decision 50 is decision 50 wherever it
lives, so nothing renumbers when a decision moves and nothing collides when two
files grow at once. **Two workers did both claim number 46 once**; that is what
the global numbering prevents.

**The split is by subject, not by task**, so a decision has one obvious home. The
drift this replaced had decision 50, about the archive, filed under logic
simplification.

## Adding a decision

Take the next unused number — check every file:

```bash
grep -rhoE '^\*\*[0-9]+\.' .claude/context/decisions/*.md
```

Append it to the file whose **subject** it belongs to, not whichever you happen
to have open. **A decision filed by convenience is a decision nobody finds.**

If another worker is running at the same time, report the decision in your final
message and let the architect assign the number.

## What a decision looks like

Decision 108 governs the form, and it was applied to every file in this directory
on 2026-08-29:

- **The rule, the why, and the measurement that proved it.** Nothing else.
- **Build instructions belong in the code.** Decision 52 kept a paragraph of them
  for eleven days after they were done.
- **A superseded decision collapses into the rule that replaced it**, keeping only
  what still binds. Where a position moved more than once the chain is shown,
  because the *movement* is the lesson — see the frame boundaries in
  `identification.md`, which moved three times and was measured wrong twice.
- **What was tried and failed is kept.** It is what stops it being tried again.
- **The reasoning stays.** It is what stops a question being reopened.
