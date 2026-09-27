# Foundations

The decisions that govern every task. **Read these whatever you are working on.**
Numbers are global across this directory.

---

## The pillars

**6. Fail loudly and fast.** Stated twice by the maintainer.

**22. Minified names are not names.** Calling entry 35 of `Spelunky` "N" is worse
than admitting it is unidentified, **because it looks like an answer**. Filtering
took verified indices from a false 465 to a real 145.

**24. Size coincidence is not evidence.** 127 asset families match some
repository's row count exactly; `MineH` matching `StatueRepo` at 32 apiece is
meaningless. A binding needs the game's own code **plus** a size that fits.

**7. Prefer no regex** — against JavaScript. Regex over text we generated
ourselves is fine.

**10. Detailed docs, and maintainable by others.** *"Hopefully others can maintain
it after I am no longer maintaining it."*

---

## Scope, settled at the start

- **1.** Complete rewrite of 3.0, but **port the models**. Same data, not
  byte-identical.
- **2. Keep:** both JSON exports (keyed and ordered), the TypeScript export, the
  wikitext output (*"for now"*), and all the enums.
- **3. Drop:** `builds/`, `codesplitting.py`, `_parserTests`, the wiki-scraping
  repos.
- **4. Keep `NpcHeadRepo`**, including the random MMM / starsign assignment —
  *"it was a running joke"*. Seeded from the NPC's name so it is stable.
- **20.** Decipher the game's if/else logic into readable form, write it to
  `exported/`, not `docs/`. No scientific notation.
- **21. The index atlas is cyclical:** names learned from the logic feed back, so
  `HolesInfo[42]` reads `HolesInfo[42 = BellCosts]`.
- **23. `save.` prefix on player-state reads.** Also fixes a latent bug where
  `Research` — both a save attribute and a shipped table — could be labelled with
  the wrong meaning.

---

## Technical foundations

- **5. Not pip-installable.** A codebase, pip for dependencies. (102 keeps this:
  `python -m idleonwikibot` needs no install step.)
- **11. tree-sitter over esprima** — esprima is pure Python, last released 2020,
  too slow for 24 MB.
- **12. pydantic v2 from the start** — *"I tried to update to latest but it broke
  everything."*
- **8.** One module per concept, snake_case filenames.
- **13.** Instances over class methods for repositories.
- **14.** Automatic repository discovery. **15.** Automatic camelCase aliasing.
- **16. Ordering preserved everywhere** — *"sometimes ordering matters due to the
  nature of the code."*
- **9. Placeholders:** ignored in dict JSONs, kept in list JSONs.
- **18. Compare at model level**, with per-model opt-outs.
- **19. Section discovery by prefix, not a hardcoded list.** 3.0's hardcoded five
  item modules silently missed **481 items** when `ItemDefinitions6` appeared.
- **17. `Meta` is not declared on the base `Model`.** It triggers Pylance
  `reportIncompatibleVariableOverride` on every subclass. Keys are validated
  against `META_KEYS` at class creation instead, which also catches typos like
  `mach_on` that Pylance never would.

---

## Layout

**102. The whole codebase is one package, `idleonwikibot/`.** *"The main directory
is overwhelming."*
- Measured: the root held **26** entries. Grouping the data directories saves
  **3 of 26** — the overwhelm is the **nine Python packages**, so nothing changes
  unless the code moves.
- Three routes considered; **one package at the root** won, and it is the
  counter-intuitive pick: **it needs no install step at all**, because
  `python -m idleonwikibot` puts the working directory on `sys.path`. The option
  with the most churn has the *fewest moving parts*.
  - Rejected: `src/` + `pip install -e .` (needs a `[project]` table,
    contradicting `pyproject.toml`'s own first line, and adds a build backend and
    a stale-able install); `src/` + a root `sys.path` shim (a file that exists
    only to work around the layout).
- **722 import lines changed, and that churn is zero-risk** — a missed import is
  an `ImportError`, caught by mypy and the suite. **The risk was in the 96
  references to `python -m cli` across 39 files**, 17 in dispatch prompts:
  nothing tests a document.
- **`archive/` stays at the root.** The regenerable directories group under
  `generated/`; the archive does not join them. A layout that blurs the two
  invites the mistake it should prevent. Root: 26 → 12.

**103. Every root is derived once, in `idleonwikibot/paths.py`.**
- Twelve modules each spelled `Path(__file__).resolve().parent.parent`. After the
  collapse **that expression means two different things** — from `app/server.py`
  the package, from `store/archive.py` the checkout — and **at a call site the
  difference is invisible**. `core/tools/port/port.py` proved it: one `NEW` carried both.
- `tests/test_paths.py` pins each, including that `ARCHIVE_ROOT` is **not** under
  `GENERATED_ROOT`.

**115 / 116. Three directories moved to where they belong.**

| Now | Because |
| --- | --- |
| `generated/exported/<label>/changelog.md` | per-build output, beside that build's `repo/`, `list/`, `ts/`, `logic/` |
| `idleonwikibot/overrides/` | data the package needs to run, like `templates/` |
| `.claude/changes/` | release fragments, written by task workers |

- The patch notes are **not committed** (116): the comparison re-runs from the
  archive whenever a page is wanted back, which is what makes that safe. This
  removed the negation rule 115 needed.
- `CHANGELOG_ROOT` is **gone rather than repointed** — a per-build file is not a
  root. With two roots the page could be written where the export is not, and a
  report nobody finds is decision 28 undone quietly.
- `overrides/` being hand-edited was the argument for the root, and it loses to a
  package's own data belonging in the package. (`versions.toml` is written by
  `capture` anyway, so it was never purely hand-maintained.)

**169-171 took the same move one level down**, and are recorded in
`decisions/app.md` with the rest of Task A40. The short version: the machinery is
in `idleonwikibot/core/` and only `models/`, `repos/` and `overrides/` -- the
three folders a person adds to -- stay at the top. `tools/` groups into five
subpackages. The generated reports leave `docs/` for `idleonwikibot/reports/`,
so `docs/` is the manual and nothing else.

**104. Command modules export `add_parser` and nothing else.**
- Five of twelve carry more than one command, so a single `run` could never have
  been their entry point. Every parser declares its handler through
  `set_defaults(handler=...)`, so `cli/__init__.py` only registers.
- `COMMAND_MODULES` states the order `--help` prints — pipeline, comparisons,
  patch day. **A decision, not an alphabetisation**, so it is written out and
  pinned by a test.

**105 / 106. Three length caps are exceeded deliberately.**
- `cli/archive.py` (191) and `cli/diff.py` (155) each hold one argparse subcommand
  *group*; splitting either means two files cooperating to build one
  `add_subparsers`.
- `run_update` stays: thirty of its lines are parameters and a documented
  `Args`/`Raises` block, and the body is six named pipeline stages. Extracting the
  middle would hide the one thing the module exists to show — what patch day does,
  start to finish — to move a number. Every other function over 60 lines was split.
  - **Measured 69 lines when this was written and 84 now**, of which 43 are code.
    The exception holds and the number is dropped from it: a decision whose
    measurement no longer matches is how an exception becomes a licence, and what
    106 protects is the shape, not a figure.

**215 / 216 / 217. Length is counted in code, depth is counted with `elif`
flattened, and the reason for a long function is stated by kind.**
2026-08-31, from the re-measurement Task A48 opened with.

- **215. The depth problem was a measurement artefact and nothing moved for it.**
  In Python's syntax tree an `elif` is an `if` inside the previous `else`, so a
  twelve-way dispatch chain measures twelve deep while being flat to a reader.
  `app/server.py:_route` — named as the worst thing in the tree, nested twelve
  deep, unholdable in a reader's head — is a flat dispatch table and measures
  **13 naively, 1 in fact**. Across the package: **85 functions nest four or more
  deep by the naive count and 30 by the honest one, and nothing reaches six.**
  23 of those 30 are 10–27 line methods in `repos/` whose nesting is a loop over
  rows containing a loop over columns.
  - **So nothing was flattened.** Changing 23 short repository methods to move a
    number that was not measuring the thing it named is exactly what 106 refuses.
  - The lesson is the one `state/structural.md` already records twice: **measure
    it yourself before believing a number, including one this project wrote down.**

- **216. Function length is lines of code; the docstring is not part of it.**
  Counting the docstring contradicts the documentation rules — `sprites/animate.py:split`
  is 59 lines and **11 of code** under a 45-line docstring that is the most useful
  thing in the file. **60 of 2,285 functions exceed 40 lines of code; 142 exceed 40
  lines total**, and the difference is 82 functions that are documented rather than
  long. Both are recorded so the 3.8% → 2.6% series stays comparable, and the cap
  in `standards/coding_style.md` is written against code.

- **217. The reason a function is long is stated once per kind, not once per
  function.** Six kinds account for all 60 — argparse builders, grammar dispatch,
  pipelines, repository `build` methods, single-table renderers, and multi-section
  documents, which is the one kind that gets split. The kinds and their reasons are
  in `coding_style.md`; a function outside them states its own reason in its
  docstring, in 106's register.
  - **A hundred repetitions of "this is an argparse builder" is noise.** What makes
    106 worth reading is that it is one specific function with one specific reason,
    and that property does not survive being applied fifty times.

---

**222. The README is a front door, not a tour, and `docs/commands.md` is the
manual.**
- **Why the tour failed, measured 2026-08-31.** The old README explained every
  command with sample output. At 22 subcommands that is a page every task has to
  rewrite, so no task did: **6 of its numbers and 5 of its sample blocks were
  stale**, it described a flat `extract/ models/ export/ logic/ diff/ store/ app/
  tools/ cli/` layout that has not existed since `core/` appeared, it said
  `archive/` was gitignored when **358 of its files are tracked**, it said the
  version is *not in the bundle* when `store/stated_version.py` reads it, and one
  of its command lines — `extract path/to/N.js --version 1.19` — **errors**,
  because there is no positional argument.
- **A tour is a second copy of the argument parser maintained by hand.**
  `docs/commands.md` is generated from the parser by `commands --write`, so it
  cannot drift; the README links it and restates none of it.
- **What keeps it true next time, which is the part that just failed.** The
  README now carries only claims that change when the *project's shape* changes,
  never when a flag does. Its numbers are the ones a capture already reports —
  captures, sections, repositories, rules — so `archive list` and `naming` are
  the check. Every sample block is pasted from a run rather than adapted, which
  is how the stale ones got there. **A new flag or a new command cannot make this
  page wrong**, and that is the whole design.
- Nine commands are named and the rest are not, deliberately. `recover`, `sweep`
  (a Steam login and a ten-hour run, and `docs/steam-manifests.md` is theirs),
  `release` (runs on `main` after a merge), `app` (its own front page explains it
  better), `commands` (it writes the page the README links), `new-repo`
  (`docs/adding-a-data-type.md` is its workflow) and `validate` (needs a 3.0
  export nobody new has) are omitted. `sprites` and `naming` are kept on the
  maintainer's call: one is the only source of animations, and the other is the
  one command that reports what the project does **not** know.

## How work runs

**89 / 68. Every task works on its own branch, commits its own work, and merges to `main` when green.**
- `main` must stay releasable at every moment, because **a capture taken from it
  goes into an archive that cannot be regenerated.** Before branching, a capture
  taken during Task 4's port baked a half-ported export into the archive, which
  then had to be hand-removed from `index.json`.
- **The branch is what makes *stopping* safe.** Before it, a worker that failed
  verification had nowhere to leave the work but the shared tree, so "leave it and
  report" and "contaminate main" were the same action. Hence: never merge a red
  branch.
- `--no-ff`, so a task stays visible as a unit.
- The commit step sits **after** the documentation updates, so it carries the
  brief, the decisions and the board entry alongside the code.

**136. Workers never push. The architect pushes and handles releases.**
*(Replaces 89's "there is no remote" — there is:
`github.com/BigCoight/IdleonWikiBot4.0`. Eight prompts carried a statement false
in both halves.)*
- A single writer keeps the property release numbering depends on: **`main` is a
  queue of one** (95), and it stays one only if one hand pushes it.

**135. A second worker queues; it does not run beside you.**
- **There is one working tree.** Parallel tasks were never parallel: both agents
  edit the same checkout, and `git switch` carries uncommitted work across, so a
  second worker's branch change moves the first worker's files. It happened to
  Tasks A16 and 4, and three times to the architect, in one day.
- Step 4 waits until `git status --porcelain` and
  `git branch --list 'task-*' --no-merged main` are both empty, polling and saying
  what it waits for. **Re-check after waking** — several may be queued and one wins.
- **Superseded in part by 190.** Worktrees are taken now, per task, where the
  brief allows one. The queue stands for anything writing to `archive/`.

**190. A task may have its own worktree, and the worker never removes it.**
2026-08-30, revisiting 135's refusal and the incident behind it.

- **`git worktree` did not destroy the archive; a junction did.** A throwaway
  worktree was linked to the real `archive/` and `generated/`, and
  `git worktree remove --force` followed the links out. The tool touches nothing
  outside its own directory.
- **The reason the junction existed is gone.** `archive/` was gitignored
  (decision 50), so a fresh worktree had no archive and a worker in one could do
  nothing. **Decision 140 committed it.** Measured 2026-08-30: a worktree checks
  out its own copy in **11 seconds**, LFS paks materialised for real — 1.8 GB of
  actual content, not pointers — with `archive/`, `exported/latest/`, the package
  and `.claude` all present. Removal without `--force` took 1.2 seconds and the
  real archive was untouched.

**Three rules, and the third is structural rather than remembered:**

- **Only where the brief says so.** Anything writing to `archive/` stays in the
  shared tree: two workers capturing at once produce two `index.json` edits and
  two `versions.toml` rows, and both merge badly — one is an appended file, the
  other a JSON array. **Patch day stays a queue of one.**
- **Never `--force`.** Plain `git worktree remove` refuses on a dirty tree, which
  is the wanted behaviour. `--force` is the flag that made the incident
  destructive and it is the one a worker reaches for when the refusal is
  inconvenient.
