# Task 40 — One CLI, said the same way everywhere, and an app that shows it

**Status: ready, queueable.** The argument scheme below is **decided and signed
off by the maintainer, 2026-08-29**. Implement it; do not reopen it. The
question round is for what implementing it turns up, not for the scheme.

The maintainer, in order: *"progress bars, buttons, anything to make it not look
so industrial"*; then *"clean up and unify the cli tasks. version should check if
the archive exists, if it does use it. If not warn. There needs to be an update
that gets the current version from the game and sees if its a new hash. We need
to make all the cli arguments uniform"*; then *"I actually want you to decide the
CLI arguments and make them uniform across all commands. I want the GUI to
follow."*

**The app is a generated view of the CLI's argparse surface.** `app/commands.py`
walks the real parsers, so a form field exists because an argument exists.
Prettifying the page without fixing the surface paints over what the page is
honestly reporting. Parts A–C fix the surface; Part D is the page, and it
follows.

---

## The audit this came from

Measured 2026-08-29 at 4.40.2, over all 22 commands.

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
| `bundle` | 6 | positional in `extract`, `update`; `--bundle` in `logic`, `archive capture`, `images`, `sprites` |
| `label` | 3 | `--label` **required** in `update`; **optional** in `archive capture`; **positional** in `archive forget` |
| `old`/`new` | 6 | required positionals in the four diffs and `archive relabel`; **optional** in `changelog` |

The three data roots are already uniform — `--sections-root` 11x,
`--exported-root` 11x, `--archive-root` 10x, one spelling each, via
`cli/common.py`. **That module is the pattern to extend, not replace.**

### The bundle states its own version, and never once wrongly

`store/stated_version.py` reads `_v(\d+\.\d+)` out of `RANDOlist`. Task 32 built
it for the sweep and nothing else uses it. Measured across the whole archive:

```
49 captures: 21 exact, 28 agree via hotfix suffix, 0 state nothing, 0 ambiguous
```

Every build carries exactly one, and it agrees with the hand-assigned label in
all 49 cases. **So the CLI's standing claim is false.** `extract --version`'s
help says *"Not stored in the bundle -- the game reads it from the server -- so
it must be given"*, and `game` prints the same thing. That text is wrong and
several commands repeat it; correcting it is part of this task.

What the bundle does **not** carry is the hotfix letter. 28 of 49 labels have
one, and `1.20b`'s bundle says `1.20` exactly as `1.20`'s does.

---

## The decided scheme

### Rule 1 — one word per concept

| Concept | Word |
| --- | --- |
| which build | **`--version`** |
| a **pair** of builds | **two positionals**, `<old> <new>` |
| an explicit input file | **`--bundle`**, **`--pak`** (never positional) |

`--version` wins for "which build" because it is already the majority spelling
and it is the word a human uses; *label* is our internal term for the annotation
on a hash and it leaks implementation into the command line.

**`--label` is retired as a user-facing argument.** Nothing is named by hand any
more (Rule 3), so the only naming act left is `archive relabel`, which is a pair
of names and therefore positional by Rule 1.

### Rule 2 — a build is resolved through the archive

`--version 1.19` means *the build the archive calls 1.19*, and the command reads
that capture's archived bundle (`archive/bundles/<hash>.js.gz`) or its archived
artefacts. `Archive.by_label()` and `Archive.read_bundle()` already exist; all 49
captures have their bundle and their pak.

A label the archive does not hold **warns and falls back to the installed
build**. Every command prints which bundle it actually read.

**On `logic`'s existing refusal.** It refuses a version/bundle mismatch because
a build's rules were once written into `exported/<label>/logic/` under another
build's name — an artefact `logic-diff` compares and `archive capture` reads
verbatim. Once a label resolves to its archived bundle that case disappears:
`logic --version 1.19` reads 1.19. **Verify that per command.** Where it holds,
the refusal goes; where it does not, keep it and say so. A warning that scrolls
past is not a warning — replacing the refusal with a line nobody reads is
strictly worse than leaving it.

### Rule 3 — the name is derived, never typed

On the write side, `update` names the build itself:

1. Read the installed bundle, hash it.
2. **Hash already archived** → report its existing label and stop. This is the
   read-only "is there a new build?" answer, and it costs nothing.
3. **New hash** → take the base version from `RANDOlist`.
4. **Base not in the archive** → capture as it (`1.21`).
5. **Base already in the archive** → it is a hotfix: **auto-assign the next
   unused letter** (`1.20`, `1.20a`, `1.20b` present → `1.20c`) and capture,
   with nothing typed and nothing confirmed. The letters have been strictly
   sequential across all 49 builds.

`--version` remains as an **override** on `update`, for when the inference is
wrong.

**The inference is only sound in chronological order.** Capturing a build out of
order would letter it wrongly — that is `sweep` and `recover`'s path, and they
already capture under the hash with `--no-label`. Say so where the code does it,
and do not extend auto-lettering to them.

### Rule 4 — on the read side, bare means newest capture

`export`, `images`, `sprites`, `logic`, `sections`, `validate`: `--version`
becomes **optional**, defaulting to the **newest capture**, and the command says
which it chose:

```
$ export
no --version given; using the newest capture: 1.20b
```

