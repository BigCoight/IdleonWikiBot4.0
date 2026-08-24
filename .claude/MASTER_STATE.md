# MASTER STATE — IdleonWikiBot 4.0

Control hub. Read this, then `standards/`, then `context/`, before dispatching
anything.

## Executive summary

IdleonWikiBot 4.0 extracts Legends of Idleon's game data from the shipped
JavaScript bundle and publishes it to idleon.info and a wiki. It is a complete
rewrite of 3.0 — same data, new architecture, AST-based rather than regex-based.

**Build state: working and clean.** 61 repositories, 4,683 rows, 307 sections,
17,936 catalogued assets, 997 deciphered logic rules, 341 tests, `ruff` and
`mypy --strict` clean over 228 files. 12 recorded problems, all genuine
duplicate names in the game's own data. Five versions are captured in the
archive, with 16,232 image blobs.

**This job is three things AJ asked for in one message:**

1. Restructure and refactor for readability — split long functions and modules.
2. A way to store the split JSONs per version, so one command fetches the latest
   build and compares it to the last.
3. Possibly a small GUI.

**The finding that reordered those priorities:** the four comparison commands
worked, but three of their four inputs were gitignored, and Steam overwrites the
game bundle in place. Old builds cannot be re-fetched, so every patch that landed
before the archive existed permanently destroyed the ability to compare against
it. Task 01 went first, ahead of the refactor, and is **done**: `python -m cli
update --label <n>` now reads the installed build, runs the pipeline, files the
capture, and prints what changed since the last one.

**The finding that shrinks the refactor:** only 20 of 530 functions exceed 40
lines. This codebase does not need a sweeping restructure. Four specific places do.

## Active task board

| # | Task | Prompt | Model | Effort | Blocked | Files |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | [Version archive + `update`/`changelog`](tasks/01-version-archive.md) | [dispatch](prompts/01-version-archive.md) | **Opus** | L | ✅ **done** | `store/`, `archive/`, `cli.py`, `export/diff.py`, `export/run.py` |
| 02 | [Split `cli.py` into a package](tasks/02-cli-package.md) | [dispatch](prompts/02-cli-package.md) | Sonnet | M | after 01 | `cli.py` → `cli/`, `pyproject.toml` |
| 03 | [Gather the four diffs into `diff/`](tasks/03-diff-package.md) | [dispatch](prompts/03-diff-package.md) | Sonnet | M | after 01; **order vs 06** | `extract/diff.py`, `extract/asset_diff.py`, `logic/diff.py`, `export/diff.py` |
| 04 | [Split `extract/runner.py`](tasks/04-runner-split.md) | [dispatch](prompts/04-runner-split.md) | Sonnet | M | — **ready** | `extract/runner.py`, `logic/rewrite.py` |
| 05 | [The changelog document](tasks/05-gui.md) | [dispatch](prompts/05-changelog-page.md) | Sonnet | M | after 01 | `docs/changelog/`, a jinja2 template |
| 06 | [Simplify the logic output](tasks/06-logic-simplification.md) | [dispatch](prompts/06-logic-simplification.md) | **Opus** | L | — **ready**; **order vs 03** | `logic/rewrite.py`, `logic/diff.py`, `logic/markdown.py` |
| 07 | [The local app](tasks/07-local-app.md) | [dispatch](prompts/07-local-app.md) | Sonnet | L | after 01, 05 | new package, `cli.py` |

Effort: S under an hour, M a session, L more than one session.

**Order matters.** 01 defines the storage the others build on; 02 and 03 would be
redone if attempted first. 04 is independent and can run in parallel. 05 produces
the renderer 07 serves. 07 is the app AJ asked for on 2026-08-24.

**Two ordering hazards.**

- **03 and 06 both change `logic/diff.py`.** 06 teaches it to normalise both sides
  so its own reformat of 467 rules cannot masquerade as a game change (decision
  40); 03 moves it to `diff/logic.py`. Pick an order and tell both workers. They
  must not run at once.
- **07 is not blocked on 06, but is much less useful before it.** The rule
  browser's residue filter has nothing to filter on until 06 lands.

06 can start now and does not touch anything 01 is still finishing.

### Task 01 is done

The three things the 2026-08-24 review found outstanding have been closed, and
the review was right about all three.