**A worktree carries no `generated/`, so a green suite in one proves less.**
`archive/` is committed and materialises with the checkout; `generated/sections/`
is not, and every test that parametrises over the captures therefore has nothing
to parametrise over. **This has now misled two readings of the suite.** Task A61's
was green in its worktree at 36 tests in 9 seconds, and the same files on `main`
were 64 tests in 32 seconds and red. Task A75's own fix, verified in a worktree
alone, would have reported the 46 failures it exists to remove as already gone.

- **A count is the check.** A worktree run that collects fewer tests than `main`
  is not a faster run, it is a smaller one, and the difference is the archive.
- **Copy, never link.** `robocopy <main>\generated\sections <worktree>\generated\sections /E`
  is 481 MB and under two minutes, and it is what makes a worktree's answer
  count. A junction is what destroyed the archive once already, which is the
  whole of this decision.
- **Say which you ran.** A task that verifies against captures states whether the
  numbers came from the worktree or from `main`'s data.

- **The worker never removes its own worktree, and never links out of it.** It
  commits and stops; the architect sweeps from `main`. That takes the dangerous
  command out of the worker's hands rather than trusting it not to escalate.

**Merging does not change, because a worktree is not a clone.** All worktrees
share one `.git` — one object store, one set of branches — so a branch made in
one is an ordinary branch visible everywhere, and its commits are already in the
primary tree's history the moment they are made.

**What does change is who merges, and git enforces it.** A worktree cannot check
out `main` while the primary tree has it:

```
$ git switch main
fatal: 'main' is already checked out at 'C:/…/IdleonWikiBot4.0'
```

So **a worker in a worktree structurally cannot merge or release.** It commits,
reports, and stops; the architect merges with `--no-ff` and runs `release` from
`main`. That makes decision 95's queue-of-one — *"merging into `main` is the only
already-serialised point in the workflow"* — a property git enforces rather than
a convention. **The architect released on a worker's branch twice on 2026-08-30
under the old arrangement; under this one the command would have refused.**

Cost: **~2.9 GB per worktree**, and `generated/` starts with only `latest/`
tracked, so a worker needing extracted sections runs the pipeline first.

**138. Commit as you go, and never touch a file that is not yours.**
- Task A25 found untracked files belonging to Task A26, stashed them with an honest
  message, and **swept its own uncommitted work in with them** — then merged and
  released 4.27.0 without `cli/logic.py`, `tests/test_cli.py`, a decision and an
  unconsumed release fragment. All green; all stranded in a stash nobody would
  look in.
- **Foreign files are left exactly where they are** — not committed, stashed,
  cleaned or moved — and mentioned in the report.
- **Uncommitted work is the only kind that can be lost.** A branch is free, so a
  green piece is committed when it is green. `git stash list` must be empty of
  your own work before a merge.
- **This binds the architect too**, who had been holding briefs uncommitted across
  live workers for exactly the reason that made them vulnerable.

**111. The branch step is idempotent and never touches `main`.**
- Step 4 was titled *"BRANCH, THEN EXECUTE"* and opened with `git switch main`,
  welding a once-only setup command onto the execution rules — **and those rules
  were stated nowhere else, so step 4 is the step a worker returns to.**
  Re-reading it re-ran `git switch main`, carrying uncommitted work across; then
  `git switch -c` failed because the branch existed, leaving the worker on `main`
  holding a task's edits. Two of three tasks lost their branch this way.
- Fixed three ways: branching is its own step; the command is
  `git switch -c <b> 2>/dev/null || git switch <b>`; the commit step checks
  `git branch --show-current` first.
- **The lesson is about instructions, not git.** A step that mixes a do-once
  action with do-always guidance will have its do-once half repeated.

**95. A task declares a bump level; the number is assigned at merge.**
- A worker writes `.claude/changes/<NN>-<slug>.md` with `bump: minor | patch` and
  a `format` flag. It never picks a number and never edits `RELEASES.md`.
- **Why this survives parallelism:** branches run in parallel, but merging into
  `main` is a queue of one, so assignment sits at the only already-serialised
  point — collisions are impossible **by construction** rather than prevented by
  locking. Reserving a number up front fails: merge order is not work order, and
  an abandoned branch burns a number forever.
- `4.MINOR.PATCH`. Major stays **4** — the rewrite generation, not a semver slot.
  The version lives under `[tool.idleonwikibot]`, not `[project]`, which would
  declare this installable.
- **`RELEASES.md`, never "changelog."** The changelog is the *game's* patch notes;
  two things by that name is a trap.

**137. `format: true` is measured, not judged.**
- 96 built `format_version` so a comparison across a change of shape could warn.
  Task A19 found it stuck at **0 on both the 1.20 and 1.20a captures**, though one
  holds 68 repositories and the other 150 — so `format_warning()` had never fired
  on the pair that most needs it. **The mechanism was right and nothing was
  feeding it.**
- What counts: a field added or removed, a key renamed, a type altered. How to
  establish it: **export one capture with the old code and the new, compare the
  keys.** A worker asked to assess its own blast radius will under-call it; a
  worker asked to run an export twice cannot.

---

## Context and token cost

**94. Token usage is a first-class constraint, and tasks are collapsed to respect it.**
- A worker's read-in is a **fixed cost per spawn**, so ten narrow tasks pay it ten
  times over the same context. The board is kept **few and broad**; a task splits
  only when the split buys genuine parallelism, a different specialism, or an
  avoided merge conflict — **never because two pieces of work are merely distinct.**
- **This licenses doing the same work in fewer, larger units, and reading less to
  do it. It does not license doing less.**

**73. A worker reads only the context its task needs.**
- Measured ~20,900 tokens of read-in per worker, **12,000 of it decisions
  governing somebody else's task.**
- **Numbers are global across the files**, so nothing renumbers when a decision
  moves and two files growing at once cannot collide — which has happened.
- **Split by subject, not task**, so a decision has one obvious home. The drift
  this replaced had decision 50, about the archive, filed under logic
  simplification.
- Worker findings live in `state/findings.md`: they are measurements, not
  decisions.

**110. The source is the read-in that matters, and workers read narrowly.**
- Docs are ~16,300 tokens a spawn; **the codebase is 293,000** —
  `logic/rewrite.py` is 10,468 in one read and `tests/` is 64,000.
- **A brief names spans, not files:** `simplify.py:120-260`, never `simplify.py`.

**107. A brief is a spec, not a record** — what to build, what is decided (as
decision numbers), what done means. Under 1,200 tokens; anything else is
requested, not assumed. Done briefs and prompts live in `done/`.

**108. A recorded decision is trimmed to the rule, the why, and the measurement that proved it.**
- Build instructions belong in the code — decision 52 kept a paragraph of them for
  eleven days after they were done. **Superseded decisions collapse to one line
  pointing at the successor.**
- **The reasoning stays.** It is what stops a question being reopened.
- Measured: decisions 1–24 average **188 characters**, 85–102 average **1,301**,
  and they were 58% of a worker's context. Aim at the older norm.

**139. A question shows its options; it does not describe them.**
*"Many times a question is asked and I have to infer what they mean."*
- **One real input from the corpus, and what each option would produce from it,
  side by side** — plus the worker's own recommendation and its reason.
- **A described option is answered twice**: the reader infers what it means, then
  decides. The inference is the expensive half and the worker is better placed to
  do it, having just built both.
- **A made-up example hides the awkward case**, and the question is almost always
  *about* the awkward case.
- **A question that cannot be shown that way is not ready.** It is usually two
  questions, or one the worker has not finished thinking about.

---

**192. A docstring says what the code does, guarantees and refuses. The history goes.**
*"remove the narrative from the package. I think it should be formal and
independent of previous code unless its important."*
- Present tense, about the code as it is. **The test is a reader who has never
  seen this project's history**: they must be able to read the module and use it
  correctly.
- **The rule that still binds stays; the story of how it was found goes.** *"`PatchNotesInfo`
  is a historical list, not updated per patch, and is not the source"* is
  specification -- it is the trap the next reader walks into. *"A build has three
  names, and until now only two of them were used (decision 27)"* is a diary entry.
- Out: who asked and when, a decision or task number, what the code used to do,
  what a previous version got wrong. A citation is a second place to look that
  tells the reader nothing on its own.
- **In: `Args:`/`Returns:`/`Raises:`, `#:` field docs, a test comment saying what
  would go wrong if the assertion changed, and the `overrides/*.toml` headers**,
  which are written for a person editing the file by hand.
- **A fact that exists only in a docstring is moved to `.claude/context/` before
  the docstring loses it.** Measured over the whole sweep: **6 facts moved and
  nothing deleted outright.** They are the fork's own field names for columns
  nobody has named, and they were the only record of themselves -- see
  `state/port.md`'s *"What the fork called the columns nobody has named"*. The
  five class renames that went with them were checked first and are already in
  `overrides/names/port_map.toml`.
- Measured: **411 marker occurrences in 159 files** (`decision N` 295, `2026-` 44,
  `Task N` 52, `the maintainer` 39), plus **221 references to the 3.0 fork across
  138 files** which the brief's grep did not see and which were the larger half.
  Four survive in the package, all data: three oracle timestamps and a table
  heading naming four saves by date.
- **`standards/coding_style.md` changed in the same task.** The old wording --
  *"a comment that records a rejected option is worth its lines"* -- is what wrote
  all 411, and leaving it means the next worker puts them back.

**193. The suite runs everything by default, and the markers subtract only when asked.**
*"we spend the majority of development running tests and things are taking
forever… no point running the full suite 10s of times."*
- **The command a person forgets to type has to be the one that checks
  everything.** `pytest` is all 2,182 tests in ~41s; `-m "not archive and not
  slow"` is 2,108 in ~15s and is opt-in. Nothing is deselected by default, so a
  forgotten flag never means a check silently did not run.
- **A marker names an occasion, not a cost.** `slow` needs the installed game's
  bundle; `archive` runs over every capture the archive holds, so its cost grows
  with the archive rather than with the code -- which makes *a capture being
  taken* its occasion, and patch day already runs the full suite twice.
- **Measured: the old `slow` marker covered 20 tests, not three, and `-m "not
  slow"` still took 134s** because the three most expensive tests did not carry
  it. A marker is worthless the moment it stops matching its own definition.
- **Nothing is sampled and nothing asserts less.** 86 tests are the entire cost;
  the other 2,096 run in 15 seconds, so there was nothing a sampling rule would
  buy that parallelism did not.
- **`MASTER_STATE.md`'s prompt template changed in the same task.** It named only
  the full-suite command, which is why workers ran it ten times; it now names the
  file-scoped run and the fast loop for iterating, and keeps the full suite as
  the step-6 gate.

**194. `pytest-xdist`, at `--dist load`. The fifth dependency, and the second taken by decision.**
- Pillow was the first taken by decision rather than necessity. **Parallelism is
  lossless where sampling is not**: it makes the same 2,182 assertions.
- **Measured on 24 cores, three passes each: `load` 41/41/37s, `loadfile`
  57/57/58s, `loadscope` 60-74s.** `loadfile` keeps a file's tests together, so a
  session fixture costs one construction per file rather than one per worker --
  but it makes the slowest *file* the floor, and queueing behind one file costs
  more than re-parsing the bundle in parallel. `loadscope` also fails a test that
  passes only in company.
- **The earlier refusal was right about its own numbers and wrong about the
  shape.** *"a worker process re-parsing the bundle once each would still cost
  more than the one parse the session fixture now pays"* was reasoning about one
  14-second parse; the cost is now spread across pictures, Node and 50 captures.
- `-n0` turns the workers off for a single file: they cost ~3s to start, which is
  more than a small file takes to run.

**195. Speed comes from how often a check runs and how much data it reads, never from what it asserts.**
- **Duplicate reads are waste and go; a check that stops testing the thing is not
  a speed-up.** `test_monster_sheets` fell **62.5s to 14.5s** with every one of
  its 9,976 sheet checks intact: `held()` read all 50 captures' `data.json` once
  per test (9.7s each) and a second time inside one test's own loop, and the
  pictures check read 9,976 sheets that are **226 distinct pictures** -- the same
  bytes forty-four times.
- **Measure the cause before accepting the diagnosis.** The brief named
  `ImageCache()` as the cost; constructing one measures **0.00s**. The earlier
  *"arithmetic only, 219 sheets in half a second"* was true -- for one capture,
  and the archive now holds fifty.

---

**The dispatch template's compaction, 2026-08-26.** 1,470 -> 931 tokens per prompt. The prompt is pasted into every worker, so its size
is a per-spawn cost, which is exactly what decision 94 is about.

What was cut, and why it was safe:

| Cut | Because |
| --- | --- |
| Six coding-standard bullets in step 4 | Verbatim duplication. *Fail loudly and fast*, *never emit a plausible-looking value*, *reads as one voice*, *comments explain why this and not the obvious alternative*, *no new dependencies without asking* are all in `standards/coding_style.md`, which is line 1 of every reading list. |
| Three war stories told in full | Replaced by the decision number that holds them -- 89, 96, and "number 46 was claimed twice". The worker reads those files. |
| Step 1's paragraph on why the list is short | Two lines. |

**What was deliberately kept.** *"Measure before you believe anything. Plausible
assumptions about this game's data have been wrong repeatedly, and confidently."*
That one is not duplication -- it is the sentence that changes what a worker
does first, and it has paid for itself more than once.

## Repositories first; the wiki reads repositories

**Settled by the maintainer, 2026-09-28: game data reaches the wiki through a
repository, never from a raw section.** A table the wiki needs gets a
repository on the bot side first; the wiki side then reads that repository.
Wiki code does not call `version.section(...)` for game data.

- **Why:** a section the wiki reads raw is data the export never carries, and a
  reading that lives in wiki code is invisible to the bot's checks — problems,
  residue, `format` — so a patch that moves the section breaks a page silently.
- **Applies to:** the 14 `HolesInfo` lists the Caverns pages read in
  `core/wiki/subjects/caverns/` (Task 6 builds them), `HolesBuildings` and
  `RandoListo2` read raw in `workshop.py`, and `QuestsToRECLAIM` in
  `data_pages.py`. Formula-derived tables are a separate question.

## The test suite

**A session-scoped fixture parses the real bundle once.** Five tests reparsed the
same 24 MB bundle; `conftest.real_decipherer` builds it once per session. Suite
**63.4s → ~29s**; `-m "not slow"` runs the rest in ~18.5s.

