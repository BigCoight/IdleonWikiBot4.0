# Task A40 — One way in: one layout, one CLI, one page that shows it

**Absorbs Task A41** (decision 94). Both are cleanup, both move or rewrite
`cli/`, `app/`, `tools/` and `logic/`, and **a rename colliding with an edit is
the worst merge this repository can produce** — git resolves it silently into a
file that exists twice or not at all. They could never have run in parallel.

**The argument scheme in Part 2 is decided and signed off by the maintainer,
2026-08-29.** Implement it; do not reopen it. Everything else has a question
round.

Three asks, in the order the maintainer gave them:

1. *"Progress bars, buttons, anything to make it not look so industrial."*
2. *"Clean up and unify the cli… version should check if the archive exists…
   we need to make all the cli arguments uniform."* Then: *"I actually want you
   to decide the CLI arguments… I want the GUI to follow."*
3. *"The tools folder is getting quite large. The things users would want to add,
   say models, overrides, repos should be the main folders… the rest should be
   tucked away."*

**The app is a generated view of the CLI's argparse surface.** `app/commands.py`
walks the real parsers, so a form field exists because an argument exists. That
is why these are one task: the page cannot be fixed without the surface, and the
surface cannot be moved without the page following.

---

## Run the parts in this order

**Part 1 (layout) → Part 2 (CLI) → Part 3 (app).**

The move is mechanical and zero-risk; doing it first means every later edit
happens once, in the final location, and `git mv` history stays clean. Doing it
last would mean rewriting files and then moving them.

---

# Part 1 — The package is fourteen folders

Decision 102 collapsed the root from 26 entries to 12 and measured why: *"the
overwhelm is the nine Python packages."* **The same thing has happened one level
down.**

Measured 2026-08-29 at 4.41.0:

| Package | Files | Lines | |
| --- | ---: | ---: | --- |
| **tools** | **30** | **9,711** | the largest thing in the project |
| **repos** | 179 | 9,205 | ← a person adds here |
| **models** | 206 | 7,818 | ← a person adds here |
| logic | 21 | 6,007 | |
| store | 18 | 5,174 | |
| diff | 11 | 4,027 | |
| extract | 21 | 3,728 | |
| cli | 17 | 2,337 | |
| app | 7 | 1,596 | |
| export | 7 | 1,458 | |
| sprites | 6 | 853 | |
| save | 4 | 836 | |
| harness | 4 | 587 | |
| **overrides** | — | TOML | ← a person adds here |

Plus `templates/`, and `paths.py`, `__init__.py`, `__main__.py` loose.

**`docs/adding-a-data-type.md` is the document this part exists to make
unnecessary.** Read it first: the folders it walks a person through are the ones
that should be obvious from an `ls`.

**The three folders a person adds to stay at the top.** `models/`, `repos/`,
`overrides/`. Everything that is machinery goes down one level.

`templates/` is the open case — a person editing the app's look touches it, but
it is not part of adding a data type. **Ask.**

**The subfolder's name is the maintainer's call**, and it is worth showing rather
than describing: `internal/`, `engine/`, `core/`, `lib/`, `pipeline/` all read
differently in an import line, **and the import line is where it will be seen ten
thousand times.** Show real import statements from this tree, each way.

**Do not flatten anything.** `logic/`, `store/`, `diff/` and the rest keep their
names and contents; they move as they are.

## `tools/` is thirty modules with no grouping

They cluster, measured by what they read:

| Cluster | Modules |
| --- | --- |
| the port | `port`, `port_coverage` |
| save slots | `save_slots`, `save_slot_report`, `index_atlas` |
| checking the rules | `value_*`, `statement*`, `statements`, `against_bare*`, `oracle`, `harness_oracle`, `rules_against_the_game`, `absurdity` |
| assets and naming | `asset_families`, `asset_family_report`, `unnamed_images`, `shipped_names`, `grid_check` |
| reports for a human | `questions`, `unnamed_columns`, `unread_sections`, `logic_inputs`, `where_used` |

