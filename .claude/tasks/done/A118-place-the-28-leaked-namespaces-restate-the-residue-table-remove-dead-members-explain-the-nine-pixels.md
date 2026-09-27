# Task A118 — Place the 28 leaked namespaces, restate the residue table, remove two dead members, explain the nine pixels

**Absorbs three residues and one red test.** Unrelated to each other and merged
because a worker reloads the project's context on every spawn. The residues stay
at `.claude/tasks/done/` and each is read in full:

- `the-logic-state-note-counts-a-corpus-that-has-grown.md`
- `two-members-of-the-question-tool-are-read-by-nothing.md`
- `the-sky-sits-nine-pixels-high-on-a-tall-map.md`

**Part 1 is why `main` is red.** Do it first.

---

## Part 1 — The engine-namespace bound, again

Two tests fail on `main`:

```
test_a_named_engine_class_is_no_longer_a_leaked_namespace   assert 28 <= 22
test_a_leaked_namespace_would_come_from_a_function_nobody_has_read
    extra: 'IsPointInPolygon', 'linesofText'
```

Task A114 read all 22, placed each, and moved the bound from 6 with a reason.
**Task A115 then added 100 whole-function rules and took it to 28**, and it was
not caught: `TestTheRealCorpus` skips where the archive is absent, 115 was
verified in a worktree, and the architect accepted `3346 passed, 90 skipped` as
green. **The skip is the trap, not the bound.**

**Do exactly what 114 did.** Read all 28, say which are the 22 already placed and
what the six new receivers are, and either move the bound with a reason or fix
the rules. **Raising it to make the suite pass is the wrong answer**, and 114's
second check — the one that names the functions rather than counting them —
exists because a count cannot tell a new easing curve from a receiver nobody has
read.

**Also fix the verification hole.** 115 could ship this because a worktree run
looks green. Say how a worker or the architect is stopped from accepting a run
whose skips hide the check that matters.

---

## Part 2 — The residue table counts a corpus that no longer exists

`.claude/context/state/logic.md` says *"any residue 215 of 1,070"*. The corpus is
now **1,678**, and every figure in that table is from the 1,070-rule build.

**Acceptance.** Re-taken against the current corpus, with the categories as they
now stand. A stale measurement in a state file is worse than none, because it
reads as current.

---

## Part 3 — Two members nothing reads

`question_renderers._section_block` and the second the residue names are read by
nothing. Both predate 114's three-way split; cutting the file is what made them
visible, since each is now the only unreferenced name in a module small enough
to see.

**Acceptance.** Removed, or a stated reason each stays. Say what each was for
before removing it.

---

## Part 4 — The sky sits nine pixels high on a tall map

`map_picture.py:_slid` copies `StaticBG`'s own arithmetic out of the bundle, and
on both tall towns the result is **9 pixels out, additively**. Task A63 checked
the attachment offset (all three `attachImageToActor` calls pass 0,0),
`_YinitialBG`, the title bar and the camera; none accounts for it. The game's
arithmetic ships and the 9 is recorded rather than folded in.

**Acceptance.** The nine explained and removed, or a second measurement that
narrows where it comes from. **Do not add a constant to cancel it** — that is
the invented answer this project refuses, and 63 already declined it.

---

## Across all four

Tests, `ruff`, `mypy --strict` clean; test count has not fallen. **Run the suite
where the archive is**, not in a worktree, and say which you used. Residue goes
in `.claude/tasks/<slug>.md` unnumbered.

**Not yours:** `wiki/Template_SlabGrid_cell.wiki` is untracked in the main
checkout and fails `test_wiki_titles`. Leave it.