**The narrowed exception is deliberate.** A bare `except Exception` around
`Decipherer(...)` once read a genuine signature error as "game not installed" and
the test caught nothing for a while. The fixture catches
`(GameNotFound, FileNotFoundError, OSError)` only, so a real bug fails loudly for
the whole session rather than being silently skipped.

**Markers and `addopts` are registered in `pytest.ini`, not `pyproject.toml`.**
Pytest's config lives there (`[pytest]`, `testpaths`, `pythonpath`) and
`pyproject.toml` carries no `[tool.pytest.ini_options]` table at all —
**registering a marker in a file pytest does not read leaves it exactly as
unregistered, just quietly.**

**No test has been deleted, weakened, or skipped by default.** The markers only
change what `-m` chooses, which is an opt-in filter, not the default run.

**`pytest-xdist` is in, at `--dist load`** — decision 194, which supersedes the
refusal recorded here.

---

## The wiki's pages -- decisions awaiting numbers

Three task branches were unmerged while this was written, so these carry no
numbers. The architect assigns them at the merge.

**The wiki is one more serialiser over the models, and it lives in one place.**
`core/wiki/` writes MediaWiki template calls from the repositories this project
already builds, the way `core/export/` writes JSON and TypeScript. **Nothing
above that package knows what MediaWiki is**, and nothing inside it reaches for
a repository it has not been handed -- a `Source` is built once per version and
passed to each writer, so a page's dependencies are what it asks for.
- The maintainer's own framing is that this is the interim path and the pure
  JSON uploader is the destination, so it is built to be lifted out whole.

**The reference export is not one snapshot, and dating it is the first
measurement.** 3.0's `exported/repo/` JSON is exactly **1.19** -- every one of
its 2,400 items is in our 1.19 and none is missing, where 1.18c is missing five.
Its `wikitext/` is older and not one age: **NpcRepo's pages match our 1.04 or
earlier**, and EnemyRepo's stats fit a pre-1.00 capture better than any numbered
build. Its NPC head cache states its own vintage -- Steam build **208**.
- So *"as identical to 3.0 as possible"* cannot mean one number. Every
  difference is our rendering, 3.0's own damage, or the game moving, and the
  first two are mechanical enough to name.

**Byte-identity is measured and is not the acceptance.** 3.0's reader split the
game's rows on commas, quotes and semicolons and lost all three from every line
of dialogue it stored; **1,192 differing lines across 92 of 95 NPC pages are
exactly that**, and reproducing it would put known-wrong text on a public wiki.
The comparison therefore reports two numbers: identical byte for byte, and
identical once the reference's own damage is set aside.
- Four reasons belong to the reference and are named: punctuation it lost,
  values its `str.strip("$$NEWLINE$$")` truncated, prose a person typed onto the
  wiki, and the word `Unknown` it wrote where it had no value at all.
- What is left is a value that is simply different, and **nothing in the two
  files can say whether the game moved or we render it differently.** That is
  left to a person rather than guessed by the tool.

**The wiki's own prose is lifted, because it survives nowhere else.** Three
caches from 3.0's published export go into `overrides/tables/wiki_pages.toml`:
the paragraph under an NPC's infobox and its quests' notes, the paragraph under
an item's, and which equipment set a page groups an item in. The game says none
of it. It is the same argument the joke fields were lifted under.
- **Absent and empty are different answers** and the page writes them
  differently: a quest nobody has written a note for gets a single space, one
  somebody looked at gets nothing.
- `recipefrom` is **not** lifted. 35 of its 84 values are the word `Start` and
  the rest are links into pages this project does not model, so the anvil's
  pages carry what the game says and not that.

**Whether a page may be edited is decided on the page.** Three things say a page
is ours -- a marker comment, a category, and a manifest beside the export -- and
only the first decides. A person who takes a page over by deleting the marker
has taken it over, and the bot stops touching it. **The manifest is a record,
never permission**: a page somebody has since rewritten is still listed in it.

**The upload is never the default.** The plan is computed and printed every run
and only carried out when the command says `--upload`. Reading needs no account,
so the ordinary run never authenticates and there is nothing to leak. The
username comes from the command line or the environment and the password from
the environment at the moment of use, following `recover`; neither is written
down, logged or echoed.

**`{{patchnote}}` takes the old value and then the new one.** The maintainer's
call. Nothing measurable settles it -- 3.0's writer for that line is deleted and
the values in its `_changes` files match no build the archive holds -- and the
page renders either way, so a swap would be invisible until somebody disbelieved
a patch note.

---

## Consolidating repositories -- decisions awaiting numbers

Task A68. **Unnumbered because another task branch was open when these were
written**, and two workers numbering at once is how the collision this directory
avoids gets back in.

**A shared key is evidence only when the key is a name.** Two repositories keyed
`0..N` share every key of the shorter one, so a positional overlap says nothing
whatever. Measured on 1.20d: of **584 pairs** at 90% key containment, **466 are
positions inside positions**, and four more have *identical* positional keys and
are unrelated -- the arena's wave bonuses and the rift's tasks are 16 rows each
and share a subject in no sense at all. This is decision 24 in a new place.

**A positional pair that really is one subject is written down by hand, with its
evidence, in `overrides/names/repo_identity.toml`.** Nothing derives it: the
evidence is a rule in the game's code or an offset sweep, and neither is a
property of a key set. `MapPortalsRepo`/`MapSceneRepo` is the one entry --
`MapAFKtarget.indexOf(<monster>)` read straight into `MapDetails[that]` by the
game itself, 7 of 7 towns aligning at offset zero and nowhere else, and 64 rows
of `MapMainNPC` naming an NPC whose actor is compiled into the map file at the
same index against 3, 2, 0 and 1 at the neighbouring offsets.

**Screening for a same-length table that names the slots is worse than useless,
and it is worth knowing by how much.** It offers `AdvancedOptions` -- the game's
options menu -- for the arena's 16 rows and `PowerSuffixes`, the `K`/`M`/`B`
number suffixes, for the bell's 7, and offers *nothing* for the one pair that is
real. Wrong twice, right never.

**Comparing keys is not the same question as comparing subjects, and the cheap
question was asked first.** A key sweep cannot see two repositories that describe
the same things and key them differently, and **that is where every family worth
merging turned out to be**: 92 of the 93 attack moves are a talent while sharing
not one key with the talent table; `FeatherRepo` is `OrionUpgradeRepo` plus
`PoppyUpgradeRepo` row for row; all 86 vials are already `BubbleRepo` rows. The
first version of the report called all three unrelated. **The maintainer said the
talents shared data, the measurement said otherwise, and the measurement was
asking the wrong question.**

**A shared name is a weaker claim than a shared key and is kept in its own
section.** A repository can name a thing it merely refers to: `AssetRepo` shares
a name with 28 others, because a picture is named after what it depicts. The two
sweeps' counts are never added together.

**The commonest relationship between two repositories is that one is already a
field of the other, and neither a key nor a name comparison can see it.**
`RecipeRepo`'s rows are `ItemRepo.recipe`; `CardRepo`'s are
`SpecificItemRepo.cardData`; four more sit inside `EnemyRepo`. **14 on 1.20d.**
Both sweeps call these a *subset*, which reads as *cross-reference, do not join*
-- exactly backwards, because the join is done. The overlap report has a fifth
kind, `already embedded`, found by reading the built rows rather than their keys,
and it moved 10 pairs out of three other kinds.

**What an embedded pair still owes a reader is the count of rows the carrier
does not reach.** Six of the 14 are complete. Where it is not, that number is
what says the carried repository must still be published on its own:
`TalentRepo` carries 92 of `ActiveTalentRepo`'s 93, and the 93rd is the whole
reason that file exists.

**A parent repository is added; nothing is ever removed to make room for it.**
The maintainer's rule. Every table a parent joins stays published exactly as it
was: a reader holding one key wants that table, and a consumer importing it by
name has to keep working. This task's first pass retired seven exported files and
all seven are back. `Repository.exported` and a `[retired]` accounting were built
to manage those removals and were removed with them -- under this rule the switch
can never have a user.

**Where the parent should have the plain name, the narrower table is renamed
rather than the parent given a worse one.** The old `TalentRepo` is
`TalentDetailRepo`, byte-identical in what it exports, and `TalentRepo` is now
the join. `ItemRepo` needed no rename: it already held the plain name and was a
sibling wearing it, carrying only the joins and nothing about what an item is.

**A join that loses a row is not a join.** `TalentRepo` reports every attack move
no talent is named after -- one on 1.20d -- rather than counting them, so a patch
cannot quietly detach a dozen and leave the export still looking joined. Because
nothing is retired, the move is still published by `ActiveTalentRepo` either way.

**The item trio keeps three files and gets no parent.** The maintainer's call,
with the parent built and the diff on screen. The three hold three different sets
of fields about the same 2,461 items, and `ItemDetailRepo` and `SpecificItemRepo`
**disagree in 408 places** -- 280 card display names, where the common block holds
the game's `DONTFILL` and the specific block resolves the real name, and 128
narrower types. Each of the three says what the others hold and which wins.

**A subclass embedded as a field needs `SerializeAsAny`, and the union is worse.**
Measured while the item parent existed, and it binds wherever a polymorphic row
is carried as a field. Pydantic serialises a field to its declared type, so a
stamp embedded as a `BaseItem` publishes five fields and drops its bonus, its id
and its stamp block -- silently, row count intact. Annotating the union of all
twenty instead validated **151 of 2,461 rows as the wrong member**, stamps
arriving as descriptions. The TypeScript type follows neither way: the interface
says `BaseItemModel`, so the repository publishing the rows in their own right
stays what a typed consumer imports.

**An unnamed column is addressed by the table and position it comes from, so it
may not be copied onto a repository that reads no table.** `PetRepo` was given
the breeding table's four `xN` columns and the unnamed-column guard refused
them: the developer question would have had no address to quote. They stayed on
`PetStatRepo` and only the named fields came across.

**A repository may be built and not written, and the retirement is declared and
checked.** `Repository.exported` is the switch. A repository that sets it needs a
`[retired]` entry in `export_differences.toml` naming where its rows went, and
the check runs both ways because a stale entry reads exactly like a live one.
**This needed a check of its own**: the fork comparison cannot see a file we drop
that the fork never had, so `MonsterRepo` -- 199 KB identical to `EnemyRepo`'s
`details` in 409 of 409 rows -- would have disappeared unremarked from the one
place a consumer looks.

## The wiki's own prose is read back -- decisions awaiting numbers

Three task branches were unmerged while this was written, so these carry no
numbers either. The architect assigns them at the merge.

**The prose we hold is 55% wrong, and that is the measurement the rest follows
from.** Of 261 values where either the wiki or our copy carries a paragraph,
**143 differ**; of 2,005 pages read, 843 differ in something. Uploading what we
held would have replaced what people wrote since with what they wrote before, on
more than half of everything anybody has written. The maintainer's worry was
real and one step further along than the question implied.

**The live read goes in its own file, and the old cache stays.**
`overrides/tables/wiki_prose.toml` is what the pages said when they were last
read; `wiki_pages.toml` keeps the 3.0 cache, the page titles and the equipment
sets. Two arguments, and the second is the one that decided it:
- `wiki_pages.toml`'s own header says nothing in this project writes it, and a
  scrape writing it makes that false for a file a person edits by hand;
- **reporting drift needs both sides to still exist.** A scrape that overwrote
  the older copy could say what changed once and never again, and the next run
  would have nothing to compare against but itself.

**Every note comes from the wiki itself and nothing falls back.** `prose.py`
reads a paragraph or a quest's note only from the live file. The older cache is
kept for the page titles, the equipment sets and the comparison, and its notes
are read by nothing: measured, the only prose it can still supply is **16 notes,
every one on a page that was read successfully and no longer carries it** -- so
a fallback does not fill a gap, it resurrects somebody's deletion. Dropping it
changes **2 exported pages**, `Game Message` and `Unmade Character`, neither of
which exists on the wiki, and both only lose a placeholder `|notes= `.

**A page that does not exist on the wiki gets no entry at all.** It is counted
apart -- 674 of 2,991 -- and writing an empty entry for it would claim somebody
had looked and found nothing to say, which is the one thing the absent/empty
distinction exists to stop. Same for the 23 redirects and the 289 pages that
carry no infobox of the kind they are about.

**Fifty pages per request, not one.** MediaWiki's own limit for an account with
no special rights. Reading every page this project writes is **49 requests**
instead of 2,438, on a wiki somebody else pays for, and the pause between them
is a second. Every page is cached on arrival, so a second run costs nothing and
a run that dies part way keeps what it read.

**Every value written is read back before the file is kept.** The renderer
produces the TOML, `tomllib` parses it, and every value has to come back
identical or the run stops and the file is not written. This is the
`str.strip("$$NEWLINE$$")` failure made impossible rather than watched for:
**290 of 290 values were then found again in the page they came off, byte for
byte**, including the 4 beginning with `N`, the 9 with `L` and the 34 with a
space.

**The wiki wins, and a removal is still shown.** Where the two differ the wiki's
version is kept -- ours is older by construction. The kinds are counted apart
because they are not equally worth a reader's time: 859 blank-against-blank, 22
template renames the wiki did across hundreds of pages, and then the 121 that
are somebody's writing -- 59 rewritten, 57 added, **5 removed**. The last is the
one that deletes a sentence somebody wrote, and it is printed in full.

**The other infoboxes carry no prose, measured rather than assumed.** 289 pages
exist and carry no `{{npc}}`, `{{InfoItem}}` or `{{InfoEnemy}}`. Of those,
`{{Boss}}` (6), `{{InfoDungeonEnemy}}` (23) and `{{SkillNode}}` (33) have **no
`notes` parameter at all**, and every one of the 128 `{{InfoStamp}}` and 28
`{{Fishingaccessory}}` pages has one and it is blank. Reading them would gain
**nothing**, so they are not read.