1. **Tests: 321 → 341.** `tests/test_archive.py` is 18, and `tests/test_diffs.py`
   gained 2 for the key change in `export/diff.py`. They cover capture, an
   uncaptured artefact recorded as `null` rather than `0`, a version with no
   bundle hash, a label held by a different bundle, re-capture replacing in place,
   the no-op re-capture, `--force`, capture-order ordering with labels that sort
   backwards, a missing artefact naming the command that writes it, the blob store
   refusing two pictures under one hash, and the round trip with `sections/` and
   `exported/` deleted.
2. **Git repository: created.** One commit on `main`, no remote, nothing pushed.
   Not the two of decision 35 — AJ decided mid-task that the archive is local
   (decision 50), which supersedes the storage half of 25, 34's first clause and
   35 entirely. The archive commit was made, then dropped and its objects pruned;
   the repository is 300.79 KiB.
3. **The board was not updated.** This is that.

`ruff` and `mypy --strict` are clean, mypy now over 228 files rather than 207 —
`store`, `logic` and `export` were added to the `files` list (decision 36), which
closed a gap where `coding_style.md` claimed a coverage `pyproject.toml` did not
have.

Verified against the real pipeline, not only fixtures: 2.32 re-extracted, all five
versions captured, the blob store seeded with 16,232 images, and `changelog`
producing the 1.18 → 1.19 report — 5 of 61 repositories changed, 13 rules changed,
3 rules added, and the asset comparison correctly refusing to run because 1.18 has
no asset list.

**One thing was found and deliberately not done.** 93 historical bundles are still
on disk in `codefiles/`, back to May 2021. Back-filling them is possible and will
never be cheaper, but it is hours of pipeline, ~650 MB of working tree, no assets
for any of them, and many will fail to build against today's models. Decision 37
makes it a separate task rather than a clause in this one.

### Deliberately not in scope

- `extract/evaluate.py` (512 lines) and most of `logic/rewrite.py` (480). One
  method per syntax node — long because the grammar is, cohesive, readable top to
  bottom. Splitting them spreads one subject across files for no gain.
- `tools/port.py` (`survey` 103 lines, 23 branches). Genuinely the worst function
  in the tree, but it is a one-off 3.0 port generator with 39 repositories left to
  go and then it is done. Revisit only if it outlives that.
- The 39 unported repositories, 325 unidentified asset families, 24 unknown ragged
  indices. Tracked in `docs/`; not part of this job.

## Questions outstanding for AJ

**None blocking.** The nine questions that blocked Tasks 01 and 05 were put to AJ
on 2026-08-24 and all nine were answered, along with a tenth that surfaced while
checking them, and six more during Task 01's implementation. They are recorded
with their reasoning as decisions 25–37 and 50 in `context/decisions_log.md` and
the briefs have been rewritten to match. Do not reopen them; a worker that wants
to is misreading the brief.

Still open, and none of them blocking.

- **Why is the archive local?** Decision 50 records what AJ chose on 2026-08-24
  and what it costs, but not the reason, and the reasoning is the half of a
  decision that stops it being reopened. One line from AJ completes it.
- **Where does `archive/` get backed up?** It is now the only thing in the
  project with no second copy anywhere. `sections/` and `exported/` are
  gitignored too but rebuild from the installed game with two commands; a
  capture rebuilds from nothing, and 38.6 MiB of it is art a later patch can
  redraw out of existence.
- **Pushing anywhere** is still a question, and a sharper one than it was: with
  the archive local, a remote protects the code, which can be rebuilt, and not
  the captures, which cannot. `git init` is done — one commit on `main`, no
  remote, nothing pushed.
- **Back-filling the 93 historical bundles** in `codefiles/`, back to May 2021.
  Possible, never cheaper than now, and its own task (decision 37).
- **Task 05: anything beyond the changelog** — browsing assets, searching rules?
  Ask before adding.

### What was decided

