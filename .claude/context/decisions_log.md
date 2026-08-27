# Decisions log

Split by subject on 2026-08-25, because every worker was reading all 72
decisions -- 12,000 tokens -- to find the handful that governed its task.

**Numbers are global across these files.** Decision 50 is decision 50 wherever it
lives, so nothing renumbers when a decision moves and nothing collides when two
files grow at once. Two workers did both claim number 46 once; that is what the
global numbering prevents.

| File | Decisions | Read it for |
| --- | --- | --- |
| [`decisions/foundations.md`](decisions/foundations.md) | 1–138 (45) | Foundations |
| [`decisions/archive.md`](decisions/archive.md) | 25–126 (34) | The archive, the store and the blobs |
| [`decisions/app.md`](decisions/app.md) | 31–167 (14) | The changelog and the local app |
| [`decisions/logic.md`](decisions/logic.md) | 38–164 (22) | Deciphering and simplifying the logic |
| [`decisions/port.md`](decisions/port.md) | 53–114 (19) | The 3.0 port gap |
| [`decisions/identification.md`](decisions/identification.md) | 67–162 (30) | Naming things the game does not name |

**Always read `decisions/foundations.md`.** Your dispatch prompt names the others
your task needs.

## Adding a decision

Take the next unused number -- check every file, `grep -rhoE '^[0-9]+\. \*\*'` --
and append it to the file whose subject it belongs to, not to whichever file you
happen to have open. A decision filed by convenience is a decision nobody finds.

If another worker is running at the same time, report the decision in your final
message and let the architect assign the number.