**41 quest names in `wiki_pages.toml` had lost their first letter, and nobody
knew.** The file's header claimed none of them was bitten; it had been checked
against the paragraphs and never against the `name` keys. `Eyexperience` was
stored as `yexperience` and matched no quest the game ships, so **11 notes
reached no page at all**. Repaired from the live pages, which is the repair route
the header itself names. Five rows name a quest neither the game nor the wiki has
any more and are left alone: there is nothing to check a repair against, and
guessing the letter is what the header forbids.

---

# The changelog pages, and what 3.0's reference actually is

**Measured 2026-09-04 against `../IdleonWikiBot3.0`, which is the tree the page
rule lives in.** `-master` has no `_getChangelogPath` at all, and its
`_changes/` tree is byte-identical to this one apart from line endings, so the
two trees disagree about the *code* and not about the reference.

**58 of the reference's 72 pages are empty shells.** 121 bytes of `div`
scaffolding and two headings, no rows. 3.0's upload gate --
`if len(new) == 0 and len(changes) == 0: return` -- sits *after* the file is
written, so it wrote 72 files and would have uploaded **14**. The
`exported/changes/*.json` beside them agree on all 72, with no disagreements.

**The reference cannot be reproduced, and that is a fact about the archive
rather than about the renderer.** Dating each page by searching every capture's
raw sections for its `before` and `after` strings: the `after` state is present
in **all 51 builds** uniformly, and the `before` state in **none of them**.
`BossDetailRepo` pins it exactly -- `wolfA` health goes 20000 to 30000, and
30000 is held only by the unlabelled pre-1.00 capture while every numbered build
has 60000. **We do not hold the left-hand build of any of the 14.** So the
honest count of reproduced pages is **0**, and what is comparable is the form.

**Matching the form is not the goal either.** The maintainer, 2026-09-04: *"It
does not have to be exact wiki text matching, we can make it better. We can add
more wiki templates if needed."* Three things the reference does that we do not
are recorded rather than copied: `{{ItemDisplay}}` (132 uses),
`{{patchnote/item}}` (59), and a bare space where we write `--` (719).

**The grouping cannot be ported, because the code that did it is gone.** Only
four models in the surviving 3.0 tree override `sortKey`, and `SpecificItem` --
the page with the twelve headings -- is not one of them. The same hole as
`exportWikiMult`. The three that survive are a field of the row
(`GemShopItem.section`), a field of *another* repository's row (`Recipe`, which
reads `ItemDetailRepo.Type`) and a constant string (`SlabItemSort`, `"Order"`).

## A row's kind is a field the model declares

`Meta.kind` names the field, exactly as `Meta.title` names the field a row is
called by. Declared on three models and undeclared everywhere else, where a
repository's rows are all one sort and a heading per row is no grouping at all.

- **All nine of 3.0's `SpecificItemRepo` headings are values of our `type`
  field** -- Card 280, Quest Item 113, Premium Helmet 93, Storage 50, Shoes 46,
  Pendant 41, Nametag 39, Ore 13, Event Item 1 -- so the reference's grouping
  comes back without anything being invented.
- The cross-repository lookup and the constant are **not** built. They are two
  mechanisms serving one model each, and the instruction was to see whether the
  field alone was enough first.

## A page is not a screen

Three things a reader tolerates in a terminal are wrong on a page somebody
publishes, and all three were on pages this project wrote.

- **No value on a page is cut.** `VALUE_LIMIT = 70` is right for the app and is
  a parameter rather than a module constant now, threaded through the eight
  helpers; `wiki-changes` asks for whole values. **The app's changelog is
  byte-identical**, measured over 76 files and 5,190 lines of report across a
  point patch and a world release -- only the timestamp differs.
- **No value on a page is JSON.** A container one side has and the other has not
  opens into its fields, and a whole list into its elements. On 1.19b to 1.20
  that removed **57 ellipses and every JSON blob** from the pages.
- **Nothing on a page is markdown.** A page note written for a terminal reaches
  a wiki as four visible asterisks and two backticks.

## Like for like, or the changelog is about us

**The maintainer, 2026-09-04:** *"We need to be comparing like for like.
Regenerate old models to be exactly the same so that comparisons are exact.
Comparisons should be the same between versions."*

**46 of the 51 captures are at format 3 and 5 at format 12**, so most pairs
cross that line, and `wiki-changes` was comparing them as recorded. Measured on
1.19b to 1.20:

| | at the time | re-derived |
| --- | ---: | ---: |
| pages written | 77 | **48** |
| field lines | 29,895 | **9,253** |
| lines that are `(no such field)` | **9,243 (30%)** | **11 (0.1%)** |

`ItemRepo` went from 1,740 lines to 151 and `TalentRepo` from 4,098 to 174, and
**29 whole pages disappeared** -- repositories that never changed and only
looked as though they had. So `wiki-changes` **re-derives whenever the two
format versions differ**, and says so; `--at-the-time` opts out. The terminal
`changelog` keeps `--rederive` as an explicit choice, because a report that
silently changes what it means is decision 165's lesson. A published page is the
case where the silent wrong answer costs more than the surprise does.

## Which repositories get a page is the maintainer's list

`overrides/layout/changelog_pages.toml`, hand-maintained, with the evidence per
entry. It is a decision about what to publish rather than a fact about the game,
and no measurement settles it.

**The maintainer, 2026-09-04:** *"We need to have a list somewhere of what repos
we want to compare, its most, but some should be excluded. ItemRepo perhaps
should not be directly compared and each sub repo should be."*

`ItemRepo` is the strongest case in the tree and was measured before it was
decided: `Item` has six fields of which four are joins, the repository declares
`sections = ()` so it reads nothing the game ships, and **1,726 of its 1,740
field lines on 1.19b to 1.20 belong to a repository that publishes its own page
on the same patch**. It does not generalise -- `TalentRepo` is 80% carried but
its `bonus` and `description` are 800 lines that live nowhere else, and
`EnemyRepo` is only 44%.

- **The rule for the rest is that a reader loses nothing.** Seven repositories
  are carried whole as a field of another's row with `Reader loses` of `--`, and
  three have every name that a larger publishing repository also has. Eleven in
  all, of 177.
- **Sharing keys is not sharing content**, which is why the 11 whole-key subsets
  are *not* excluded: `SlabItemSortRepo`'s keys are all item names and its
  `order` field is on no other row, and the reference published that page.
- `ActiveTalentRepo` stays, on the rule Task A68 kept it by: `TalentRepo` carries
  92 of its 93.
- **A name in the file that no repository has is refused**, because a repository
  renamed in the tree and not in the file starts publishing again in silence.

## The hub page is generated once and never edited

`Changelog/1.19` -- the page that links to the rest -- was written by neither
tree in 3.0. The only two strings there that build a `Changelog/...` title are
the two `_getChangelogPath` methods, and both append a repository name.

**It is one template call.** The live page is exactly
`{{Patchnote/display|1.19}}`, and `Template:Patchnote/display` asks
`Special:PrefixIndex` for the version's own subpages. The index is the wiki's
to build, so nothing here enumerates it and a page uploaded later needs no edit
to appear in it.

`wiki-upload --tree changes` writes it, first, so a run cut short by `--limit`
still creates the index its pages are reached through. It is **created and
never edited**: the text does not depend on the build, so an edit could only
undo an improvement somebody made to the page.

## A credential is read at the moment of use, from outside the clone

Three sources, and no argument carries a password -- a command line is in the
shell's history and in `ps`. `--username` names the account; `$IDLEON_WIKI_USER`
and `$IDLEON_WIKI_PASSWORD` answer per field; a TOML file fills whichever half
they left empty. A run that names a file outright gets that file, because a run
that says which file it means has said which account it means.

**The file is checked before it is opened**, on the two ways a secret escapes
rather than on who can read it:

- it may not sit **inside a git working tree**. `.gitignore` is the rule a
  person keeps, not the rule the next `git add -A` follows, and a published
  password cannot be unpublished -- the wiki keeps history and so does every
  clone. A `.git` that is a *file* counts, so a worktree is caught too.
- it may not be **readable by more than its owner**, where the platform says so
  in the mode bits. Windows does not use them, so that half is skipped rather
  than faked.

No message quotes a value, including a parse failure: an error naming the line
it choked on would put a password in a traceback.

## An upload asks twice, and the second time it knows the count

`--upload` says the run is not a dry run. The confirmation asks whether that is
still true **once the plan is printed and the number of pages is known**, which
is the moment the two questions differ: a run expected to write three pages and
about to write forty is a different decision. It counts what would be
*written*, not what was considered.

A run with nothing attached to its input cannot answer, and an unanswered
question about a public edit is a no; `--yes` is how an unattended run says it
meant to be one.

## The largest class is counted, and most of it cannot be attributed

`wiki-diff` named four mechanical reasons a reference line differs and refused
to classify the rest; Task A66 called those "the game moved" **by reading a
sample**. `wiki.settle` asks the archive instead: a value that differs between
two builds we hold was moved by the game, and one that is the same in all of
them has no evidence either way.

Of **2,583 unclassified lines at 1.20d**, 1,606 sit on a parameter line and can
be asked about. Over all 51 builds:

| | lines |
| --- | ---: |
| the game moved it, proven | **440** |
| never moved in any build we hold | **1,166** |

**The second is not "ours" and is not recorded as it.** 3.0's entity pages
predate our oldest capture -- its `EnemyRepo` wikitext is pre-1.00 -- so a value
the game changed before we were watching looks exactly like one we render
differently. The verdict is `unmoved in the archive`, which says only what it
knows. So "the game, in every case looked at" was a reading, and **27% is the
measurement**.

---

# One tree per kind of page, and the tree is told rather than guessed

**The maintainer, 2026-09-03:** *"Wikitext should be `wikitext/repo`,
`wikitext/changes`, `wikitext/logic` (when we get to that eventually)."*

The export wrote entity pages and changelog pages into the same directory and
told them apart by a leading underscore on `_changes/`. **That rule was
load-bearing and it was a naming convention.** A repository whose class name
began with an underscore would have stopped publishing with nothing reporting
it, and the uploader could only ever say what a directory was *not*.

```
exported/<version>/wikitext/
    repo/         one directory per repository, one file per entity
    changes/      <Category>/<Repo>.txt, the reference export's own shape
    _omitted.json, _uploaded.json    records about the export, not pages
```

## The tree is a value, not a path a caller inspects

`wiki.trees` holds the `wikitext` name, the `Tree` enum and `title_of`. The
uploader is handed `Tree.REPO` and asks the tree what to call what it finds.
**Which tree a file came out of is exactly what decides its title** -- an entity
page is its own title and a changelog page is `Changelog/<version>/<Name>` --
so a caller that did not say which tree it wanted could only guess. The
underscore rule is deleted rather than kept as a second guard.

## `logic/` is not created

Nothing writes it yet. `repo/` and `changes/` exist because a writer made them,
and **a directory that always exists and is always empty is a claim that
something writes it** -- the same failure as a plausible-looking value standing
in for a real one. `Tree` has no `LOGIC` member for the same reason: the name is
reserved by the decision, not by code that does nothing. When the logic writer
arrives it makes its own directory, as the other two do.

## The records stay at the top of `wikitext/`

`_omitted.json` and `_uploaded.json` are records *about* the export rather than
pages, and they do not move into a tree. This is not only tidiness:
`upload.sent_root` is `root.parent / "uploaded"`, so an uploader whose root
became `wikitext/repo/` would have relocated the sent-text cache from
`exported/<version>/uploaded/` to `exported/<version>/wikitext/uploaded/`, and
every page would have read as never-sent for one run. The uploader keeps
`wikitext/` as its root and walks `root / tree`.

## Measured 2026-09-04 at 1.20d, against the main checkout's data

The worktree holds almost no `generated/`, so the export was run with
`--sections-root` pointed at the main checkout's sections and compared against a
copy of the export taken before the move.

- **Paths moved and nothing else.** Compared by *(repository, published title,
  text)* rather than by counting: **2,898 entity pages**, none added, none
  missing, none whose text changed. Compared by *(filed path under the tree,
  published title, text)*: **19 changelog pages**, likewise -- so the shape
  below `changes/` is what was below `_changes/`, file for file.
- **The comparison against the reference export is unchanged to the line**:
  2,505 shared, 407 identical, 816 agreeing once the reference's own damage is
  set aside, 393 new, 107 missing, and every difference class the same.
- **The JSON export is untouched**: 782 files identical either side. `wikitext/`
  is not an archived artefact -- nothing under `core/store/` reads or writes it
  -- so `formatVersion` does not describe it, and this move does not bump it.
  A consumer reading the wikitext tree by path does see the change.

## Counts the brief carried that did not survive re-measurement

- **Nine repository directories, not ten.** `WRITERS` has nine entries; the
  tenth entry in the old listing was `_omitted.json`, which is a file.
- **`"wikitext"` was a path literal in four files and seven places**, not
  thirteen modules -- three in `core/cli/wiki.py`, one in `core/wiki/export.py`,
  three in tests. The other sixteen mentions are prose in docstrings and one
  import name. It is one constant now regardless, because the three tree names
  arrived with it.

# Where an item comes from -- decisions awaiting numbers

Another worktree was open while these were taken, so they are recorded without
numbers; the architect assigns them at the merge.

## A source records how it was named, not only what it is called

`SourceNamedBy` sits on every source, in the register `AssetKind.NamedBy` set.
An empty `name` is otherwise unreadable: 734 of the 887 that remain are sources
that never needed a name -- the anvil is the anvil, and "Recipe: Copper Bar" on
the Copper Bar page says the item back at a reader who is already there -- and
153 are gaps nothing in the game fills. A count that does not separate those two
says nothing at all, and the split was the substance of this task rather than a
by-product of it.

## `ignored_enemies` answers a different question and is not applied here

That list exists so `DetDropsRepo` does not credit a dungeon copy's drops to the
overworld monster: it answers *which monsters does a player farm*. `SourceRepo`
answers *where does this item come from*, and Grandfrogger, Snakenhotep, the
Summer Spirit, Bandit Bob and the two forges are answers to the second question
whatever the first says. All 129 rows are kept and all 129 are named from
`MonsterRepo`. The two repositories disagree on purpose, and neither is wrong.

## Five drop tables have no monster and keep their rows anyway

