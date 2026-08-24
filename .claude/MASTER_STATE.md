# MASTER STATE — IdleonWikiBot 4.0

Control hub. Read this, then `standards/`, then `context/`, before dispatching
anything.

## Executive summary

IdleonWikiBot 4.0 extracts Legends of Idleon's game data from the shipped
JavaScript bundle and publishes it to idleon.info and a wiki. It is a complete
rewrite of 3.0 — same data, new architecture, AST-based rather than regex-based.

**Build state: working and clean.** 61 repositories, 4,683 rows, 307 sections,
17,936 catalogued assets, 997 deciphered logic rules, 321 tests, `ruff` and
`mypy --strict` clean. 12 recorded problems, all genuine duplicate names in the
game's own data.

**This job is three things AJ asked for in one message:**

1. Restructure and refactor for readability — split long functions and modules.
2. A way to store the split JSONs per version, so one command fetches the latest
   build and compares it to the last.
3. Possibly a small GUI.

**The finding that reorders those priorities:** the four comparison commands work,
but three of their four inputs are gitignored, and Steam overwrites the game bundle
in place. Old builds cannot be re-fetched. So every patch that lands before the
archive exists permanently destroys the ability to compare against it. **Task 01
comes first**, ahead of the refactor.

**The finding that shrinks the refactor:** only 20 of 530 functions exceed 40
lines. This codebase does not need a sweeping restructure. Four specific places do.

## Active task board

| # | Task | Prompt | Model | Effort | Blocked | Files |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | [Version archive + `update`/`changelog`](tasks/01-version-archive.md) | [dispatch](prompts/01-version-archive.md) | **Opus** | L | — **in progress, not done** | `store/`, `archive/`, `cli.py` |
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

### Task 01 is not finished

Reviewed 2026-08-24 against its own acceptance criteria. The implementation is
substantially there — `store/` is seven modules, `archive/` holds five back-filled
versions plus `blobs/` and `index.json`, and `cli.py` has gained `update`,
`archive` and `changelog`. Decisions 32–37 were recorded properly.

Three things are outstanding and the task must not be marked done until they are:

1. **No tests.** The suite is still 321, exactly what it was before the task
   started, and there is no `tests/test_store.py` or equivalent. The brief requires
   tests for capture, no-op re-capture, `--force`, capture-order ordering with
   labels that do not sort, and a version whose artefacts are missing. None exist.
   Step 5 of the prompt template was not met.
2. **No git repository.** `git rev-parse` still fails. Decisions 25 and 35 both
   depend on the archive being committed, and decision 35 specifies two commits —
   source first, then the archive with its blob seed. Until this happens the
   archive has no backup, which was the entire argument for building it.
3. **The board was not updated**, which is step 6.

None of this contradicts the work that was done; the archive itself looks right.
It is unfinished, not wrong.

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
checking them. They are recorded with their reasoning as decisions 25–31 in
`context/decisions_log.md` and the two briefs have been rewritten to match. Do not
reopen them; a worker that wants to is misreading the brief.

Two things a worker must still ask before acting, because they are not decisions
so much as moments:

- **Task 01 runs `git init`.** The project is not a git repository today.
  Confirm with AJ what the first commit contains before making it, and push
  nowhere without asking.
- **Task 05: anything beyond the changelog** — browsing assets, searching rules?
  Choosing a report over an app made this moot for now. Ask before adding.

### What was decided

| # | Question | Answer |
| --- | --- | --- |
| 1 | Archive in git, or local? | `git init`, commit **raw JSON** — measured smaller in history than gzip, and readable |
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
