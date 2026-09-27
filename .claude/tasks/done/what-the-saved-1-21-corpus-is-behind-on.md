# Three things this checkout's saved 1.21 corpus is behind on

**Seen 2026-09-08 while doing task A118.**

## The saved corpus for 1.21 is two builds of the extractor old

`generated/exported/1.21/logic/_rules.json` holds **1,499 rules**. Deciphering
the same build today gives **1,678**: task A112's chained and minified dispatch
and task A115's hundred whole functions are both absent from it, and its
`engine-namespace` residue reads 5 where the corpus's is 28.

Everything that reads the *saved* corpus rather than deciphering one is
answering about that older reading. `reports/questions-for-the-developer.md` and
`reports/questions-internal.md` are both in the tree built from it -- regenerating
them changes nothing, which is how it was noticed -- and both are committed.

`generated/` is regenerable and one command fixes it::

    python -m idleonwikibot logic --version 1.21 --markdown

What is worth deciding rather than just running is whether anything should say
so. A saved corpus that is silently older than the code that reads it looks
exactly like a current one, which is the same fault the residue table in
`context/state/logic.md` had.

## `index_atlas.ROOT` is the third dead constant of the same shape

Task A118 removed `question_finders.ROOT` -- `paths.REPO_ROOT` under another name,
read by nothing. `core/tools/reports/index_atlas.py:36` is the same line in the
same shape and is also read by nothing. Left because the task named two members
and this is a third in a module it does not otherwise touch.

## The value check's ceiling is still measured on 1,497 rules

`context/state/logic.md` says *"The ceiling: 524 rules the value check cannot run
(1.20d, 1,497 rules)"*. Task A118 re-took the residue table beside it and did not
re-take this, because re-taking it means running the value check over the whole
corpus rather than reading a number off `_residue.json`. It names its own build,
so it does not read as current -- which is why it was left rather than deleted.