`GrasslandsBoss`, `Boss6`, `GiantMobzz69`, `BirchTree2` and `BirchTree3` appear
in `EnemyTableRepo` and in the sub-tables, and `scripts.MonsterDefinitions`
defines none of them. `GrasslandsBoss` is a near-copy of `wolfA` and `Boss6` of
`Boss6A` -- the same items at *different chances*, `CardsZ2` at 0.045 against
0.04 and `CardsZ22` at 0.0005 against 0.001 -- so naming them after the boss they
resemble asserts an identity the data denies. Nothing else names them: no map's
`enemy` field, no `BossDetailRepo` row, no `EnemyNavRepo` entry. The 75 rows stay,
marked `Unnamed`, because a boss really does drop those items.

## A handler is not a source, and blanking it loses nothing

The 467 `Code` sources quoted `scripts.ActorEvents_1._event_KILL` and its like,
65 distinct handlers over two mechanisms. `CodeGrantRepo` records the handler
against the same item and is exported, so the trace survives one hop away in the
repository that is *about* code grants, while the source shows what somebody
worked the handler out to be. A bundle id is not the same thing: `bun_r` is the
game's own name for something it sells, so it is kept and marked `Unnamed`.

## Resolving the actor id is not naming the handler

`scripts.ActorEvents_124` numbers a Stencyl resource and the game's own table
gives that number a name, so 87 of the 89 handlers resolve mechanically -- to
`StatManager2` 91 rows, `PixelHelperz14` 57, `PixelHelper8` 49, `PixelHelperz10`
38. **Printing those is the original fault one layer along**, and worse than a
blank, because a reader takes `Code: PixelHelperz14` for an answer. The resolved
name is *evidence*, and what is shown is a person's reading of the handler.

Two things do resolve outright and are derived rather than written. A
`scripts.SceneEvents_<n>` handler numbers a **map**, which the scene and map
tables name between them -- 16 handlers, no judgement needed. And the id itself
is a safe key: across 1.10 to 1.20d, 543 of the 683 resource ids in both keep
their name and not one is renamed, the 140 that move going from blank or a
compiler stub to a real name. So `code_grants.toml` keys on the number and
carries the name as evidence to check on every build, the way `randolist.toml`
carries a sample -- and a mismatch is reported and the entry dropped, never
carried into a page.

## Two agreeing signals name a handler; one does not

The evidence for what a handler is comes in three kinds: the event's own name,
the items it grants, and the body read out of the bundle. Two agreeing is the
bar, which names 34 of the 65 and leaves 31 alone. `_customEvent_TrapStuff`
grants eight Souls and nothing else does, so it is Trapping. `ActorEvents_623.
_event_2` grants 49 statues and its body calls `_customEvent_weeklyStuffs` on
`_UIinventory14`, so it is the weekly boss's shop -- and those 49 statues are
the `Statues` family row `WeeklyShopRepo` cannot expand. `_customEvent_OwlStuffz`
has only its event name and is left unnamed, because a plausible reading of a
symbol is still a reading of a symbol.

## `page` is written by hand and never derived

Only `overrides/tables/custom_sources.toml` fills it, 275 rows of 6,233. The wiki
writes an ordinary monster as `[[Crystal Carrot]]` and a skilling node as
`[[Mining#Drops|Mining Copper]]`, so deriving a page from a monster's display
name is right most of the time and publishes red links the rest, invisibly. Only
a person can say that a source is one page. 95% empty is the correct answer here
and not a gap.

## Identical sources collapse at the join, never upstream

The game's own tables repeat rows: `SubTableRepo` names a monster twice under one
table 30 times, `EnemyTableRepo` lists an identical drop 28 times, `CodeGrantRepo`
holds 174 identical grants. Each of those repositories is faithfully reporting a
table that really does repeat itself, so the fix belongs to the join that
multiplies them out and not to the reader that found them. 481 copies went; a
`SubTableRepo` repeat costs one source per item in the table it reaches, which is
why 30 upstream repeats produced 220.

## A repeated `(kind, reference)` pair is two claims until measured otherwise

All 482 pairs that survive the identical-copy collapse were classified before
anything was deleted, and **none is one fact counted twice**. 242 are one monster
reaching one item through two shared tables at two rates -- `Crystal2` reaches
`DropTable14` at 0.6 and `DropTable15` at 0.5, and both hold the statue. 158 are
two quests from one NPC. 16 are a monster's own drop list and a shared table it
also rolls onto, where the direct chance is two orders larger. The wiki's own
`detdrops` table lists the same monster repeatedly for the same reason.

## The task shops are read as worlds because the game says so

`TaskShopDesc` has six groups and the shop index is taken as a world index. The
evidence is the game's own text: one line of every shop reads "All <world> Mobs
respawn", and all six match `worlds` in order. A shop inserted mid-section would
rename every later one silently, so the alignment is a test against the build
rather than an assumption in a comment.

# What a changelog leaves out -- decisions awaiting numbers

Another worktree was open while these were taken, so they are recorded without
numbers; the architect assigns them at the merge.

## `Meta.hide` is declared by the model that owns the field

A repository whose row holds another model does not list that model's fields.
The held model declares its own, and the declaration binds everywhere it is
held: `Source.Meta.hide` reaches `SourceRepo`'s rows and an item's `sources`
alike, and a field cannot be shown in one place and hidden in another by an
oversight. The alternative -- each row model restating what it holds -- is the
same list in two places, and the day they disagree nothing says which is right.
`RowStyle.nested` is the plumbing: a field's held model is read off the
annotation, so a model in a list, in an optional or declared directly all reach
the same style.

## A hidden field is counted at whatever depth it was hidden

The guarantee `Meta.hide` shipped with is that a changelog cannot hide a change
silently. Extending hiding into nested models would have broken it, because the
row's count was over top-level fields only. The count now accumulates as the
lines are built, through a tally shared by every level of one row. Counting
again afterwards was rejected: it means writing the rule for what prints twice,
and two copies of that rule is how a count starts disagreeing with its page.

## A field is hidden for who it was written for, never for how often it changes

Provenance qualifies -- `Source.origin` exists so a wrong source can be traced
to the route that wrote it, and `Asset.named_by` says how we arrived at a
display name. Engine bookkeeping qualifies: `Asset.preload` is a flag in the
packer's manifest and moves when the packing changes. A derivation of another
field qualifies: `Asset.family` and `Asset.index` are the filename cut in two by
our own rule.

**"It changed a lot" does not.** 1,528 rows moving one field collapse into a
sentence that says what they moved and by how much, and that is the good
behaviour rather than the bad one. Hiding is what happens to a field a reader
has no use for; collapsing is what happens to a field that changed everywhere.

## A false boolean says nothing on a row that arrived whole

Such a row has no comparison to make, so what is written is what the row *is*.
A null, an empty string and an empty container were already left out on that
ground; a false is the same claim -- the absence of a property rather than a
fact about one. `Runtime: false` on a source nobody chose at run time reports
nothing. A `true` still prints, `0` still prints because it is a number somebody
chose, and a genuine true-to-false change is a comparison and goes down another
path entirely.

## A page may be excluded for who it is for, not only for what carries it

`changelog_pages.toml` took one reason: everything the repository holds is
already on another page. `AssetRepo` fails that test -- nothing else catalogues
the packed files -- and is excluded anyway, on a second reason now written into
the file's header: the page is not about the game. These pages are published on
a wiki about what a player does. The reason is narrow and is not a synonym for
"it is noisy", which the file still refuses: it is about who the page is for.
What a patch does to the art is section four's subject and it answers better,
matching on content rather than on byte length.

## An item's row is drawn with the wiki's own item template

`{{ItemDisplay|<name>}}` draws the picture the wiki files under the item's name
and links it. Three things keep it from asking for a picture that is not there:
only where the repository's own `names_from` says its rows are items, because
the wiki has no template for a monster and 52 ids are in both namespaces; only
where the game ships a display name, because nothing is filed under
`EquipmentHats141`; and only on the row heading, because a field's value is a
string and nothing declares whether it holds an item id, a monster key or a
sentence.

**A new item whose picture the wiki has not drawn renders as a red link, and
that is left alone.** Seven of eleven item rows had a picture on 1.20b -> 1.20c
and the four that did not were the new items -- so the page announcing an item
nobody has drawn is exactly where an editor should be told. Asking the wiki at
render time which files exist was rejected: it puts a network call in the path
that writes pages, on a wiki this application has twice taken down.

## A one-sided row does not write the name its heading already carries

Every renderer names the row above its fields, so a `Display name` line beneath
says the same words twice -- the same fault as a container line printing the
JSON its own children then repeat, one level up. The field the row is named by
is left out of a row that arrived or vanished whole, and **not counted**: it is
not hidden, it is shown, immediately above.

**The key is written and stays written.** The wiki's heading carries the name
alone, and two rows in one patch can share one: `Singed Nametag` arrived twice
on 1.20b -> 1.20c, as `EquipmentNametag42` and `EquipmentNametagReplica42`, and
without the key that page prints two identical headings with nothing to tell
them apart. The other three renderers put both in the heading and would not have
needed it, which is exactly the kind of difference that makes this a rule about
the field list rather than about one renderer.

**Only a one-sided row.** When the game renames something, that is the news and
both sides are worth reading, so it goes down the comparison path untouched.

## Where the keys are and where the names come from are two questions

`names_from` answers both at once: it says the keys are item ids *and* resolves
`display_name` from the shipped table. That is wrong for a repository which
resolves its own -- `SpecificItemRepo` is the answer to take where it and
`ItemDetailRepo` disagree on a name, 280 rows, and setting `names_from` there
would replace all 280 with the other repository's. So the narrower fact is
declared on its own, `keys_are`, and `Repository.key_namespace()` answers
however it was said. `SpecificItemRepo`, `ItemDetailRepo` and `ItemSetRepo`
declare it -- measured: all three are 100% keyed by item internal names, and
they were the only published pages that were and did not say so.

## A zero on a one-sided row is an absence, not a value

Extended from the false boolean on the maintainer's call, and it is the same
argument: a row that arrived or vanished whole has no comparison to make, so it
says what it *is*, and a stat the game left at zero is not part of what it is.
A new nametag was eight lines of `strength: 0` before its two real bonuses.
Everything falsy goes -- null, empty string, empty container, false, zero -- and
a string is a value somebody wrote, `"0"` included.

**A field that really moved to zero still prints.** `50 -> 0` is the whole news
of a nerf, and it is a comparison rather than a one-sided row, so it never
reaches this rule.

## A changelog does not cap a list

`ELEMENT_LIMIT = 4` wrote four elements of a list and a sentence counting the
rest. Removed outright on the maintainer's call: *"everything should be shown in
the patch notes/changelog, nothing should be hidden like this"*.

The measurement that made it indefensible: **a remainder of one costs the line
it saves**, and the element withheld is the *last* one. Eleven of the twelve
notes on 1.19 -> 1.20 were a companion's `chances`, five long, and the number
being withheld was the five-star chance -- the one a reader is there for. The
constant's own reasoning was about bulk appends, and it was sound about those;
it was applied to every list regardless.

**This does not contradict `Meta.hide`, and the difference is the whole point.**
A field left off a page is declared on the model that owns it, with the reason
written beside it and the count said on the page. A cap is declared nowhere,
reasoned about nowhere, and takes the last of everything. The page grew by 454
lines across the patch and nothing on it is now a sentence standing in for a
value.

## A list a row *has* is one value; a list that *changed* is an index at a time

The two are different questions and were being answered the same way. When a row
arrives carrying `chances`, nothing happened at index 3 -- the whole list is the
value, and writing it as six table rows labelled `[0]` to `[4]` labels five
numbers by their position in an array. It is now one line,
`1) 0.28 · 2) 0.35 · 3) 0.45 · 4) 0.57 · 5) 0.85`.

**Numbered rather than joined**, because the position is often what an element
means: those five are a companion's star tiers, and five bare numbers in a row
say nothing about which is which. **From one, not zero** -- `[0]` is an array
index and a reader counting through a list starts at the first. Separated by a
middle dot rather than a comma, because the values are decimals and `0.28, 0.35`
reads for a moment as one number cut in half.

When a list **changed**, the index is the news -- which element moved is the
whole of what happened -- so that path is untouched. A list of **objects** is a
table rather than a sentence and still opens into an entry per element.

## A field nothing declares is still given its words

`RowStyle.label` returned the raw key for anything the model did not declare, so
a page showed `levelReqToCraft` beside `Sell price`. Two things put a key there:
an archived export holding a field the model has since dropped, and -- the one
nobody had noticed -- **a repository whose rows are several models**.
`SpecificItemRepo` builds one of twenty by `typeGen`, `model_class()` is the
base, and the base declares five fields of the eighteen a helmet has. Most of an
item's row was never going to be labelled.

The derivation stays **sentence case**, matching every declared label beside it:
title case would put `displayName` and `display_name` under two different labels
for one field, which is the reason `words` gives for being sentence case in the
first place. `PLACEHOLDER` keys are still shown raw, because `x1` admits that
nobody knows what the column holds and "X 1" makes the admission look like a
name.

## A one-sided row writes nothing its headings already carry

Three fields name a row rather than describe it, and every one of them is
already written above it: the field it is **titled** by, the field it is
**keyed** by, and the field it is **grouped** by. On an item that is `Fudd Hat`,
`EquipmentHats141` and the `Premium Helmet` its table is headed with -- three of
the twelve lines the row had, all of them saying again what the reader has just
read. None is *hidden*: each is shown, immediately above, so none is counted.

**The cost is measured and it is small.** Dropping the key can leave two rows
looking alike, and on 1.19 -> 1.20 it does: 3 of 601 rows, all three a chat ring
the game shipped as `Bronze Div Ring` at 1.20 and renamed to Silver and Gold by
1.20d. Their `misc1` is empty, so the internal name really was the only thing
separating them -- which is the game's doing rather than the page's, and it is
three rows.

## A side that does not exist is written as nothing

`{{patchnote}}` strikes through whatever second parameter it is given, so a new
row's `--` rendered as a crossed-out `--`, which reads as `==`, on every line of
every new row. The maintainer's own answer: `{{patchnote|Sell Price| |1|0}}`.
Only the wikitext renderer does this -- the terminal, markdown and app show two
columns and `--` is the right thing in a column.

