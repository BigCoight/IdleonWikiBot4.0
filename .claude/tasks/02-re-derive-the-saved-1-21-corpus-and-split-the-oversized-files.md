# Task 2 — Re-derive the saved corpora, split the files over the cap, render an assignment used as an expression, and propose names for Jelly's save slots

**Absorbs six residues**, each read in full:

- `tasks/done/what-the-saved-1-21-corpus-is-behind-on.md` (from Task A118)
- `tasks/done/sixty-one-files-are-over-the-four-hundred-line-cap.md` (from Task A116)
- `tasks/done/render-an-assignment-used-as-an-expression-with-its-parentheses.md` (from Task A117)
- `tasks/done/propose-names-for-the-jelly-operation-save-slots.md` (from Task 1)
- `tasks/done/classify-the-text-fields-the-bonus-sweep-refuses.md` (from Task 6)
- `tasks/done/index-atlas-names-world-groups-after-a-rule.md` (from Task 9)

Unrelated to each other, merged because a worker reloads the project's context
on every spawn.

---

## Part 1 — The saved 1.21 corpus is two extractor builds behind

`generated/exported/1.21/logic/_rules.json` holds **1,499 rules.** Deciphering
the same build today gives **1,678**: task A112's chained and minified dispatch
and task A115's hundred whole functions are both absent, and its
`engine-namespace` residue reads **5** where the corpus's is **28**.

**Everything that reads the saved corpus rather than deciphering one is reading
a build of the extractor that no longer exists.** The archive is content-
addressed and the bundle has not changed; only our reading of it has.

`format_version` is 20 and `renderer_version` has moved twice since that export,
so the machinery for noticing this already exists — the question is what still
reads a saved corpus without checking it.

**Acceptance.** Every reader of a saved `_rules.json` named, and each either
re-derives or states why the saved one is right for it. The 1.21 export re-taken
so its 1,499 becomes 1,678. **1.22 was captured on 2026-09-22 with current
code and derives 1,722**; it is the reference, not a target. **Say what else on
disk is behind the same way** —
if `_rules.json` is stale, its neighbours may be.

---

## Part 2 — Sixty-one files over the four-hundred-line cap

`.claude/standards/coding_style.md`:

> **Files: 400 lines.** Where a file is over it and its functions are not, the
> file is what wants splitting and the split follows what the file already
> groups.

**61 of 713 files are over it. Six are past 1,300 and account for 9,099 lines.**
Task A116 was asked to report these rather than fix them, and did.

**Do not split all 61.** Take the six, and let what they teach decide whether
the rest is worth a task. **The split follows what the file already groups** —
that is the standard's own rule and it is what stops a split being arbitrary.
Task A114 split the question tool three ways on exactly that basis, and its
generated documents came out byte-identical.

**Acceptance.** The six under the cap or a stated reason each stays. **Every
generated artefact byte-identical across the split** — that is the check that
makes a move safe, and Tasks A114 and A116 both used it. A verdict on the remaining 55.

---

## Part 3 — An assignment used as an expression loses its parentheses

`ArbitraryCode.AddChatMessage` prints `if null == r = temp = e = 0:` six times.
The source is `null == (r = _ = e = 0)`: the parentheses are dropped, and the
hoisted `_` leaks as `temp`. The line is not valid and does not say what the
game does.

**Measured 2026-09-08 on 1.21:** 6 lines in 1 rule of the 1,678, and **271 lines
across 40 of the 683 side-effect functions** decision 257 keeps out. The guard
is dead — `r = _ = e = 0` is never `null` — so the idiom can fold away entirely.

**Acceptance.** The parentheses kept wherever an assignment is an operand; the
dead guard folded, or a stated reason it is not. `AddChatMessage` is the
regression test. `renderer: true` in the fragment, since rendered text moves.
The residue file names the two modules.

---

## Part 4 — Proposed names for Jelly Operation's save slots

1.22 saves Jelly Operation under `save.Research`, and nothing names a slot of it.
`[16]`, `[17]` and `[18]` are new on 1.22, every read of them a `JellyOperation`
rule; `[7][9]` to `[7][14]` are read by the same rules. The residue's table
gives each slot's rules. **Proposed, not confirmed**: a rule shows use, which
ranks below the developer.

**Acceptance.** A `proposed` entry for each slot a rule's arithmetic settles,
quoting the rule; nothing for a slot it leaves open.
`logic --with-proposals --version 1.22 JellyOperation UpgradeQTY` marks the
proposal `?`; default output unchanged.

---

## Part 5 — Classify the 21 text fields the bonus sweep refuses

`overrides/names/bonus_fields.toml` has no entry for **21 fields**, measured on
1.22 after W6's merge (`65325f1`; the residue lists 19, W6 added two), so the bonus sweep reads none and its report
exits non-zero. Several are not bonus text — `sources[].page` is a page title,
`ReadoutRepo.at` a save address. **Acceptance:** an entry per field as the file's
header specifies; `gather(Version("1.22")).unclassified` empty.

---

## Part 6 — The index atlas names a world group after the rule inside it

`python -m idleonwikibot.core.tools.reports.index_atlas --version 1.22` wrote
three wrong names into `overrides/names/section_indexes/` on 2026-09-29:
`TaskShopDesc[0]` and `[2]` (World 1's and World 3's merit shops) and
`DeathNoteMobs[3]` (World 4's Death Note monsters) were named after a rule that
reads *inside* them. Task 9 removed the three entries; the tool still does it.
**Acceptance:** an outer index of a section grouped by world is never named after
a rule reading one of its rows; a test on those three; the atlas re-run on 1.22
writes no such name.

---

## Across all six

Tests, `ruff`, `mypy --strict` clean; test count has not fallen. **Run the suite
where the archive is, not in a worktree**, and say which you used — task A118
made the skip say which half is missing, so a run that skipped the real corpus
now prints so. Residue goes in `.claude/tasks/<slug>.md` unnumbered.

