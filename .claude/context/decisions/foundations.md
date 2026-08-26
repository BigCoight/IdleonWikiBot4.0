# Foundations

The decisions that shaped the project and still govern every task. **Read these whatever you are working on.**

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


1. **Complete rewrite of 3.0, but port the models.** Same data, not byte-identical.

2. **Keep**: both JSON exports (keyed and ordered), the TypeScript export, the
   wikitext output ("for now — I hope to migrate away at some point"), and all the
   enums ("that was nice on the typescript side and for data validity").

3. **Drop**: `builds/`, `codesplitting.py`, `_parserTests`, and the wiki-scraping
   repos (sets and notes).

4. **Keep `NpcHeadRepo`**, including the random MMM / starsign assignment — "it was
   a running joke". Seeded from the NPC's name so it is stable.

5. **Not a package.** A codebase, pip for deps.

6. **Fail loudly and fast is a pillar**, stated twice.

7. **Prefer no regex** — meaning against JavaScript. Regex over text we generated
   ourselves is fine.

8. **One module per concept, snake_case filenames.**

9. **Placeholders**: ignored in dict JSONs, kept in list JSONs.

10. **Detailed docs**, and maintainability by others after the current maintainer stops: "Hopefully
    others can maintain it after I am no longer maintaining it."

11. **tree-sitter over esprima** — esprima is pure Python, last released 2020, too
    slow for 24 MB.

12. **pydantic v2 from the start** — "I tried to update to latest but it broke
    everything so lets rewrite with v2 in mind."

13. **Instances over class methods** for repositories.

14. **Automatic repository discovery** — "Yes automatic is a great idea!"

15. **Automatic camelCase aliasing**, not hand-written aliases.

16. **Ordering preserved everywhere** — "sometimes ordering matters due to the
    nature of the code."

17. **`Meta` is not declared on the base `Model`.** Doing so triggers Pylance
    `reportIncompatibleVariableOverride` on every subclass. Keys are validated
    against `META_KEYS` at class creation instead, which also catches typos like
    `mach_on` that Pylance never would.

18. **Compare at model level**, with per-model opt-outs — "there are special cases
    where I don't want to compare the model's items and the model as a whole, see
    the recipedata."

19. **Section discovery by prefix**, not a hardcoded list. 3.0's hardcoded five
    item modules silently missed 481 items when `ItemDefinitions6` appeared.

20. **Decipher the game's if/else logic into readable form**, write it to
    `exported/`, not `docs/`. Remove scientific notation. Human-readable variable
    names where possible.

21. **The index atlas is cyclical**: names learned from the logic feed back so
    `HolesInfo[42]` reads `HolesInfo[42 = BellCosts]`.

22. **Minified names are not names.** Calling entry 35 of Spelunky "N" is worse
    than admitting it is unidentified, because it looks like an answer. Filtering
    took verified indices from a false 465 to a real 145.