**Measure the clustering before adopting it.** That table is one reading of the
filenames; group by what each module actually imports and say where the two
disagree.

**Four modules share a prefix and 811 lines:** `against_bare.py`,
`against_bare_arithmetic.py`, `against_bare_numbers.py`, `against_bare_values.py`.
That is the shape of **four generations of one tool**. It may not be. **Establish
which and report it either way; do not consolidate them without asking.**

## The blast radius is not where it looks

| | Count | Risk |
| --- | ---: | --- |
| import lines under `idleonwikibot/` and `tests/` | **1,656** | **zero** — a missed one is an `ImportError`, caught by mypy and 2,092+ tests |
| `idleonwikibot.tools.` in **Python** | 34 files | zero, same reason |
| `idleonwikibot.tools.` in **markdown** | **15 files, 108 references** | **all of it** |

**Decision 102 already learned this once**, from *"96 references to `python -m
cli` across 39 files, 17 of them in dispatch prompts — nothing tests a document,
and a stale prompt hands a future worker a command that no longer exists."*

Several `docs/` pages are **generated by the tools being moved**, so their
invocation lines change. **Regenerate rather than hand-edit**, and say which.

---

# Part 2 — One CLI, said the same way everywhere

## The audit

### `--version` is spelled one way and means three things

| It means | Commands |
| --- | --- |
| an **archive label**, via `archive.by_label()` | `images`, `sprites` |
| a **directory under `generated/sections/`** | `export`, `validate`, `sections`, `archive capture` |
| a **label for annotation overrides**, while the bundle read is whatever Steam has on disk | `extract`, `logic` |

`logic` was fixed for the third and refuses a mismatch. **`extract` has no such
guard**, and it is upstream of `export` and all four diffs.

### Three arguments disagree with themselves

| `dest` | Uses | Forms today |
| --- | ---: | --- |
| `bundle` | 6 | positional in `extract`, `update`; `--bundle` in four others |
| `label` | 3 | `--label` **required** in `update`; **optional** in `archive capture`; **positional** in `archive forget` |
| `old`/`new` | 6 | required positionals in the four diffs and `archive relabel`; **optional** in `changelog` |

The three data roots are already uniform — `--sections-root` 11x,
`--exported-root` 11x, `--archive-root` 10x, one spelling each, via
`cli/common.py`. **That module is the pattern to extend, not replace.**

### The bundle states its own version, and never once wrongly

`store/stated_version.py` reads `_v(\d+\.\d+)` out of `RANDOlist`. Task A32 built
it for the sweep and **nothing else uses it.** Measured across the whole archive:

```
49 captures: 21 exact, 28 agree via hotfix suffix, 0 state nothing, 0 ambiguous
```

**So the CLI's standing claim is false.** `extract --version`'s help says *"Not
stored in the bundle — the game reads it from the server — so it must be given"*,
and `game` repeats it. **That text is wrong and correcting it is part of this
task.**

What the bundle does **not** carry is the hotfix letter. 28 of 49 labels have
one, and `1.20b`'s bundle says `1.20` exactly as `1.20`'s does.

## The five rules

### Rule 1 — one word per concept

| Concept | Word |
| --- | --- |
| which build | **`--version`** |
| a **pair** of builds | **two positionals**, `<old> <new>` |
| an explicit input file | **`--bundle`**, **`--pak`** (never positional) |

`--version` wins because it is already the majority spelling and it is the word a
human uses; *label* is our internal term for the annotation on a hash and **it
leaks implementation into the command line.**

**`--label` is retired as a user-facing argument.** Nothing is named by hand any
more (Rule 3), so the only naming act left is `archive relabel`, which is a pair
of names and therefore positional by Rule 1.

### Rule 2 — a build is resolved through the archive

`--version 1.19` means *the build the archive calls 1.19*, and the command reads
that capture's archived bundle (`archive/bundles/<hash>.js.gz`) or its archived
artefacts. `Archive.by_label()` and `Archive.read_bundle()` already exist; all 49
captures have their bundle and pak. **The plumbing is built; nothing routes a
label to it.**

A label the archive does not hold **warns and falls back to the installed build**.
Every command prints which bundle it actually read.

**On `logic`'s existing refusal.** It refuses a mismatch because a build's rules
were once written into `exported/<label>/logic/` under another build's name — an
artefact `logic-diff` compares and `archive capture` reads verbatim. Once a label
resolves to its archived bundle that case disappears. **Verify that per command.**
Where it holds, the refusal goes; where it does not, keep it and say so.

**A warning that scrolls past is not a warning.** Replacing the refusal with a
line nobody reads is strictly worse than leaving it.

### Rule 3 — the name is derived, never typed

`update` names the build itself:

1. Read the installed bundle, hash it.
2. **Hash already archived** → report its existing label and stop. *This is the
   read-only "is there a new build?" answer, and it costs nothing.*
3. **New hash** → take the base version from `RANDOlist`.
4. **Base not in the archive** → capture as it (`1.21`).
5. **Base already in the archive** → it is a hotfix: **auto-assign the next unused
   letter** (`1.20`, `1.20a`, `1.20b` present → `1.20c`) and capture, with nothing
   typed and nothing confirmed.

`--version` remains as an **override**, for when the inference is wrong.

**The inference is only sound in chronological order.** Capturing out of order
would letter wrongly — that is `sweep` and `recover`'s path, and they already
capture under the hash with `--no-label`. **Do not extend auto-lettering to them.**

### Rule 4 — on the read side, bare means newest capture

`export`, `images`, `sprites`, `logic`, `sections`, `validate`: `--version` becomes
**optional**, defaulting to the **newest capture**, and the command says which it
chose:

```
$ export
no --version given; using the newest capture: 1.20b
```

### Rule 5 — the exceptions, which are deliberate

- **The four diffs keep `<old> <new>` positional.** `logic-diff 1.19 1.20` is the
  shortest true thing to type and these are the patch-day commands.
- **`changelog` keeps its optional pair**, defaulting to the last two captures.
  **Document it** where the diffs' required pair is documented, so the difference
  reads as chosen rather than as drift.
- **`archive relabel <old> <new>`** stays positional: a pair of names, Rule 1.
- **`archive capture --version` stays required.** It names which extracted
  directory to file, and deriving that from `RANDOlist` needs the directory first.
  State the reason where the argument is declared.
- **Roots follow use.** `logic --markdown` writes into `EXPORTED_ROOT` and has no
  `--exported-root`; it also now needs `--archive-root` to resolve `--version`.

## The resulting surface

```
extract   [--version V] [--bundle F] [--pak F] [--game-dir D]
update    [--version V] [--bundle F] [--pak F] [--game-dir D] [--force]
logic     [--version V] [--bundle F] [--exported-root D] [--archive-root D]
export | images | sprites | sections | validate   [--version V] ...
game                                          # now reports archive status
archive capture --version V [--bundle F] [--pak F] [--no-label] ...
archive forget  --version V [--inputs]
archive relabel <old> <new>
changelog [old] [new] ...
*-diff    <old> <new> ...
```

---

# Part 3 — The app

Every scrap of styling is **68 lines** in one `<style>` block in `base.html`,
with tokens `--ink --dim --bg --panel --border --accent --warn --mono` and almost
nothing built on them. **Extend the tokens; do not replace them.**

## Progress bars only where there is progress

`store/update.py` takes a `Progress` callback *"called with each step as it
starts"* — **steps, not proportions.**

| Command | Real denominator |
| --- | --- |
| `export` | ~150 repositories |
| `images` | ~15,000 files |
| `sprites` | 219 sheets |

Everywhere else shows the **named step**. Emitting a count where one exists may
mean touching the command; that is in scope. **A bar that fills at a made-up rate
is a lie about the one thing the reader is watching it for.**

## Seven things that are actually awkward

1. **The captures table is 49 rows** and was designed for seven.
2. **22 commands as a flat list**, though they carry `reads` /
   `writes-generated` / `writes-archive` tiers the page ignores.
3. **Buttons look like links.**
4. **The destructive path should feel destructive** before the typing.
5. **Streaming output is undifferentiated** — an error and a progress line read
   the same.
6. **No empty states.**
7. **`--version` is a free text box** — no `choices`, no `datalist`, checked in
   `commands.py`, `views.py` and `command.html`. Under Rule 2 it names an archived
   build, so **offer the labels**, marked with what the archive can serve, and
   default to the newest as Rule 4 does.

---

## Constraints, not negotiable

- **No new dependency**, no CSS framework, no icon package, no JS library, no web
  font fetched from anywhere. The app runs offline against a local archive.
- **Hand-written CSS in files the app serves**, not a build step.
- **The four views keep working.** A view that stops working is a failure however
  good it looks.
- **Do not change what a view says.** The changelog's content is settled by Tasks
  21, 26, 29 and 33.

## Do not

- **Do not rewrite while moving** in Part 1. A move that also changes behaviour
  cannot be verified by "the tests still pass", because the tests moved too.
- Reopen Part 2's scheme. If implementing it turns up something it gets wrong,
  **say so and ask** — do not quietly deviate.
- Remove a guard to fit Rule 2. Warn *instead of* refusing only where the archive
  makes the refusal unnecessary, and say which.
- Extend auto-lettering to `sweep` or `recover`.
- Fake a progress bar.
- Consolidate the `against_bare*` family without asking.
- Leave a documented command pointing at a module that has moved.

## Verification

**Part 1**
- `ls idleonwikibot/` shows the folders a person adds to, and little else.
- Every moved tool runs under its new path; paste one per cluster.
- `grep -rn "idleonwikibot\.tools\." .claude/ docs/` returns nothing stale. Say
  what the pattern was, so the next mover has it.
- `tests/test_imports.py` passes — one parametrised case per module, and the only
  thing that sees a circular import.
- `docs/adding-a-data-type.md` matches the new layout.

**Part 2**
- Every `--version` command reports the bundle it read, and reads the archived one
  when the label is captured. Show `extract --version 1.19` doing it.
- A label the archive does not hold warns unmissably and still works.
- Bare `update` reports today's install as already captured, with no argument.
- Bare `export` uses the newest capture and says so.
- `bundle` is a flag everywhere; `--label` is gone; the pairs are positional.
- `cli/__init__.py`'s examples match, and **no help text still claims the bundle
  does not state its version.**

**Part 3**
- All four views render; the runner still streams, refuses a second run, and
  demands typed confirmation where it did.
- A bar appears only where a real count backs it. Say which commands gained one.
- 49 captures render without 49 flat rows; commands grouped by tier; `--version`
  offers the archived labels.
- The page renders with the network off.

**All of it:** tests, `ruff`, `mypy --strict` clean.

## If you need more

`context/decisions/foundations.md` — 102 and 103 for the last move of this shape
and what it measured; `context/decisions/app.md` for what the app is and 151–153
for the runner's tiers; `context/decisions/archive.md` for 27, 88 and 90;
`cli/common.py` for the shared-argument pattern; `cli/logic.py` for the guard and
the incident behind it; `store/archive.py` for `by_label` and `read_bundle`;
`store/stated_version.py` for what Rule 3 turns on;
`templates/app/base.html` for the tokens.

## Decisions to record

Part 2's five rules are the maintainer's, taken 2026-08-29. Number them into
`context/decisions/app.md` with the reasoning, including the 49-capture
measurement behind Rule 3.
