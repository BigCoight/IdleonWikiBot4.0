# Task A43 — Patch day, and the first live test of the naming scheme

**Status: ready.** Task A42 merged at 4.43.0 and the tree is clear. This task
writes to `archive/`, so step 2's queue guard still runs first.

The maintainer, 2026-08-30: *"New update today… get the new bundle from steam,
update and run our suite of commands on the new update. Lets see if the naming
scheme works."*

**Everything below is measured, not assumed. The build is already installed.**

---

## What landed

| | |
| --- | --- |
| Steam build | **25015373**, 2026-08-30 10:16 local |
| `sha256` | `9772dd7f002f…` |
| Bundle | **25,006,735 bytes**, up 54,706 from 1.20b's 24,952,029 |
| Depot manifest | `2042050988303529683`, 321,941,551 bytes, 466 chunks (1.20b was 463) |
| In the archive | **no** |

**It is downloaded already** — the maintainer updated through Steam on
2026-08-30, so `recover`/`sweep` and steamcmd are **not needed**. `update` reads
the installed build.

## The naming scheme's first live test, and the answer is already known

**The new build's `RANDOlist` still states `v1.20`**, exactly as 1.20b's does.
Read off the installed bundle before this brief was written:

```
Royal_Guardian_v1.20
_back_to_work_on_v1.22            <- a teaser, not a banner
_Mobs_coming_next_update_in_v1.60 <- a teaser, not a banner
```

So this is a **third hotfix of 1.20, not a 1.21**, and Task A40's Rule 3 should
name it **`1.20c`** with nothing typed:

> base version from `RANDOlist` → `1.20`; base already in the archive → hotfix;
> `1.20`, `1.20a`, `1.20b` present → **next unused letter is `c`**.

**Rule 3 shipped hours ago and has never seen a real patch.** `update --version`
is already documented as an override *"for when that inference is wrong"*. This
is the first time anything has been at stake on it.

**Run `update` with no `--version` and let it name the build.** That is the
test. If it says anything other than `1.20c`, stop and report before capturing —
`--force` exists but a wrong label in a committed archive is a commit to revert
and a `versions.toml` row to unpick.

Three things to check while it happens, because they are the parts of the scheme
that have never fired together:

- **`stated_version` found the banner by shape, not by index.** It sits at a row
  that moves whenever the developer adds one. Confirm it read `1.20` and not one
  of the two teasers — `_back_to_work_on_v1.22` is exactly the string that would
  produce a confident wrong `1.22`.
- **`capture()` refuses a label the build contradicts.** `1.20c` against a stated
  `1.20` must pass by the hotfix-suffix rule. Say that it did.
- **`next_label` offers rather than enforces.** Confirm it is offering `c` off
  the three that exist, not off a count.

---

## The trap in this patch, and it is not the game

**Every one of the 49 captures is stamped `formatVersion: 3`. `pyproject.toml`
now says `format_version = 5`.**

So `1.20b → 1.20c` is the **first comparison in this project's history that
crosses a real format boundary** — and decision 96 built the warning for exactly
this and has never had it fire on a pair that mattered (Task A19 found it stuck at
0 on both sides of a 68-vs-150-repository pair).

Between the two stamps sit Tasks A33 and A37, which rewrote how the logic *renders*:
counters renamed to `index`, ternary ladders unfolded into `if`/`elif`, `for (…)`
becoming `while`, `!` becoming `not`, `e++` becoming `+= 1`, brackets dropped.
**A plain `changelog 1.20b 1.20c` will report those as things the game did.**

**Expect a large fake logic diff, and do not report it as a patch.** This is
`state/findings.md`'s second pattern in its purest form: *when a comparison
reports implausibly much changing, suspect the comparison.*

**`changelog --rederive` is the fix and this is what it was built for.** 1.20b
has its bundle and its pak, so it can be rebuilt with today's code and compared
like for like. Run **both**, report **both**, and say plainly which number is the
game and which is us:

- plain — what the archive holds, at-the-time on both sides
- `--rederive` — both sides through today's pipeline

**Say whether the format warning actually fired.** If it did not, that is a
finding worth more than the patch report: the mechanism would be right and
nothing feeding it, for the second time.

---

## The suite, in this order

`update` does extraction, export, logic, capture and the changelog in one. Run it
first, then the rest against the new capture.

| | What it should answer |
| --- | --- |
| `update` | names the build, captures it, prints what changed |
| `changelog 1.20b 1.20c` and again `--rederive` | the two readings above |
| `sections-diff`, `assets-diff`, `logic-diff`, `data-diff` | the four, individually, for the counts `update` summarises |
| `images` | the art, under readable names |
| `sprites --report` | the sheets, and whether any new monster arrived without a grid |
| `export` and `validate` | row and problem counts |
| `commands` | the new cheat sheet, against a real patch's worth of work |

**`export` and `logic` take no `--version` now** (Rule 4 — bare means the newest
capture). Use the bare form at least once and confirm it picks `1.20c` and says
so. That is Rule 4's first live test and it costs nothing to include.

### What a new build stresses that nothing else does

- **A section the extractor has never seen.** `sections-diff` names new and newly
  *failing* sections. A newly failing one is the only result here that is a defect
  rather than news.
- **A `typeGen` no model claims** (decision 79) — counted as a problem, never
  dropped.
- **A sprite sheet with no derivable grid.** The audit withholds rather than
  writing a monster sliced down the middle; a new one arriving unresolved is
  expected, not a failure.
- **A new `_customBlock_` the corpus does not cover.** The bundle defined 236 and
  the corpus covered 57; report both numbers again.

---

## Do not

- **Do not pass `--version` unless the inference is wrong**, and if it is, say
  what it produced and why before overriding it.
- **Do not report the format-boundary diff as a game change.**
- Do not capture while anything else is in flight — a capture taken during
  another task's work once baked a half-ported export into the archive.
- Do not re-derive anything into `archive/`. Re-derivation writes to the cache
  outside it.
- Do not fix a defect this turns up. **Report it and let it be scoped.** A patch
  day that also changes the code cannot say which of the two moved a number.

## Verification

- `update` names the build **`1.20c`** with no argument, and you paste the line
  where it says so.
- The capture is in `archive/`, its inputs beside it, and `archive list` shows it
  as the newest with `bundle+pak`.
- Both changelog readings are run and reported, with the format warning quoted or
  its absence reported as a finding.
- All four diffs run individually.
- `images` and `sprites` complete; `_index.json` reconciles by file.
- Bare `export` picks the newest capture and says so.
- Tests, `ruff`, `mypy --strict` clean **before** the capture and **after** —
  a patch can break a repository, and that is news rather than a fault.
- `generated/exported/latest/` refreshed, and its `git diff` is the patch.

## Report

**Lead with the naming scheme**, since that is what was asked. Then the patch:
what the game changed, separated from what we changed. Then anything that broke.

State the counters again at the end — repositories, rows, problems, rules,
assets named, `_customBlock_` coverage — because a patch moves every one of them
and the board's numbers are from 1.20b.

## If you need more

`context/decisions/archive.md` for 27, 88, 90, 96 and the labelling rules;
`context/decisions/app.md` for Task A40's five CLI rules;
`context/state/findings.md` — read *"The patterns that keep repeating"* first,
and the patch-day section under it, which is the last time this was done;
`idleonwikibot/core/store/stated_version.py` for what the naming test turns on.