23. **`save.` prefix on player-state reads** (the maintainer: "a prefix like save or
    something"). Also fixes a latent bug where `Research` — both a save attribute
    and a shipped table — could be labelled with the wrong meaning.

24. **Size coincidence is not evidence.** 127 asset families match some
    repository's row count exactly; `MineH` matching `StatueRepo` at 32 apiece is
    meaningless. A binding needs the game's own code plus a size that fits.

68. **A worker commits its own task before reporting.** Added to the template as
    step 7 on 2026-08-25. Until now nobody did, and it showed: three finished
    tasks sat uncommitted at once on 2026-08-25 -- 49 files against three commits
    in `git log` -- and Task 04's five new modules were still loose in the working
    tree after it had marked itself done on the board.

    That is a real exposure rather than untidiness. `archive/` is gitignored by
    decision 50 and has no second copy, so an uncommitted working tree is the only
    copy of the work, and a stray `git checkout` takes all of it.

    The step is deliberately placed **after** the documentation updates, so the
    commit carries the brief, the decision log and the board entry alongside the
    code. A commit that changes behaviour without the reasoning beside it is the
    thing this project's whole documentation habit exists to prevent.

    Pushing stays out. There is no remote, and whether to have one is still open.


73. **A worker reads only the context its task needs.** Split on 2026-08-25,
    after measuring that every worker read **~20,900 tokens** before opening a
    source file -- 12,000 of it the decisions log, most of which governed
    somebody else's task.

    `decisions_log.md` and `current_state.md` are now indexes; the content lives
    in `context/decisions/*.md` and `context/state/*.md`, split by subject. Each
    dispatch prompt names the files its task needs. Mean read-in is now **9,460
    tokens, a 55% cut**, and the mechanical tasks are far below that -- Task 02
    reads 5,075.

    Two properties were kept deliberately. **Decision numbers stay global across
    every file**, so nothing renumbers when a decision moves and two files
    growing at once cannot collide -- which has happened. And the split is by
    *subject*, not by task, so a decision has one obvious home rather than being
    filed wherever it was convenient. The drift this replaced was real: decision
    50, about the archive, was sitting under a heading about logic simplification
    because it had been renumbered, and 69-72 were under "Task 03's findings"
    because that section happened to be last when they were appended.

    Worker findings moved to `state/findings.md`. They are measurements, not
    decisions, and they were making the decisions log a third longer than it
    needed to be.

89. **Every task works on its own branch and merges to `main` when green.** The
    maintainer, 2026-08-26. Added to the template as part of steps 4 and 7.

    `main` has to stay releasable at every moment, because a capture taken from
    it goes into an archive that cannot be regenerated. Before branching, three
    finished tasks sat uncommitted at once, and a capture taken during Task 09's
    port baked a half-ported export into the archive -- which then had to be
    hand-removed from `index.json`, inside the one directory with no second copy.

    The branch is also what makes *stopping* safe. Until now a worker that failed
    its verification had nowhere to leave the work except the shared tree, so
    "leave it and report" and "contaminate main" were the same action. Now they
    are not, which is why the step says never to merge a red branch.

    `--no-ff`, so a task stays visible as a unit in the history rather than
    dissolving into a line of unrelated commits. No pushing: there is still no
    remote.



94. **Token usage is a first-class constraint, and tasks are collapsed to
    respect it.** The maintainer, 2026-08-26: *"if we are reading data from disk
    and using tokens, we need to get the most out of those tokens... usage
    minimization and token minimization are very important."*

    The mechanism that matters: a worker's read-in is a **fixed cost per spawn**,
    ~9,500 tokens after the context split. Ten small tasks pay it ten times for
    the same context. So the board is kept **few and broad** rather than many and
    narrow, and a task is split only when the split buys genuine parallelism, a
    different specialism, or an avoided merge conflict -- never merely because
    two pieces of work are conceptually distinct.

    Applied the same day: Task 12 and Task 17 folded into Task 11, and Task 02
    into Task 08. Seven open tasks became five, and three of the five are loops
    that were already broad.

    This does not license doing less. It licenses doing the same work in fewer,
    larger units, and reading less to do it.

95. **A task declares a bump level; the number is assigned at merge.** The
    maintainer, 2026-08-26: *"each task should add a subversion or version
    depending on what it does, and a master change log can show what changed. I
    leave it up to the subtasks to decide."*

    **Workers never pick a number.** A worker writes `changes/<NN>-<slug>.md`
    declaring `bump: minor | patch` and a `format` flag; `release` assigns the
    number on `main` after the merge.

    **Why that is safe under parallelism, which was the maintainer's question.**
    Branches run in parallel, but merging into `main` is a queue of one -- two
    branches cannot merge at the same instant. So version assignment sits at the
    only point in the workflow that is already serialised, and collisions are
    impossible by construction rather than prevented by locking. Reserving a
    number up front fails instead: merge order is not work order, and an
    abandoned branch burns a number forever.

    **One file per task, so git never merges anything.** Distinct filenames merge
    cleanly every time. A worker that edits `RELEASES.md` directly reintroduces
    exactly the conflict this avoids -- so it does not, ever.

    This is the same shape as decision numbering, and for the same reason: two
    concurrent workers once both claimed decision 46, and the answer there was
    also "report it, let the merge point assign it".

    **Scheme.** `4.MINOR.PATCH`. Major stays at 4 -- it is the rewrite
    generation, not a semver slot, and burning it on the first format change
    would throw away the identity the project is named for.

    | Level | Means |
    | --- | --- |
    | `minor` | a new capability -- a repository ported, a command added, a diff that did not exist |
    | `patch` | a fix or a refactor; exported output byte-identical |

    **Release on every merge**, the maintainer's choice. Merges are already
    serialised, so it costs nothing, and it keeps a release traceable to exactly
    one task.

    The version lives in `pyproject.toml` under `[tool.idleonwikibot]`, not in a
    `[project]` table -- that table would declare this installable, which the
    file's own first line says it is not.

    **`RELEASES.md`, never "changelog".** `docs/changelog/` is the *game's*
    patch notes and the app serves them. Two things called changelog in one
    repository is a trap every future worker walks into once.

102. **The whole codebase moves into one package, `idleonwikibot/`.** The
     maintainer, 2026-08-26: *"the main directory is overwhelming"*, then chose
     this route over an editable install after weighing both.

     Measured: the root holds **26** entries, 19 of them directories -- and it
     grew from 25 the same day when Task 16 added `cache/`. The first instinct
     was to group the data directories, but that saves **3 of 26**. The overwhelm
     is the **nine Python packages**, so nothing meaningful changes unless the
     code moves.

     Three routes, and the chosen one is the counter-intuitive pick:

     1. `src/` plus `pip install -e .` -- needs a `[project]` table, contradicting
        `pyproject.toml`'s own first line, and adds a build backend, an editable
        install that can go stale, and a setup step every clone must remember.
     2. `src/` plus a root shim patching `sys.path` -- a file that exists only to
        work around the layout.
     3. **One package at the root.** Chosen.

     **Route 3 needs no install step at all**, because `python -m idleonwikibot`
     puts the working directory on `sys.path` by itself. The option with the most
     churn has the *fewest moving parts*, which inverts the usual trade-off and is
     the whole reason it wins. It also stops claiming nine generic top-level
     names -- `export`, `store`, `models`, `tools` -- in a shared namespace;
     measured, nothing collides today, so that is a tiebreaker and not a reason.

     **722 import lines change, and the churn is zero-risk**: a missed import is
     an `ImportError`, caught by `mypy --strict` and 553 tests. The risk is
     entirely in the **96 references to `python -m cli` across 39 files**, 17 of
     them in dispatch prompts -- nothing tests a document, and a stale prompt
     hands a future worker a command that no longer exists.

     **`archive/` stays at the root.** The regenerable directories group under
     `generated/`; the archive does not join them. Every comment in `.gitignore`
     turns on that distinction and decision 50 rests on it -- `generated/` can be
     deleted at any moment and rebuilt from the game, `archive/` cannot be rebuilt
     from anything. A layout that blurs the two invites the mistake it should be
     preventing.

     Root: 26 entries -> 12. Folded into Task 08, which runs it **before** its
     sweep and **only when nothing else is in flight**.

103. **Every root is derived once, in `idleonwikibot/paths.py`.** Task 08,
     2026-08-26, as a direct consequence of decision 102.

     Twelve modules each spelled out `Path(__file__).resolve().parent.parent`.
     After the collapse that same expression means two different things: from
     `idleonwikibot/app/server.py` it is the package, which is where `templates/`
     went, and from `idleonwikibot/store/archive.py` it is the checkout, which is
     where `archive/` stayed. **At a call site the difference is invisible**, and
     a root that resolves somewhere plausible and wrong is precisely the quiet
     failure this project refuses -- an export written into a directory nobody
     looks in reports success.

     So `PACKAGE_ROOT` and `REPO_ROOT` are named, and everything else hangs off
     one of them. `tools/port.py` proved the point on its own: its single `NEW`
     was carrying both at once, reading sections from the repository and writing
     generated models into the package.

     `tests/test_paths.py` pins each one, including that `ARCHIVE_ROOT` is not
     under `GENERATED_ROOT`. The layout is meant to teach that difference, so it
     is asserted rather than looked at.

104. **The command modules export `add_parser` and nothing else.** Task 08,
     2026-08-26, amending Task 02's design.

     That brief specified two functions per module, `add_parser` and `run`. Five
     of the twelve modules carry more than one command -- `export` also has
     `validate`, `diff` has all four -- so a single `run` could not have been the
     entry point for them anyway. Since every parser already declares its handler
     through `set_defaults(handler=...)`, `cli/__init__.py` never needs to import
     a `run` at all: registration is the only thing it does.

     One list, `COMMAND_MODULES`, states the order `--help` prints. It is a
     decision -- pipeline, then comparisons, then patch day -- and not an
     alphabetisation, so it is written out rather than derived, and pinned by a
     test.

105. **Two module-level caps are exceeded deliberately.** Task 08, 2026-08-26.

     Task 02 asked for no module in `cli/` over 120 lines. `cli/archive.py` is
     191 and `cli/diff.py` 155. Both hold one argparse subcommand *group*, and
     splitting either across modules would mean two files cooperating to build
     one `add_subparsers` -- worse than the length. The cap was written when
     there were ten commands and `cli.py` was 538 lines; there are now sixteen
     and it was 995. Every other module is under 120.

106. **`run_update` stays at 69 lines.** Task 08, 2026-08-26, as the written
     reason its acceptance criterion asks for.

     Thirty of those lines are eleven parameters and a documented `Args`/`Raises`
     block; the body is six named pipeline stages in order, with two branches.
     Extracting the middle would hide the one thing the module exists to show --
     what patch day actually does, start to finish -- to move a number. Every
     other function over 60 lines was split.
