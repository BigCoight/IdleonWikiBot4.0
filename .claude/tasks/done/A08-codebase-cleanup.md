# Task A08 — Split `cli.py`, then clean the codebase

**DONE, 2026-08-26.** All three phases landed. What follows is the brief as
written; **"What it came out as" at the foot of this file records the outcome,
including the four places where the brief's own measurements were wrong.**

**Absorbs Task A02 (decision 94). Unblocked** — Tasks A03, A04 and A06 all landed,
and Task A02 was the only thing left in front of this one. Rather than spawn a
worker to do 02 and a second worker to read the same codebase again and sweep it,
this task does both, in that order.

**Step one: `.claude/tasks/done/A02-cli-package.md`, verbatim.** `cli.py` is 848 lines
and `build_parser` is most of it. Land the package split, green, as its own
commit on your branch.

**Step two: the directory collapse**, the section immediately below. It moves
every package and rewrites every import, so it goes before the sweep rather than
after — a sweep landed first would simply be re-diffed by the move.

**Step three: the sweep**, the rest of this brief. Do not start it until steps
one and two are green. Its whole premise is that the structural work has landed.

**Task A16 landed on 2026-08-26** and added `archive relabel`, `archive forget`,
`release`, the image export and the re-derive path -- so `cli.py` is larger than
this brief's original measurement and your split must carry all of it. Re-measure
before you plan the split.

This is the sweep that happens
*after* the structural tasks land, not instead of them. Running it first would
re-do work those tasks are already scoped to do, and running it during them
guarantees conflicts in the same files.

The maintainer asked for a full codebase-wide cleanup and refactor on 2026-08-25.

## Collapse the root directory into one package — decision 102

**Run this when nothing else is in flight**, and do it first, before the sweep.
It renames 722 import lines and moves every package, so any branch open at the
same moment conflicts with all of them. Check `git branch` before you start; if
anything but `main` carries unmerged commits, stop and say so.

### The measurement that shaped it

The root holds **26** entries, 19 of them directories -- it was 25 before Task A16
added `cache/`, so it is growing. The maintainer's first instinct was to group
the data directories, but measured, that saves **3 of 26**:

| Group | Entries |
| --- | ---: |
| Python packages -- `app diff export extract logic models repos store tools`, `cli.py`, `tests` | **11** |
| Generated -- `exported sections cache __pycache__` | 4 |
| Config -- `pyproject.toml pytest.ini requirements.txt requirements-dev.txt` | 4 |
| Committed data -- `overrides templates changes` | 3 |
| Docs -- `docs README.md RELEASES.md` | 3 |
| The archive | 1 |

The overwhelm is the nine packages. Nothing meaningful changes unless the code
moves, so the code moves.

### Target

```
idleonwikibot/   app diff export extract logic models repos store tools
                 cli.py templates/ __main__.py
tests/  docs/  overrides/  changes/
archive/         the one thing that cannot be rebuilt from anything
generated/       exported/ sections/ cache/
README.md  RELEASES.md  pyproject.toml  pytest.ini  requirements*.txt
```

26 entries -> **12**.

**`archive/` stays at the root, and is not folded in beside the regenerable
directories.** Every comment in `.gitignore` turns on that distinction, and
decision 50 rests on it: `generated/` can be deleted at any time and rebuilt from
the game, `archive/` cannot be rebuilt from anything and is the only copy there
will ever be. Putting them under one parent invites exactly the mistake the
layout should be preventing. The structure should teach that difference, not
blur it.

### Why one package and not `src/`

Three routes were considered; the maintainer chose this one, 2026-08-26.

| | Route | Rejected because |
| --- | --- | --- |
| 1 | `src/` + `pip install -e .` | Needs a `[project]` table, contradicting `pyproject.toml`'s own first line. Adds a build backend, an editable install that can go stale, and a setup step every fresh clone must remember. Its failure mode is intermittent and shows up far from its cause. |
| 2 | `src/` + a root shim patching `sys.path` | Zero setup, but a file that exists only to work around the layout. |
| 3 | **One package at the root** | **Chosen.** |