### Rule 5 — the exceptions, which are deliberate

- **The four diffs keep `<old> <new>` positional.** `logic-diff 1.19 1.20` is
  the shortest true thing to type and these are the patch-day commands.
- **`changelog` keeps its optional pair**, defaulting to the last two captures.
  It is a real convenience, not drift. **Document it** where the diffs' required
  pair is documented, so the difference reads as chosen.
- **`archive relabel <old> <new>`** stays positional: a pair of names, Rule 1.
- **`archive capture --version` stays required.** It names which extracted
  directory to file, and deriving that from `RANDOlist` needs the directory
  first. State the reason where the argument is declared.
- **Roots follow use.** `logic --markdown` writes into `EXPORTED_ROOT` and has
  no `--exported-root`; it also now needs `--archive-root` to resolve
  `--version`. Add the roots a command touches, and none it does not.

### The resulting surface, for the commands that change

```
extract   [--version V] [--bundle F] [--pak F] [--game-dir D]
update    [--version V] [--bundle F] [--pak F] [--game-dir D] [--force]
logic     [--version V] [--bundle F] [--exported-root D] [--archive-root D]
export    [--version V] ...
images    [--version V] ...
sprites   [--version V] ...
sections  [--version V] ...
validate  [--version V] --reference F ...
game                                          # now reports archive status
archive capture --version V [--bundle F] [--pak F] [--no-label] ...
archive forget  --version V [--inputs]
archive relabel <old> <new>
changelog [old] [new] ...
*-diff    <old> <new> ...
```

## Part D — the app, which is the view of all that

Every scrap of styling is **68 lines** in one `<style>` block in `base.html`,
with tokens `--ink --dim --bg --panel --border --accent --warn --mono` and
almost nothing built on them. Extend the tokens; do not replace them.

### Progress bars only where there is progress

`store/update.py` takes a `Progress` callback *"called with each step as it
starts"* — steps, not proportions.

| Command | Real denominator |
| --- | --- |
| `export` | ~150 repositories |
| `images` | ~15,000 files |
| `sprites` | 219 sheets |

Everywhere else shows the **named step**. Emitting a count where one exists may
mean touching the command; in scope. **A bar that fills at a made-up rate is a
lie about the one thing the reader is watching it for.**

### Seven things that are actually awkward

1. **The captures table is 49 rows** and was designed for seven.
2. **22 commands as a flat list**, though they carry `reads` /
   `writes-generated` / `writes-archive` tiers the page ignores.
3. **Buttons look like links.**
4. **The destructive path should feel destructive** before the typing.
5. **Streaming output is undifferentiated** — an error and a progress line read
   the same.
6. **No empty states.**
7. **`--version` is a free text box** — no `choices`, no `datalist`, checked in
   `commands.py`, `views.py` and `command.html`. Under Rule 2 it names an
   archived build, so **offer the labels**, marked with what the archive can
   serve, and default to the newest as Rule 4 does.

## Constraints, not negotiable

- **No new dependency**, no CSS framework, no icon package, no JS library, no
  web font fetched from anywhere. The app runs offline against a local archive.
- **Hand-written CSS in files the app serves**, not a build step.
- **The four views keep working.** A view that stops working is a failure
  however good it looks.
- **Do not change what a view says.** The changelog's content is settled by
  Tasks 21, 26 and 29.

## Do not

- Reopen the scheme. It is signed off. If implementing it turns up something it
  gets wrong, **say so and ask** — do not quietly deviate.
- Remove a guard to fit Rule 2. Warn instead of refusing only where the archive
  makes the refusal unnecessary, and say which.
- Extend auto-lettering to `sweep` or `recover`.
- Fake a progress bar.

## Verification

- Every `--version` command reports the bundle it read, and reads the archived
  one when the label is captured. Show `extract --version 1.19` doing it.
- A label the archive does not hold warns unmissably and still works.
- `update` on today's install reports `1.20b` already captured, and takes no
  argument to do it.
- Bare `export` uses the newest capture and says so.
- `bundle` is a flag everywhere; `--label` is gone; the pairs are positional.
- `cli/__init__.py`'s examples match, and **no help text still claims the
  bundle does not state its version.**
- All four views render; the runner still streams, refuses a second run, and
  demands typed confirmation where it did. Say which commands gained a count.
- 49 captures render without 49 flat rows; commands grouped by tier;
  `--version` offers the archived labels.
- No external font, script or stylesheet: the page renders with the network off.
- Tests, ruff, mypy clean.

## If you need more

`context/decisions/app.md` for what the app is and is not, and 151–153 for the
runner's tiers; `cli/common.py` for the shared-argument pattern; `cli/logic.py`
for the guard and the incident behind it; `store/archive.py` for `by_label` and
`read_bundle`; `store/stated_version.py` for `stated_version` and `agrees_with`;
`templates/app/base.html` for the tokens.

## Decisions to record

The five rules above are the maintainer's, taken 2026-08-29, and are **not yet
numbered** — a Task 37 worker was live when they were taken, and the working
agreement is to report rather than claim a number. Number them into
`context/decisions/app.md` when you record them, with the reasoning, including
the 49-capture measurement behind Rule 3.
