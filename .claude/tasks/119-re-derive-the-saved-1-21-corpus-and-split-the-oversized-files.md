# Task 119 — Re-derive the saved 1.21 corpus, and split the files over the cap

**Absorbs the two residues tasks 118 and 116 left**, kept at
`.claude/tasks/done/` and each read in full:

- `what-the-saved-1-21-corpus-is-behind-on.md`
- `sixty-one-files-are-over-the-four-hundred-line-cap.md`

Unrelated to each other, merged because a worker reloads the project's context
on every spawn.

---

## Part 1 — The saved 1.21 corpus is two extractor builds behind

`generated/exported/1.21/logic/_rules.json` holds **1,499 rules.** Deciphering
the same build today gives **1,678**: task 112's chained and minified dispatch
and task 115's hundred whole functions are both absent, and its
`engine-namespace` residue reads **5** where the corpus's is **28**.

**Everything that reads the saved corpus rather than deciphering one is reading
a build of the extractor that no longer exists.** The archive is content-
addressed and the bundle has not changed; only our reading of it has.

`format_version` is 20 and `renderer_version` has moved twice since that export,
so the machinery for noticing this already exists — the question is what still
reads a saved corpus without checking it.

**Acceptance.** Every reader of a saved `_rules.json` named, and each either
re-derives or states why the saved one is right for it. The 1.21 export re-taken
so its 1,499 becomes 1,678. **Say what else on disk is behind the same way** —
if `_rules.json` is stale, its neighbours may be.

---

## Part 2 — Sixty-one files over the four-hundred-line cap

`.claude/standards/coding_style.md`:

> **Files: 400 lines.** Where a file is over it and its functions are not, the
> file is what wants splitting and the split follows what the file already
> groups.

**61 of 713 files are over it. Six are past 1,300 and account for 9,099 lines.**
Task 116 was asked to report these rather than fix them, and did.

**Do not split all 61.** Take the six, and let what they teach decide whether
the rest is worth a task. **The split follows what the file already groups** —
that is the standard's own rule and it is what stops a split being arbitrary.
Task 114 split the question tool three ways on exactly that basis, and its
generated documents came out byte-identical.

**Acceptance.** The six under the cap or a stated reason each stays. **Every
generated artefact byte-identical across the split** — that is the check that
makes a move safe, and 114 and 116 both used it. A verdict on the remaining 55.

---

## Across both

Tests, `ruff`, `mypy --strict` clean; test count has not fallen. **Run the suite
where the archive is, not in a worktree**, and say which you used — task 118
made the skip say which half is missing, so a run that skipped the real corpus
now prints so. Residue goes in `.claude/tasks/<slug>.md` unnumbered.

**Not yours:** `wiki/Template_SlabGrid_cell.wiki` is untracked in the main
checkout and fails `test_wiki_titles`. Leave it.