The counter-intuitive part, and the actual reason: **route 3 needs no install step
at all.** `python -m idleonwikibot` works from the repo root because `-m` puts the
working directory on `sys.path`. The option with the most churn has the *fewest
moving parts*.

It also stops claiming nine generic top-level names -- `export`, `store`,
`models`, `tools` -- in a shared namespace. Measured: nothing in site-packages
collides today, so treat that as a tiebreaker and not as a reason.

`src/idleonwikibot/` was not chosen: it is a wrapper around a wrapper.

### The churn is high-volume and zero-risk

722 import lines change, and every one is verified for free -- a missed import is
an `ImportError`, caught by `mypy --strict` over 310 files and 553 tests. There is
no class of subtle survivable mistake here, which is precisely why the volume is
acceptable. Do not hand-edit them; write the rewrite, run it, and let the tools
find what it missed.

**The unverified half is where the care goes.** There are **96** references to
`python -m cli` across 39 files, 17 of them in `.claude/prompts/`. Nothing tests a
document. A stale prompt hands a future worker a command that no longer exists,
and it will be believed. Grep for `m cli ` and account for every hit -- that count
is an acceptance criterion, not a hint. *(Measured at execution: 110 across 40
files, plus 16 to `python -m tools.X`.)*

**Add `idleonwikibot/__main__.py`** so the command is `python -m idleonwikibot
update`, not `python -m idleonwikibot.cli update`. It is typed daily, forever.

### The mechanical work, enumerated

- `pyproject.toml`: mypy's `files` collapses from eleven entries to
  `["idleonwikibot", "tests"]`. Check `[tool.ruff]` for path assumptions.
- `.gitignore`: `sections/`, `exported/` and `cache/` become `generated/`.
  **Keep every explanatory comment.** They carry the reasoning behind decisions
  50, 86 and 98, and the rules are worth little without it.
- Roots computed by walking up from `__file__` gain a level -- at least
  `store/archive.py`, `repos/overrides.py`, `repos/version.py`, `app/server.py`,
  and whatever Task A16 added. **Re-derive each one; do not add `.parent` by
  feel.** A root that silently resolves to the wrong directory is exactly the
  quiet failure this project refuses.
- `pytest.ini`'s `pythonpath = .` still holds.
- The CLI's data-root flags keep their names; only their defaults move.

### Acceptance

- `ls` at the root returns 12 entries.
- `python -m idleonwikibot update` and every other subcommand run unchanged.
- `grep -rn "m cli " --include=*.md --include=*.py .` returns nothing outside a
  deliberate historical note.
- **The archive is untouched**: no capture moved, renamed or rewritten, and
  `archive/blobs/` stays frozen -- decision 98 measured 76 blobs that exist
  nowhere else.
- 553+ tests, `ruff`, `mypy --strict` clean.

## Measured first — the codebase is in better shape than "refactor" implies

Re-measured 2026-08-25. These numbers supersede the ones in `current_state.md`,
which predate `store/` and Task A06.

| | Then (2026-08-23) | Now |
| --- | ---: | ---: |
| Python files | 225 | **234** |
| Lines | 14,801 | **16,957** |
| Functions over 40 lines | 20 of 530 | **27 of 964** (2.8%) |

**97.2% of functions are under 40 lines.** This is not a codebase that needs
tearing up, and a worker who arrives intending a grand restructure will make it
worse. The job is a sweep for consistency and residue, plus a small number of
named hot spots — most of which other tasks already own.

Longest functions as measured:

```
228    0 br  cli.py:476              build_parser          -> Task A02
115    0 br  cli.py:716              _add_archive_commands -> Task A02
104   37 br  tools/port.py:138       survey                -> see below
101   10 br  extract/runner.py:156   extract_bundle        -> Task A04
 81   19 br  tools/port.py:270       emit                  -> see below
 70    6 br  store/capture.py:128    capture
 68   12 br  store/capture.py:249    _store_images
 67    3 br  store/update.py:60      run_update
 63   15 br  tools/asset_families.py:283  write_report
 55   16 br  extract/manifest.py:226 read_manifest
 55    8 br  repos/misc/asset_repo.py:53  build
 54   15 br  export/validate.py:61   compare_repo
```

