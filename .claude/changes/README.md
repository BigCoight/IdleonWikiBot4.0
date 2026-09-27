# Unreleased change fragments

One file per task, named `<NN>-<short-slug>.md`. Distinct filenames are the whole
point: two branches adding fragments merge cleanly every time, because git never
has to reconcile edits to the same file.

**Never edit `RELEASES.md` from a task branch.** That file is written on `main`
by the release step, after the merge. A worker that edits it directly reintroduces
the merge conflict this directory exists to prevent.

```markdown
---
task: 11
bump: minor        # minor = new capability, patch = fix or refactor
format: false      # true if the shape of the exported data changed
renderer: false    # true if the deciphered logic's TEXT changed
---
- Nine expression patterns simplified; residue 264 -> 88 rules.
- New functions now report their rule count, so 63 + 10 = 73 is visible.
```

Write the bullets for someone reading the release notes in six months, not for
whoever reviews the branch this week. Say what changed and what it measured.

A bullet may run over several lines and keeps them. **A paragraph after a blank
line is not a bullet and does not reach `RELEASES.md`** -- that is where the
workings go, such as how the `format` flag was measured, which belong to whoever
reviews the branch.

`format` is measured, not judged: export the same capture with the old code and
the new, and compare the keys. If they differ, it is `true`.

`renderer` is measured the same way, on the other artefact: decipher the same
capture with the old code and the new, and compare `_rules.json` as **text**. If
any rule's characters differ, it is `true` -- including a change that only moves
a bracket or a line break.

**The two are independent, and assuming otherwise is what this field exists to
stop.** A rewrite rule changes every rule's text and no exported key, so it is
`format: false` and `renderer: true`. Tasks A33 and A37 were exactly that, both
declared `format: false`, and the next changelog reported **247 changed rules
against a true 20** -- our own reformatting, read and carried forward as the
game's. The archive stores rendered text, so nothing else can see it.

**A comparison across either bump re-derives both sides rather than reporting the
distortion.** The two counters are read the same way now: a capture written at a
format or a renderer this code no longer writes is rebuilt from its archived
bundle by whichever command asked for the comparison, and the report says which
of the two questions it answered. So a fragment declaring either `true` is a
fragment that makes the next patch's changelog rebuild both of its sides, which
is minutes rather than seconds -- and once, per capture.

Declaring one that did not move is therefore not free, and neither is missing
one. Measure both.

## Say where the suite was run

**A fragment states which checkout the suite ran in and what it skipped.** Not
the pass count alone: a checkout that holds no extracted build skips every check
against the real corpus and still prints a number that reads as green.

Task A115 is what this is for. It grew the logic corpus by a hundred rules, took
the engine-namespace residue from 22 to 28 past a bound of 22, and shipped on a
worktree run of `3346 passed, 90 skipped`. The two checks that would have caught
it were among the ninety, and `main` was red for three tasks.

The suite says so itself now -- a run that skipped them prints
`THE REAL CORPUS WAS NOT CHECKED` and the count -- so what a fragment owes is one
line: where it ran, the pass and skip counts, and that line if it appeared. A
worktree can run them: copy `generated/sections/<the build the fixtures name>`
into it, which is about 14 MB, and nothing skips for it again.