## The count of what was left out is for us, not for a wiki reader

`Meta.hide` counts what it leaves out so that a field cannot vanish from a
report silently, and that guarantee stands -- in the terminal, in the markdown
and in the app, which says outright that the model left it out. **The wiki page
does not print it.** A reader of a published patch note told "3 more field(s)
this changelog does not show" has been handed a fact about this project's
bookkeeping and can do nothing with it; the party who needs to know a field was
dropped is the party who dropped it.

The same distinction `_row` already draws about the internal name: the app shows
`Lucky Candle  (Quest111)` because a reader there is checking our own data, and
a wiki reader is not.

## A number is written positionally, everywhere

`1e-07` is the drop chance of a thing that falls once in ten million, and a
reader shown it is being shown the notation Python happened to print.
`core.wiki.values.number` was already the project's answer and its docstring
gives the changelog's own reason as the second of its two: *a reader comparing a
page against the last should see a number that changed rather than a notation
that did.* So the differ reaches across to `core/wiki` for it rather than
carrying a second copy -- one rule written twice is two rules, and the module is
a leaf that imports nothing but `decimal`.

## A container is opened wherever it is found

The fields of a row that arrived or vanished whole were opened once and no
further, on the ground that those fields are the deepest thing the archive
holds. They are not: a map's `layers` is a dict of dicts, and an enemy's `drops`
a list of objects. Those reached a page as `{"id": 0, "name": "Drawing", ...}`
-- 33 lines across three pages, and where the last unformatted `1e-07` was
hiding, because nothing formats a number inside a JSON dump.

Opened at any depth now. **A value a reader cannot use is not a shorter way of
saying it**, which is the whole of what the maintainer called disgusting about
these pages. A list of scalars is the one thing not opened: it is already
written on the line itself, numbered, and opening it as well would print it
twice -- the container-line fault this task began with.

## Three kinds of field are left off a page, and no fourth

Swept over all 42 pages of one patch rather than judged from the pages somebody
complained about: **4,826 field lines over 290 (page, field) pairs**, each with a
sample of what it actually says, because a field's name does not say whether a
reader can use it -- `Ui position` and `Defence` are both plausible names.

What goes:

* **what the engine needs.** A sprite's geometry, an attribute's container kind,
  a compiled handler and the block that calls it, a scene id, the token that
  picks which model to build.
* **what we wrote.** Which repository a bonus was matched in, which field it was
  read out of, whether a key or a phrase reached it and how far that is trusted.
  Claims about our own matching rather than about the game.
* **where a thing sits in a menu.** A companion's order, an upgrade's column, a
  tome's interface position. They move when anything is inserted near them.

What stays, and this is the harder half: **the unnamed columns**. `x1`-`x5`,
`D`, `K`, `S` are 760 lines, the single biggest group on any page, and every one
of them is real game data nobody has named yet. They keep their raw names
because a prettified "X 1" makes an admission look like a name, and they are
already the subject of `reports/questions-for-the-developer.md`. Hiding them
would bury the thing that report exists to chase.

## A container that opens into nothing is dropped, not dumped

Hiding every field inside a container left the line falling back to its own
value, and a container's own value is a line of JSON -- which is the thing the
opening exists to remove, put back by the mechanism meant to tidy it. It opens
into nothing exactly when everything inside was hidden, and the row's count
already reports those, so the line has nothing left to say and goes.

Found by re-rendering after the sweep and grepping for `{"` rather than by
reasoning about it, which is the only way it would have been found: the two
pages it appeared on were pages nobody had looked at.

## A row that says it changed still has to say what changed

Hiding a field can empty a row, and a heading with nothing under it says that
something happened and refuses to say what -- the fault `_new_fields` was
written to end, arriving from the other direction. A **changed** row with no
visible line is not listed on a page.

Measured on 1.19 -> 1.20: fourteen rows of 598. Eleven are tome lines whose
interface position moved, one is Sovereign Emperor's navigation, and two are one
portal's scene id seen from either side -- every one a change to something
already agreed as not about the game.

A row that **arrived or vanished** keeps its heading whatever else it has: that
it exists at all is the news, and `RoyalMaps` arriving as a game attribute with
every field hidden or empty has said the whole of what happened. The count of
what was left out still reaches the app and the terminal, which is where
somebody would go asking.

## A placeholder name is refused wherever a name is resolved

`DONTFILL` is the item table's name for all 278 cards, so `Source.item_name`
returned it to everything that asked -- the changelog, and the NPC pages that
publish a quest's rewards. It refuses the project's own `placeholder_names()`
now and asks the card's own row, which is where a card's name lives:
`CardsZ27` is `Z27` is `Verminous Card`. Checked before drawing them: 271 of the
273 have a wiki page and 252 an image.

The same rule reaches `RowStyle.name_of`, which already refused a name that was
the key spelled back. A placeholder is the same fault twice over -- it identifies
278 things at once, and it looks like a name while doing it, where the id at
least identifies one.

## A commit message is handed to git on stdin, never in an argument

Windows refuses to start a process whose command line runs past 32,767
characters. Measured against `git commit`, a single `-m` argument gives out at
**32,743** once the rest of the line is counted, and a release entry passes that
on its own: an entry built from a 733-line fragment is **42,774 characters** in
`RELEASES.md` and **83,468 bytes** as a commit message.

`git commit -F -` records the same bytes as `-m subject -m body` -- subject,
blank line, body, trailing newline -- because both run under git's default
`whitespace` cleanup. Checked by comparing the two commits byte for byte, and
the check stays.

The message is encoded UTF-8 here rather than handed over as text, which would
use whatever the machine's locale encoding is. Release bullets carry arrows and
em dashes, and `cp1252` has no character for an arrow; git reads a message as
UTF-8.

## A release applies all of itself or none of it

`release` writes three things -- the number in `pyproject.toml`, the entry in
`RELEASES.md`, and the removal of the fragments it consumed -- and then commits
them as one act. Every file is read before the first one is written, and any
failure between there and the commit puts all of them back byte for byte and
clears the index. What a failed release leaves behind is a tree the same command
can simply be run on again.

Bytes rather than text, for the restore: a read-then-write through text mode
rewrites the line endings on the way, and a file put back has to be put back
exactly.

**Undoing is safe because git moves the ref last.** Measured over every way the
commit can be refused -- a message too long for a command line, no committer
identity, a `pre-commit` hook that says no, a held `index.lock`, signing with no
key -- HEAD moves in none of them, so a refusal means nothing was recorded. The
one case outside that table is a run killed after the ref moves, and the
rollback covers it by comparing HEAD with what it was and reporting rather than
restoring.

A restore that cannot finish says which half happened. A held `index.lock` stops
`git reset` while the files themselves go back fine, and a tree half returned is
the state this exists to prevent.

The alternative -- leave the three files written and report what was written --
is refused. The tree it leaves still carries a number nobody has agreed to, and
the only thing that catches it is the dirty-tree check on the *next* release,
whose advice is "Commit or stash first": stashing there throws the release away
silently.

## A curve and its two arguments are one field, wherever the game writes them

Task A79 did this for `Bubble`; task A83 did the other six. **326 rows across six
repositories** whose function `formula.is_known` reads: `SpecificItemRepo` 128,
`ArcadeBonusRepo` 72, `PostOfficeUpgradesRepo` 72, `ChapterRepo` 20,
`GuildBonusRepo` 18, `DungeonPassiveRepo` 16. Every count is the same before and
after, and 7 of 177 exported files moved -- the six, plus `ItemRepo`, which
carries the stamp's block.

The reason is not tidiness: `x2` is a rate under `add` and an interval under
`intervalAdd`, so a coefficient named apart from its function carries a meaning
the game does not give it. **The wiki says the same twice**: `{{Bubble}}` takes
`|x1= |x2= |func=` and `{{stampdata}}` takes `|ftype= |x1= |x2=`, both keeping
the three together and naming neither coefficient.

**Three columns are gathered by a declaration, not by the repository.**
`held(x1=1, x2=2, func=3)` sits beside `column()` and says which positions a
nested model's own fields come from; `from_row` assembles it, and
`expected_width` counts those columns as required like any other. The
alternative was six repositories each building the model by hand after the fact,
which is the same edit written six times and forgotten once.

**`ChapterBonus`'s `x3`-`x6` are not the curve** and stay as they are, and
**Group C is not converted**: 3,196 rows across 52 repositories carry `x1`, `x2`
and upward with nothing naming a function, and calling one a curve is the
invented meaning the whole exercise refuses.

## `Scaling` is the curve, and `formula.Bonus` is gone

`Bonus` was a frozen dataclass whose own docstring claimed it *"attaches to any
model carrying func/x1/x2"* -- which is what `Scaling` is, except that a `Model`
can be a field, be diffed, be presented and be exported, and a dataclass held by
nothing can do none of those. **Nothing but its own tests ever imported it.**

`Scaling` took all four of its methods: `at`, `description`, `sample`, and the
effect substitution as `filled`, renamed because `render` already means *this
model, said in one line* and the two answer different questions. `formula`'s
`_number` became `number` for the one caller now outside it.

## `Meta.leaf` is not declared on `Scaling`, because the key does nothing

Task A83 was asked to settle whether a changed curve should print as one line
rather than three. It already does, and not because of this key: `SAID` in
`core/diff/subjects.py` gives `Scaling` a sentence, so the line reads
`approaches 60, half of it at level 100 (decay)`.

Measured rather than reasoned: the rendered line is **byte-identical** with
`leaf = True` declared and without it, because `Model.is_leaf()` is called by
nothing but its own two tests. Declaring it would have recorded an intent that
the next reader would take for a mechanism. **27 declarations across 26 models
are in the same position** -- written up with no number in
`.claude/tasks/meta-leaf-is-declared-and-read-nowhere.md`.

## A command asked for a comparison, so the comparison is re-derived

**Measured 2026-09-06 on `main` at format 15, renderer 3.** One re-derivation of
one capture is **144.2 s** -- extraction 108.1, export 11.9, deciphering 24.1 --
and writes ~124 MB. A pair is **~288 s and ~248 MB**. The same pair served from
the cache is **0.003 s**, against the **2.2-3.6 s** `build_changelog` already
spends reading four archived artefacts. So re-derivation is expensive exactly
once per capture per code change, and free every time after.

**A run that needs a re-derived pair re-derives it, says so, and carries on.**
Capturing 1.21 wrote a changelog whose own header said the two captures were
written by different shapes of exported data, said what that would misreport,
and printed the command that fixes it instead of running it. The document knew
what was wrong with it, knew the remedy, and published the remedy.

**Nothing re-derives that was not asked for.** The trigger is always a command:
`changelog`, `wiki-changes`, `update`, or opening a comparison in the app. There
is no sweep, no eager rebuild of the archive and no background job, and
`tests/test_rederive_is_asked_for.py` holds that by naming every call site.

## Staleness is asked of today's code, on both counters, in one place

Three surfaces asked three different questions. `wiki-changes` compared each
capture's **format** against the current one; `changelog` compared the two
captures' **renderer versions against each other**; `update` and the app asked
nothing at all. A pair could therefore be re-derived by one command and not by
another, on the same afternoon.

**A capture is behind when either counter differs from what this code writes**,
and `store.rederive.behind` is the only place that is decided. Asked of today's
code rather than of the other side, for the reason the cache is keyed the same
way: two captures written at format 12 compare equal to each other and are both
old, so comparing the sides answers a question nobody asked. An unstamped
capture is behind, because nobody knows what made it.

## The app builds the comparison you opened, and shows the bar while it does

*(The maintainer's call, 2026-09-06, over the alternative of serving the
at-the-time comparison with an offer to build.)* Opening a pair that needs
re-deriving and has no cache entry builds it there and then, showing the reason
for the delay and a live progress bar. Every view of that pair afterwards is
instant, because the cache answers in 0.003 s.

**The page drives the app's own command runner rather than the pipeline.** A
re-derivation inside the request handler would be a second route into the
pipeline that does not hold `runner.claim()`, so opening a page could interleave
with an `update` writing into `archive/` -- the one directory with no second
copy. The building page POSTs `changelog <old> <new> --no-markdown` to the
existing `/run`, which streams progress, holds the lock, and records the run;
when it exits the page loads the comparison it asked for. What the app runs is
what you would have typed, which is the property the runner exists to keep.

`--no-markdown` because filling the cache is what the page needs and writing 25
pages into the export is not something a page view should do.

## `--at-the-time` is the flag, and the mode it names is still reachable

`changelog --rederive` inverts: re-derivation is what the command does, and
`--at-the-time` is how somebody deliberately asks for the artefacts as each
capture recorded them. It is the name `wiki-changes` already uses and the mode
`store/report.py` already names, so one thing has one name. `--rebuild` comes
across from `wiki-changes` for the same reason it exists there: the counters are
assigned at merge, so a branch that has changed a model but not yet bumped the
format is otherwise served a cache built before that change.

`--rederive` is removed rather than kept as a no-op. A flag that no longer
switches anything reads as though it does.

## A superseded cache entry is removed by the rule that identifies it

`_stale` already says why a cached re-derivation cannot be served. That sentence
is now also the authority to remove it: the run that is about to rebuild a
capture removes the entry it is replacing first, **file by file, never the
directory at a stroke**, and reports what it removed. The cache therefore holds
at most one entry per capture.

That alone does not shrink what is already there, because no run will ever ask
for those entries again -- **755.1 MB of the 1,008.8 MB on disk on 2026-09-06 was
seven entries no run could serve**, at formats 6, 12 and 13 against a current 15.
`archive rederived` lists the cache with the counters that made each entry, and
`--prune` removes every superseded one without re-deriving anything. Removal is
not re-derivation, so it needs no bundle and costs no minutes.
## How much of a page this project claims is one question, not two

Whether a page carries the generated marker and whether it is written more than
once are the same decision. The marker's text is *edits here are overwritten*,
so marking a page the bot will never write again states the opposite of the
truth, and leaving the marker off a page the bot rewrites every run removes the
only warning an editor gets.