Largest modules: `cli.py` **841** (was 538 — Task A01 added three commands and made
Task A02 more urgent), `logic/rewrite.py` 606, `extract/evaluate.py` 512,
`extract/runner.py` 403, `tools/asset_families.py` 396.

## What is in scope

Everything the other tasks do not already own.

1. **`store/`** — three functions over 60 lines (`capture`, `_store_images`,
   `run_update`). Written under time pressure at the end of Task A01 and never
   swept. The first candidate.
2. **`tools/port.py:emit`** — 81 lines, 19 branches, now the worst function in
   the tree. `survey` used to hold that title at 104 lines and 37 branches;
   **Task 4 already fixed it to 52 and 7** while rebuilding the coverage
   tracker, which also settled the question of whether this generator was
   throwaway — it is not, the port gap is roughly three times what the old
   tracker claimed. `emit` was left untouched.
3. **`logic/rewrite.py:_collect_inlinable`** — 45 lines, 17 branches, the
   densest function outside `tools/`. It decides which minifier temporaries can
   be substituted away, and the rule it encodes is already pinned by a test
   (`i++` counts as a write).

   **It arrived here by deferral and nearly fell through the floor.** It was
   Task A04's "also in scope" rider, held back on 2026-08-25 so 04 could run
   beside Task A06, which was rewriting that area. Task A04's brief says it
   "belongs to Task A08" if 06 does not take it. 06 did not, and this brief did
   not name it until the Task A03 residue sweep caught it unowned. Extract the
   "is this written more than once?" question into a named helper.

4. **`tools/asset_families.py`** — evidence-gathering and reporting are mixed in
   one module. Task A10 will lean on this.
5. **Consistency sweep across all 251 files.** This is the part that actually
   makes it read as one author:
   - `#:` attribute docs present where the standard says they should be
   - `--` for em dashes in Python comments; real em dashes in the markdown docs
   - module docstrings that say what the module is *for*, not what it contains
   - `Raises:` documented wherever a caller could be surprised
   - no `except Exception: pass`, no bare literals indexing a row
   - `X | None` rather than `Optional[X]`
   - test names that are statements about behaviour
6. **One repository per file, one model per file** — broken in five places,
   found by Task 4 while building the coverage tracker and measured again during
   the 2026-08-25 sweep:

   ```
   repos/world4/territory_fight_repo.py   TerritoryFightRepo + InfiniteTerritoryRepo
   repos/world7/orion_upgrade_repo.py     OrionUpgradeRepo + PoppyUpgradeRepo
   models/dungeons/keychain_bonus.py      two models
   models/world2/post_office_upgrade.py   two models
   models/world4/territory_fight.py       two models
   ```

   This is not only a style point. `tools/port.py`'s already-ported test matched
   *model module stems*, and these doubled-up files made it report three ported
   repositories as still outstanding. Splitting them makes the coverage number
   more accurate, so **coordinate with Task 4** — it owns that tracker.

7. **Dead code and stale references.** Names that survived a rename, imports
   nothing uses, docs pointing at files that moved.

## What is out of scope

- `extract/evaluate.py` (512 lines) and the node-dispatch bulk of
  `logic/rewrite.py`. One method per syntax node — long because the grammar is,
  cohesive, readable top to bottom. **Do not touch them.** This has been the
  standing position since the start and nothing has changed it.
- Anything Tasks A02, A03, A04 or A06 own. If one of those has not landed yet, leave
  its files alone rather than getting ahead of it.
- Behaviour. This task changes no output. Every export, every rule, every row
  identical before and after.

## The rule this task lives or dies by

**A refactor that changes behaviour is a bug with good intentions.** The pipeline
is the test: run a full extract, export and logic pass before and after, and diff
the results. They must be byte-identical. Say so in the report, with the row and
problem counts.

Where a change genuinely should alter output, it is not part of this task. Raise
it, and it becomes its own task.

## Open questions — ask before building