| # | Question | Answer |
| --- | --- | --- |
| 1 | Archive in git, or local? | ~~`git init`, commit raw JSON~~ → **local**. `git init` stands; the archive is gitignored (decision 50, superseding 25/34/35) |
| 2 | Full export or digest? | Full keyed export |
| 3 | Labelling | Manual `--label`, `sha256` is identity, buildid recorded |
| 4 | Retention | All versions |
| 5 | Markdown changelog? | Yes, `docs/changelog/<label>.md` |
| 6 | GUI wanted? | No — an HTML changelog in a browser |
| 7 | Toolkit | None. `jinja2`, already a dependency |
| 8 | Read-only or trigger? | Read-only |
| 9 | Redrawn art side by side? | Yes |
| 10 | *How* redrawn art is stored | Content-addressed blob store, all images, 38.6 MB seed |

Question 10 is the one the briefs did not anticipate. The proposed scheme —
archive the images that changed in this capture — yields the *after* image only,
because those bytes come from the current pak while the *before* belongs to a pak
Steam has overwritten. It would have looked like a comparison without being one.

## Standardised sub-agent prompt template

**Prompts are written to files, not composed at dispatch time.** Every task has
`prompts/<NN>-<slug>.md`, linked from the Prompt column above. Each of those files
opens with dispatch metadata — the brief it belongs to, the model, the effort, the
blocking status, and *why* that model and that effort — and then carries the
filled template in a single fenced block to be pasted verbatim.

The reasoning is the point, the same way it is in `context/decisions_log.md`. A
model choice with no argument behind it gets second-guessed at every dispatch, and
"Opus because it feels big" is how an L lands on a task that was mechanical. State
what makes the task hard, or state that nothing does.

Keep a prompt file in step with its brief. If a brief changes materially, the
prompt file's status and reasoning are part of that change, not a follow-up.

Effort is the board's scale: S under an hour, M a session, L more than one session.

To fill the template by hand, fill the two bracketed fields — task number and
title, and task file. Do not remove any step.

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: [task number and title]
BRIEF: .claude/tasks/[task file]

Follow these steps in order.

1. READ FIRST, in this order:
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/current_state.md
   - .claude/context/decisions_log.md
   - your task brief above
   Then read the actual source files it names. Measure before you believe
   anything: this project has repeatedly found that plausible assumptions about
   the game's data are wrong.

2. ASK CLARIFYING QUESTIONS BEFORE WRITING CODE.
   AJ guides architecture personally and expects a question round and sign-off
   before implementation. Your task brief lists open questions; ask those, plus
   anything you find that the brief did not anticipate. Do not pick a default and
   proceed on a decision that is genuinely AJ's.
   If the brief has no open questions and nothing new arises, say so and continue.

3. UPDATE THE DOCS WITH THE ANSWERS.
   Record decisions in .claude/context/decisions_log.md with the reasoning, and
   amend your task brief so it reflects what was actually agreed. The reasoning
   matters more than the decision — it is what stops the question being reopened.

4. EXECUTE, to the standards you read in step 1. In particular:
   - Fail loudly and fast. Never emit a plausible-looking value in place of a
     real one.
   - Comments explain why this and not the obvious alternative.
   - Match the surrounding code's voice. This codebase reads as one author.
   - Behaviour-preserving moves stay behaviour-preserving. If a test needs
     changing, change it deliberately and say what the new expectation is.
   - No new dependencies without asking.

5. VERIFY. All three must pass, and you must paste the output:
   .venv/Scripts/python.exe -m pytest -q
   .venv/Scripts/python.exe -m ruff check .
   .venv/Scripts/python.exe -m mypy
   For anything touching extraction or export, also confirm the real pipeline
   still runs and report the row and problem counts.

6. UPDATE .claude/MASTER_STATE.md:
   - mark your task done, or record precisely where you stopped and why
   - move any new questions into "Questions outstanding for AJ"
   - add anything you discovered to .claude/context/current_state.md, with
     measurements rather than impressions

REPORT: what you changed, what you measured, what you deliberately did not do,
and anything you found that AJ should know about.
```

## Working agreements

- Measure, do not assume. Every number in these documents came from running
  something. Re-measure before trusting them.
- A generated report proposes; a human confirms. Tools write ranked evidence to
  `docs/`, never a binding straight into `overrides/`.
- Size coincidence is not evidence. This has produced wrong answers twice.
- When a comparison reports implausibly much changing, the comparison is wrong
  before the game is. 510 of 994 rules "changed" turned out to be 13.