`Ownership` names the three that are real. **Owned** is marked and rewritten:
a data module, whose only author the bot will ever be. **Created** is marked and
written once: a version's changelog hub, one template call whose content does
not depend on the build. **Handed over** is unmarked and written once: a store
template, a display template, a module -- set up so nobody has to paste it, and
from that moment somebody else's.

The fourth combination -- unmarked and rewritten every run -- is a page the
project claims without saying so, and no caller can ask for it.

## A handed-over page is bounded by its namespace, not by the marker

The marker guard refuses to edit a page that does not carry the marker, and that
is what protects an article. A handed-over page carries no marker **by design**,
so the guard cannot be what protects one from being written by that path.

The bound is that nothing outside `Template:`, `Module:` and `Data:` may be
named as one. `core/wiki/handover.py` refuses any other namespace outright,
which is checked on the real folder rather than on a fixture: all 55 pages are
under those three today. The failure it exists for is concrete -- an article
named in the manifest, then `--overwrite`, and 69 KB of somebody's prose
replaced by a template call.

`--overwrite` itself is off by default and asked for by name, because after the
first write the page may carry an editor's improvement. The diff of what it
would replace is printed before anything is sent, so overwriting one is possible
and cannot be silent.

## An article is edited once, and the bot claims nothing by doing it

`wiki-edit-once` takes **one page and one file**, prints the diff, asks, and
writes with no marker and no record of ownership. It exists for one job:
swapping a hand-written table for a call to the Cargo-backed template that
replaces it, leaving the article's prose alone.

**It takes no list, and none should be added.** The whole safety of it is that
somebody typed out the page they meant and read what happens to it; a flag
taking fifty is the accident it exists to avoid with more steps between.

It is not `--adopt`, which stays as it was. Adopting takes a page over and
stamps the marker on it -- right for a page the bot should own, wrong for an
article, where it would promise readers that their edits will be overwritten.

A page that already carries the marker is refused here, because a one-off edit
to a page rewritten every run is undone by the next run and is a mistake about
which command to use.

## A wiki title cannot be recovered from a filename

`wiki/` names each file's page in `_pages.json` rather than deriving it. A title
holds characters Windows refuses, so `:` and `/` are written `_` -- and a space
is already `_` in a title. Three characters arrive as one:
`Template_TomeStore.wiki` is `Template:TomeStore`,
`Template_TomeTable_row.wiki` is `Template:TomeTable/row`, and
`Data_Talent_notes.wiki` is `Data:Talent notes`.

The manifest is data and a test holds it in step with the folder, both ways: a
file nobody has given a title to is a page that would silently never be
published, and an entry naming a file that is gone is a page that cannot be
written.
## `Meta.leaf` is gone, and a model says itself in one sentence only through `SAID`

*Unnumbered: another worker was live on `task-88-real-comparison` when this was
written. The architect numbers it at merge.*

The key meant *never decompose me; render as one value in diffs and JSON*, and
the import commit says what it was for -- a recipe change reading `5x Copper Ore`
on one line rather than an `{item, quantity}` tree. **It cannot be wired up as
declared, and that is measured rather than argued: 15 of the 27 models declaring
it have a `render()` that drops at least one field**, `Source.render` six of
them. Routing a diff through `render` would hide those with no declaration and no
count, which is the thing `SAID`'s own docstring refuses.

So the key, `Model.is_leaf()` and all 27 declarations are removed, and `META_KEYS`
no longer accepts `leaf` -- a model declaring it now raises, which is what stops
the next reader recording an intent and taking it for a mechanism. The behaviour
worth having already exists: `SAID` in `core/diff/subjects.py` holds a
hand-written sentence per model, and a model is in it only where that sentence
carries **everything the fields carry**.

## Where a name comes from is written on the field, and what has none is counted

**A field bound to a column by position has no name from the game at all** -- the
game gave it a number -- so every such name was chosen here, and until now
nothing distinguished one somebody measured from one somebody thought of.
`StampData` carried `material_cost_exponent` on a column the game uses as the
*base* of a power, in the same file whose docstring said nobody had worked four
of these out, and the two read identically.

The evidence is a `#:` comment on the field naming what reads the column: the
game's own function, the wiki template publishing it, or a property that holds
across every row. `core/tools/reports/named_columns.py` counts them --
**458 names on positional columns, 64 with evidence** on 1.20d -- and refuses
nothing. A census that failed the build would be answered by writing a sentence
rather than by taking a measurement, which is the failure it exists to catch.

## The confidence bands say what happened, and 0.9 was not two names agreeing

The report and the review page both described 0.9 as *"two independent routes
agree"*. Measured on 1.20d, **762 of the 763 rows at 0.9 had exactly one route
that produced a name**; the second route reached the row and said nothing.
`judge` treats that as corroboration deliberately -- a route that got there
another way and contradicts nothing is worth something -- but it is not
agreement, and a reviewer told it was will confirm faster than the evidence
warrants.

The band now says what it is, and the wording lives in `verdicts.BAND_MEANING`
because the report and the page had a copy each and had already drifted apart. A
save's length says which of the two it is: **exactly as long as the table** is a
real check, and **merely long enough** is a refutation test that never fires --
`TowerInfo` holds 93 against a 27-row table -- so the evidence now distinguishes
them in words.

## A table of groups has no name column

`named_rows` refuses a table whose rows differ in width. `StampDescriptions` is
three rows of 27, 44 and 57 -- one per stamp book -- and reading column 0 off it
called `save.StampLevelMAX[0]` *"+{ Base Damage"*: the first stamp of book A, on
a slot holding the whole book. **A real string, from the right table, at the
right index, and not what the slot holds.** Uniform row width is what separates a
table of rows from a table of bags, and it separated every right name in the set
from the only wrong ones.

The three were also turned down rather than deleted, because a rejection keeps
the name and nothing proposes it again -- and a slot somebody has ruled on stays
in the verdict table whether or not a route still reaches it. Without that, a
decision disappears the moment the route that raised it is fixed, and the split
reported no rejections on the run after the first three were made.

## A shipped column that holds an internal id is resolved to the word the game ships

`AnvilProductionInfo` opens with `CraftMat1`, so an atlas naming the slot after
it prints a token nobody reads. The id is resolved through `repos.names`, which
keeps the item and monster namespaces apart, **and refused where the id is in
both**: 52 ids mean one thing as an item and another as a monster, nothing about
an alignment says which namespace a column is in, and a fallback between them is
how the wrong answer gets in.

## A column that never varies is a different question from one that varies

Question 3 asked *what do these columns hold?* of every unnamed column alike.
**33 of the 175 hold the same value in every row** -- `ArcaneUpg` column 7 is `0`
in all 63 -- and the developer answers that in a word: reserved, or left over.
The value is now printed beside the position. It is not a sample and does not
belong in the internal copy with them, and it needs at least three rows before it
means anything: in a table of one row every column is constant.

## A test names its build once, in one place, however many things it reads

Task A77's rule -- *"tests are fine if they pin a specific version, but any
version is a no; these tests should skip if that version isn't on disk"* --
swept 170 tests that named no build. It did not reach a test that names a build
in **one of its two halves**, which is the harder shape to find and the worse
one to have: a test with no build named is wrong the same way every run, while a
test with two is right until the next capture and then wrong in a way that reads
as a data fault.

`tests/test_npcs.py` was that test. It checked the NPC sprite sheet's animation
names against the dialogue tables -- *"the claim this whole export rests on"* --
with the sheet taken from "the newest capture that still has its pak" and the
rows pinned to `1.20d`. It passed for as long as the newest capture *was* 1.20d.
Capturing 1.21 turned it red on `Wavey_Wayne`, 1.21's new NPC, who has a sprite
and a dialogue row and was extracted correctly on both sides.

**Measured 2026-09-06**, all four pairings of the two builds:

| sheet | rows | unmatched | |
| --- | --- | --- | --- |
| 1.20d | 1.20d | `questDisp` | passes |
| 1.21 | 1.21 | `questDisp` | passes |
| 1.21 | 1.20d | `questDisp`, `Wavey_Wayne` | **fails** -- what the code did |
| 1.20d | 1.21 | `questDisp` | passes, and should not |

Both same-build pairings pass, which is what says the fix is *the halves agree*
rather than *1.21 specifically*. The last row is the half of this that was never
going to be caught: with the pin **ahead** of the sheet, an NPC the game had
dropped would have gone unreported and the suite stayed green. Only one of the
two ways to disagree is loud.

So: **one name, in one module-level constant, read by every half.** Two names
that have to agree are a defect waiting for the next capture, and nothing in the
suite can enforce their agreement. Moving the constant forward is a deliberate
edit with the assertion re-checked, which is what 77 wanted from naming a build
in the first place.

**The sweep says the suite is otherwise uniform.** Of **37 tests whose colour
depends on this checkout's own data**, **35 name a build and do not follow**,
**1** parametrises over every archived capture and names each in its own test id
(`test_export.py`'s registry check, which carries the `archive` marker and is
deliberate), and **1** did both -- the one above. There is no second instance to
find.

**Each half skips for its own reason, and the reasons are not the same.** The
sheet comes out of the archive, which is committed with its bundles and paks, so
a named build is present in any checkout including a fresh worktree; it skips
only where the capture, the pak, or the match between them is missing. The rows
come out of `generated/sections/`, which is regenerable and routinely absent, so
that half skips through the same `NOT_EXTRACTED` wording the rest of the suite
uses -- which is what puts the build's name in the run's closing summary.

## The game's author answered, and an author is a fourth kind of evidence

**245. `developer` outranks every other evidence kind, and is the only one that
may correct a name.** `rule`, `function` and `content` are readings of the game's
own code; `developer` is the person who wrote the table saying what they put in
it, and it is recorded in `docs/developer-notes.md` verbatim. It is the only kind
that can overturn a `rule`: a rule's name is the game's word for what *reads* an
entry, which is not always what the entry is. `Research[32]` was `UpgCost` from
the rule that reads it and is the order the sushi upgrades are listed in -- 45
entries, a permutation of 0 to 44, against a `SushiUPG` of exactly 45 rows. So is
`Research[43]`, which was `ArmoryUpgCost`.

On a model field the same distinction is a `#:` line opening with *The
developer's notes*, counted separately by
`core/tools/reports/named_columns.py`: **543 names on positional columns, 135
with evidence, 68 of them the author's own.** Both are evidence and they are not
the same evidence, which is why the report prints the line rather than ticking a
box.

**246. A model shared by four tables cannot carry a per-table answer.**
`TieredUpgrade` was one model over `ArcaneUpg`, `ArmoryUpg`, `GrimoireUpg` and
`UpgradeVault`, and its own docstring gave the reason to expect trouble: the same
unknown was three separate questions about three real tables. The author answered
them differently -- column 3 is `Cost TYPE` in two, `Filler` in a third, and
`GrimoireUpg` is not covered at all -- so one field would have to be right about
all four and cannot be.

The seven columns that mean the same thing everywhere stay on the base; the three
that do not are on a subclass per table, and the repository declares which it
builds. **`model_class` is overridden to return it**, because the generic
parameter says `TieredUpgrade` for all four and anything asking the repository
what its rows are -- the TypeScript export, the unnamed-column sweep -- would
otherwise be told the base and attribute `GrimoireUpg`'s three unanswered columns
to every table.

**247. `filler` is an answer; "I do not remember" is not.** The author writing
`filler` against a column says nobody need look again, which is better
information than `x7` and is recorded as a field called `filler`. The author
writing *"none of these were used, they were gonna be for elemental
resistence"* and then *"huh i guess i went with something else"* is not an
answer, and `Titans` columns 5 to 8 stay unnamed and stay on the developer list.
Our own measurement -- all four are `1` on all 35 rows -- corroborates the first
half of that and settles nothing.

**Where the values argue with the word, both are kept.** `ButtonTasks` column 4
is called `Filler` and holds `0` on 35 rows and `1` on 22; `Occurrences` column 5
is called `unused` and holds seven distinct values. The maintainer's call was to
take the author's word, so both are named `filler` -- and the measurement is
written on the field beside the name, because a reader who sees only the name
cannot tell those two from the fillers that really are constant.

**248. `ButtonTasks` is a curve, and two of its three functions already existed
under other names.** `exponent`, `linear` and `step` were three words no branch
of `ArbitraryCode5Inputs` answered to, so the table kept a base, a function name
and a coefficient as three separate fields. The author's notes write all three
out as formulas, so they are `models/formula.py` branches and the three columns
are a `Scaling` like every other curve in the game.

**`linear` is arithmetically `bigBase` and `step` is `intervalAdd`.** They are
registered separately anyway, because the table writes those words and a lookup
that quietly answered to a different name would hide a real difference the day
the game introduces one. Their argument is **total button clicks and not a
level** -- `at(40)` is the target after forty clicks -- which is true only of
these three, and `ButtonTasks` is the only table in the build that writes them.

**249. A sprite is written at two pixels to one, and that was never a resize.**
The wiki has held these animations at two since 2024 and the bot wrote them at
one -- `Crystal Candalight Idle.gif` is 84x108 there against 42x54 written, and
four more sampled are exactly 2.00 on both axes. The step that closed the gap was
done by hand between the script and the upload and never written down, so it is
the bot's now.

**It was not a doubling of the finished file.** Measured over the 2024 set: every
`Idle` and `Walking` frame is one solid colour in two-by-two blocks and **every
`Death` frame is not** -- their fade dissolves a single pixel at a time, which
only happens where the art was already at two when the fade was composited over
it. The script that wrote them has no `resize` because it never needed one.

**Nothing shipping can be read at two.** No build this project holds carries art
at that scale -- 0 of 18,454 assets on 1.21, and 0 on each of the other 51 -- so
nearest-neighbour doubling is the only route, and the fade cannot be reproduced.

**The sizes will not match the 2024 files, and are not meant to.** That script
took one bounding box over every frame of a sheet and then cropped width only per
animation; ours crops both axes per animation and pads by a pixel, which is a
choice `sprites/animate.py` argues for. So twice our Candalight idle is 88x96
against the wiki's 84x108 -- four wider from the padding, twelve shorter because
our idle does not carry the death animation's height. **Exactly twice what the
bot wrote yesterday** is the check that can hold; matching a number from the tool
this replaced is not.