1. ~~**Is `tools/port.py` still throwaway?**~~ **Answered by events.** Task 4
   rebuilt it rather than retiring it, so it has a future and `emit` should be
   fixed like anything else.
2. **How far should the consistency sweep go?** A full pass over 251 files is a
   large diff that touches nearly everything and makes `git log` harder to read
   for a while. The alternative is sweeping only files another task has already
   opened. Recommend the full pass, once, now that git exists to make it
   reviewable.

## Acceptance

- Full pipeline output byte-identical before and after.
- No function over 40 lines outside the explicitly excluded modules, or a written
  reason for each that remains.
- Tests, ruff, mypy clean. Test count not lower than when the task started.
- `current_state.md`'s structural table re-measured and updated.


---

# What it came out as, 2026-08-26

Three commits on `task-08-cli-split-and-collapse`, one per phase, each green
before the next began.

## Where the brief's own numbers were wrong

| Brief said | Measured |
| --- | --- |
| `cli.py` is 848 lines | **995** -- Task A16 grew it further after the note was added |
| 722 import lines change | **809**, across 248 files |
| 96 `python -m cli` references in 39 files | **110** in 40 files, **plus 16** to `python -m tools.X` |
| `ls` at the root returns 12 | **13** -- the target table counted `requirements.txt` and `requirements-dev.txt` as one line |

None of the four changed the work; they are recorded because the next brief
should assume its own measurements have aged.

## The pipeline is byte-identical, all three stages

Old code against new, same inputs:

| Stage | Files | Result |
| --- | ---: | --- |
| `extract --version 1.20` | 314 | byte-identical |
| `export --version 1.19` | 307 | byte-identical -- 68 repositories, 27,471 rows, **19 problems** |
| `logic --version 1.20 --markdown` | 60 | byte-identical -- 276 residue rules |

Re-checked after every phase and again at the end. `docs/still-to-port.md` and
both question documents regenerate byte-identical too.

**The archive was not touched.** No file in it has an mtime later than 08:49;
this branch began at 10:12.

## What the sweep found that the brief did not anticipate

1. **`tools/port.py:emit` was generating dead imports.** The collapse moved
   `models.base` and `repos.base`, and the generator builds its import lines out
   of string literals -- so nothing type checked them and no test read them.
   Anything it generated from that point would not have imported. Fixed, and
   `tests/test_port_coverage.py` now imports every module the generated files
   name.
2. **`mypy --strict` cannot see a circular import**, because it executes nothing.
   Splitting `asset_families.py` produced one, and only running the tool found
   it. `tests/test_imports.py` now imports all 298 modules, one parametrised case
   each.
3. **`docs/asset-families.md` was not reproducible.** `_tables_near` returned a
   `set[str]` into a `Counter`, and `most_common` breaks ties on insertion order,
   so string hash randomisation reordered the Reads column between runs of
   identical code on identical input. Six rows moved once; no count or proposal
   was affected.
4. **`Annotate._section` caught `Exception`.** A missing section should be
   swallowed; a section that will not parse should not be, and was.

## Deliberate exceptions

- **`run_update` stays at 69 lines** -- decision 106.
- **`cli/archive.py` 191 and `cli/diff.py` 155 exceed Task A02's cap** -- decision
  105.
- **Ten `python -m cli` references remain, none of them a live instruction.**
  Three are released entries in `RELEASES.md`, left as written because a release
  note records what was true on the day; a fourth is the preamble note added
  there to say so. One is in decision 102, counting the command being replaced.
  The other five are in this file: the brief's own original measurement, its
  acceptance grep, and this section quoting both.
- **43 functions remain over 40 lines**, 2.7% of 1,583 and the lowest share yet.
  Everything over 60 was split except the one above.

## Not done

- **`extract/evaluate.py` and `logic/rewrite.py`'s node dispatch** -- the standing
  exclusion, untouched except for a docstring on `Evaluator.evaluate` and the
  `_collect_inlinable` split the brief asked for by name.
- **Nothing that would change output.** The one place output moved is the
  asset-family report's tie order, which was previously random.
