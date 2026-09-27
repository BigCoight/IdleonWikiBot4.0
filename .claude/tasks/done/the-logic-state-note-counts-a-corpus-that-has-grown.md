# The logic state note counts a corpus two hundred rules ago

**Seen 2026-09-07 while doing task A114.**

`.claude/context/state/logic.md` carries a residue table -- "**any residue** 215
of 1,070" -- and every figure in it is from a build with 1,070 rules. The corpus
is **1,578**, and the categories have moved with it:

| Category | The note says | Measured on 1.21, 2026-09-07 |
| --- | ---: | ---: |
| `engine-cast` | 136 | 0 |
| `engine-behavior` | 134 | 186 |
| `uncounted-loop` | 77 | 54 |
| `post-increment` | 66 | 24 |
| `index-search` | 27 | 39 |
| `engine-namespace` | 4 | 22 |
| `has-own-property`, `engine-constructor` | 0 | 0 |

`engine-cast` is the one that matters: the note says 136 and the category has
been closed since, with a test asserting it covers nothing. A reader taking the
table at face value would think the biggest source of residue is still there.

## Why it was not fixed here

The task moved one bound and accounted for one category. Rewriting the whole
table means measuring seven, and a page of state that is re-measured by hand
goes stale again the same way -- so what settles it is whether the numbers
belong in a note at all, or whether the page should say `logic --markdown`
prints them and stop quoting any.