**250. The scale is applied last, and both writers apply it.** `_fade` takes
pixels away on a four-by-four grid, so scaling before it leaves that grid four
output pixels across and scaling after leaves it eight. Eight is wanted: the
masks the 2024 files were faded with repeat every ten output pixels, and a
dissolve finer than the sprite's own pixels reads as noise. Scaling last also
makes **every block of every written frame one colour** -- 7,845 frames of 718
animations, checked whole rather than sampled -- which is the only thing that
says the filter was nearest and not an interpolating one.

**The NPCs are cut by their own code** and never reach `animate.write`, so the
scale is a function both call rather than a step inside one. One command writes
both trees, and a reader opening `images/` should not have to know which folder
is the exception.

## Derivation is a pure function, and nothing in the project said so

**Re-deriving one bundle twice gives the same four artefacts, and there is now a
standing test that says it.** Task A88 made every surface re-derive on demand and
all of it rested on this; nothing stated it, so the same class of defect was
found twice in two different passes -- once in the GIFs, traced to an unseeded
`randrange`, and once in rule rendering -- and treated both times as belonging to
the pass. Measured on 1.20d across ten hash seeds: `manifest.json`,
`assets.json` and `data.json` are the same bytes at every seed and always were;
`rules.json` came out two ways, five seeds each, differing in **exactly one rule
of 1,497**.

**A determinism test has to derive in two processes.** Python seeds its string
hashing once per process, so the order a set yields is fixed for the life of one
and differs between them -- which means two derivations inside a single pytest
process agree whether the code is a function or not. Written the obvious way, the
test that exists to catch this is green against it.

**The order a set yields is not an order, and a pass choosing a best candidate
breaks its ties on the candidate itself.** `logic/values.py:_candidates` collects
every complete operand at every level and answers with a set, which is right --
the same operand is reached many ways over and that is where it is collapsed.
`_next_value` then scanned it keeping `saved > best`, so two equally-worthwhile
values were separated by nothing but how their text happened to hash.
`DungAction.SwitchActivated` holds two of exactly that shape, and `_value` and
`_value2` swapped between runs. The archive stores deciphered logic as text, so a
comparison reports that as the game having changed it -- the distortion
re-derivation exists to remove, arriving from inside re-derivation.

**The suspect both findings named was not the cause and is not a defect.**
`simplify_hoists._repeated_reads` ends `sorted(found, key=len, reverse=True)`,
which is not a total order. Its input is a list built from a dict built from a
list, Python's sort is stable, and the whole chain is a function of the rendered
text: ten seeds, one answer. Making that sort total would change which of two
equal-length reads is hoisted first and move rendered text with nothing measured
saying it is wrong, so it is left exactly as it is.

## A cache entry appears whole or not at all

**A run builds into a sibling of the entry and takes the entry's name by
rename.** `generated/cache/rederived/<hash>.building-<pid>-<n>` becomes `<hash>`
once it is complete and stamped; whatever is at the name is renamed aside first
and removed afterwards, a file at a time. Two runs building one capture is the
ordinary case and not a rare one -- the app's run lock is the app's alone, and a
`changelog` typed in a terminal neither takes it nor is seen by it -- and built
in place the entry is whichever file each run wrote last, which `complete` and
`stale` both pass and nothing detects.

**A lock is the worse fix and was not taken.** The second run would wait five
minutes or refuse, and refusing is what the page offering the comparison exists
not to do. A rename costs nothing at 124 MB, every run's work is whole whether or
not it ends up at the name, and the loser's build is removed rather than mixed
into the winner's.

**Removing what is there before the rename is the tempting wrong answer.**
`remove_entry` walks 124 MB one file at a time, and for the whole of that the
name holds nothing -- so a reader arriving during it is told the build is not
cached and starts its own 145 seconds, which is the wait the cache exists to
remove.

**Neither rename can be made atomic with the question in front of it**, so the
swap retries for three seconds. Two things make it lose and both were seen:
another run taking the name in the same instant, and -- on Windows, where a
directory holding an open file cannot be renamed -- a reader part way through the
entry being replaced. A build that cannot take the name after that says so and
stays where it is, whole, under its own name.

**An entry is named by a bundle's short hash, and nothing else in that tree is.**
Twelve hex characters hold no dot, so a directory whose name has one belongs to a
run rather than to the cache, and nothing serves, counts or prunes it. Nothing
reclaims one either: the pid in the name may belong to a run still going and pids
are reused, so `archive rederived` lists what is left and removing it is a
person's call.

## Which template a published number takes is a property of its field

The wiki has two number templates and they cover each other exactly.
`{{Numdisplay}}` writes `3 E35` with the full figure in a tooltip;
`{{Chancedisplay}}` writes `1 in 500 M` where the other writes `2 E-9`, and takes
the notation the other refuses. Neither is right everywhere.

**A rule that reads the value cannot choose between them.** A `0.5` meaning half
a level published through `Chancedisplay` reads `1 in 2`, and a quantity there
reads `1 in` its own reciprocal. Both are wrong and both look like answers. So
the choice is looked up by field, in `overrides/wiki/number_templates.toml`, and
the value is never inspected to make it.

**A field name is not enough on its own either, and that is measured.**
`ArtifactRepo`'s `Base find chance` runs to 1,500,000,000 and `DiscoveryRepo`'s
`Chance` to 60,000,000; neither is a probability, and a rule reading the word
*chance* would publish `1 in 6.7 E-10`. An entry names the repository as well,
and a field of the same name on another page is a separate entry.

**A field nobody has written down is published exactly as it is.** The
alternative is a default that guesses, and a guess here is a wrong number on a
public page rather than an error somebody can see. `plain` is written down all
the same, for a field that looks like it wants a template and must not have one:
the entry is where the reason lives.

**The list is as long as it has to be and no longer.** Over every consecutive
pair of the 52 captures, 50,693 numbers reach a changelog page under 825
(repository, field) pairs, and 140 of those ever reach 1,000 -- which is where
`Numdisplay` starts abbreviating. Below a thousand it writes the digits, so a
field that never gets there renders the same wrapped or not.

## Three significant figures can publish a change as no change

`Module:NumberFormater` keeps three significant figures and rounds up, so
261,725 and 261,410 both come out `262 K` and 10,000 and 9,999 are both `10 K`.
On a changelog line that is a field which changed, published as a line saying it
did not -- and the tooltip carrying both exact figures does not fix it, because
the visible text says nothing happened.

Measured over every pair: **50 of 1,548 changed numeric lines**, and every one is
a price or a level -- 32 sell prices, 17 recipe sell prices, one `Max level`.
All three are written plainly for that reason, which is the answer task A108
reached for the arcade shop from the other direction: right for a bonus you read
past, wrong for a price you save up for.

**The check is the template's own arithmetic, in Python.** `wiki.numbers.readable`
reproduces it and was verified against `{{Numdisplay}}` itself over 100 values
from 1e3 to 1e24: the two group values identically. Only whether two values group
together carries any meaning -- the strings it returns are not the wiki's text.

## A negative exponent is the one thing a number template refuses outright

Re-measured after task A108 rewrote `Module:NumberFormater` from the game's own
display code, `{{Numdisplay}}` no longer destroys small numbers: `0.001` renders
`0.001` and `0.000000002` renders `2 E-9`. What it will not take is scientific
notation with a negative exponent, or a negative mantissa with any exponent --
`2e-09` and `-2e33` both produce `<BAD NUMBER>` **and file the page under
`Category:Error Template NumberFormater`**. It shows no message, so a page that
hits it looks fine to whoever published it.

**So a value is handed to a template written out in full, whatever its
magnitude.** `wiki.values.reading` falls back to `2x10^33` at both ends of the
scale, which is this project's own notation and no template parses; it is read
back and written positionally at the point of wrapping. That makes the refusal
unreachable by construction rather than by a range check that the next patch
walks past.

## A section stored the other way up has purposes where another has columns

An ordinary section is a list of rows and a row is a list of columns, so column
12 says the same thing on every row. Four -- `NinjaInfo`, `Research`, `Spelunky`
and `EmperorBon` -- are a list of **purposes**, and each purpose is a whole table
of sentences: `NinjaInfo[38]` is 35 summoning bonuses and `NinjaInfo[38][0]` is
one of their descriptions. "Column 33" is not a column of anything.

**The section says which way up it is and the reading follows.**
`transposed = true` on the block, and a reading writes `index` where an upright
one writes `column`. `covers` is then counted inside that one purpose, so the
checked-not-asserted property holds unchanged: a patch that adds rows carrying
the mark moves the number and the reading is refused.

**A mark in a transposed section can never be said from its own row, and that is
structural.** In an upright section a `}` can be a number sitting three columns
along, which is what `presentation` means. A transposed row *is* the sentence:
there is no row of numbers beside it to point at. So all 151 marks across the
four are `unsayable`, and an entry claiming otherwise would be reading a number
out of a string.

**Fourteen of the twenty purposes carrying a mark are identified by nothing.** No
rule in the rendered logic reads them and `overrides/names/section_indexes/` does
not name them, so their entries say that and no more. Guessing from the shape of
the contents is what the naming file exists to keep out.

## A question nobody can derive still belongs in the document that asks it

Every question in the developer report is derived by sweeping the models and the
bundle, which is why the file says *do not hand-edit* and why it can be re-taken
on any build. That is the right design.

But some findings are not about a column of a table and not about a slot of a
save, and nothing in the bundle holds the answer -- what `Qindicator6.png` means
is a picture's meaning. No sweep can raise those, so they sat in task briefs,
where nobody sends them.

**They are written by hand in `overrides/tables/written_questions.toml`, and a
regeneration keeps them.** One section of their own at the end of the report,
headed as hand-written, so a reader can tell which questions the code found and
which a person added. **Every entry says why it cannot be derived**, and is
refused without it: otherwise the file becomes where a derivable question goes to
stop being re-taken on the day the code could have found it.

**A report's build is the build it read.** The default was a version number
somebody typed once, so a run that named none measured the newest build and said
it was measuring a patch two releases back. It is now the newest build with both
extracted sections and exported logic, worked out rather than written down, and
refused outright when there is none.

## A residue bound counts a shape, so it moves when the shape does not

`engine-namespace` flags a method called on a one-or-two-character receiver. The
bound was `<= 6` and is `22`, and the whole of the increase is two functions that
had no rules at all until the dispatch key became the parameter the branches
test: `GrowImgInstREAL` went from 0 rules to 24 and `mapToList` from 0 to 1.

**Every one of the 22 was read before the bound moved.** The receiver is the
enclosing function's own parameter in 20 of them -- `AdjustImgInst(t, i)` calls
`t.set_scaleX`, `GrowImgInstREAL(e, i, n, s)` calls `e.get_width` on the image it
was handed -- is assigned in the rule body in `createPolygon.MbsWireframe`, and
in `mapToList.keys` is the `var i = []` the function declares above the branch.
None is the thing the category was made for: a receiver bound to nothing
anywhere, `c.getCurrentSceneName()` with no `c` in sight.

**A count cannot tell those apart, so the functions are named as well.** A
seventeenth `GrowImgInstREAL` origin key would fail the count and be fine; a
receiver nobody has read, in a function nobody has looked at, would pass a count
raised for it. The second assertion lists the seven functions whose receivers
have each been placed, and a new name in that set is the signal.

## `tables/` against `wiki/` is settled by what could contradict the file

Both hold something a person wrote down, so "hand-written" does not separate
them and the folder rule was inconsistent for as long as `wiki_pages.toml`,
`wiki_prose.toml` and `wiki_bonus_tabs.toml` sat in `tables/`.

**The question is what would make the file wrong.** The bundle can contradict a
table of cauldron bonuses; nothing in the game has an opinion about which tab a
bonus is shown under, what the wiki's pages say, or which template a published
number goes through. The four are in `wiki/` and `tables/` is again what its
line claims.

## The question list is three modules and one of them is the document

`questions.py` was 1,643 lines against a cap of 400. It is one document -- eleven
kinds of question, one vocabulary rule that outranks all of them, two renderings
-- so it does not split into unrelated halves.

**It splits along the shape it already had.** `question_finders.py` is the ten
sweeps, each over one thing, each returning records and no text.
`question_renderers.py` is the sections, each turning what a sweep found into the
game author's own words, with `check_vocabulary` at the top of it rather than
1,400 lines from most of what it guards. `questions.py` is the order of the
sections, the two documents and `main`.

**Two of the three are still over the cap, and stop there on purpose.** Cutting
further means grouping the sweeps by what they read, which is a division the file
does not already make and one a reader would have to learn. The standard's own
sentence is that the split follows what the file already groups.

**The four roots stayed in one module and are read through it.** `questions.py`
says `finders.SECTIONS`, never `from ... import SECTIONS`: a second binding is
how a run points half of itself at a fixture tree and publishes a document about
two builds at once.

## A narrative marker is a register fault, and three kinds of it are not

Sweeping the package for first person, past-tense discovery, decision numbers,
task numbers and dates takes 148 first-person occurrences to 11 and 69
past-tense ones to 6. What is left is not residue, and a later sweep that
"finishes the job" would be making the code worse. Three kinds are exempt.

**A word that names an identifier.** `ts_values.py` documents its tuples as
`(theirs, ours)` because the field beside them is `only_ours`, `compare.py` and
`prose_drift.py` take an argument called `ours`, and `talent_names.toml` keys its
entries on `ours`. The prose is naming the code and has to spell it the way the
code does.

**A quotation.** `weekly_shop.py` quotes the developer's own note -- *"Do we get
a literal item in our inventory"* -- and a quotation is evidence. Rewriting one
is falsifying it.

**A date on a measurement.** A number that will drift wants the day it was
taken: how long a re-derivation runs, what the re-derivation cache held, when a
recording was made. The standard forbids saying *when a decision was made*, which
is a different thing, and `overrides/*.toml` keeps its dates outright.

**The rule that decides the rest is the standard's own**: the rule that still
binds stays and the story of how it was found goes. *"`intToWiki` filtered,
which meant a field nobody had thought to list changing was invisible"* is
history; *"a filter that drops hidden fields makes a change to a field nobody
listed invisible"* is the same fact as a rule, and it is one sentence shorter.
