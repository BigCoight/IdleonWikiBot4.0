# Task 52 — What we say about a build is true

**Absorbs Task 53 (GIF determinism) and the README rewrite, under decision 94.**

Three defects, one subject: **the project makes claims about itself that are not
true, and none of them are detectable by the person reading them.** The archive
cannot say which version a capture is. The sprite export differs from itself, so
the archive files art that cannot be regenerated. The README describes a
codebase that no longer exists. Each on its own is a small fix; together they are
the reason a reader cannot trust an answer to *did the game change, or did we*.

## Phase 1 — The archive says which version it holds

Measured 2026-08-31 across all 50 captures: **48 hold the directory hash in
`manifest.version`**, the field meant for the human label. Only `1.20a` and
`1.20c` hold a real one. **`1.20b` — the label that headers changelogs and shows
in the app — appears in no manifest at all.**

- `index.stated` is the bundle's own claim and is **correct**. It is only ever
  `major.minor` (`1.20`) because that is all the bundle states. Do not change it,
  and **do not synthesise a suffix into it.**
- `manifest.version` is the human label. **Backfill it, or delete it and read the
  label from one place** — two fields that can disagree is the defect. The choice
  is the maintainer's; show what each costs.
- The 48 captures holding a hash stop holding one, and `1.20b` resolves or is
  shown not to exist.

## Phase 2 — The changelog does not blame the game for our rendering

On 1.20b→1.20c the changelog reports **247** changed rules by default and **20**
with `--rederive`, because the archive stores rendered text.

**The detection already exists and it already fired.** Decision 96's format
warning caught this pair on 2026-08-30 and said so in as many words, naming
`--rederive` and the exact command. Release 4.44.0 records both readings being
run: **247 against 20.** So do not build a detector; there is one.

**What it keys on is the hole.** 4.44.0's own words: *"the whole contamination
was Tasks 33 and 37's rendering changes and none of it touched a model's
shape."* `format_version` tracks the **shape of exported data**, declared by hand
per release. **A pure renderer change ships `format: false` and the warning never
fires.** It fired here only because something unrelated had bumped the counter.

- **A renderer identity has to exist**, separate from `format_version`, or a
  rendering change stays invisible. Propose one and get it agreed.
- **The warning is advisory, and the distorted report still prints in full below
  it.** That is the second half: 247 was printed, read, and carried forward as
  fact by more than one reader. Refuse, warn louder, or re-derive automatically —
  the maintainer's call.
- `diff/sections.py:135` already records `provenance` rather than trusting the
  manifest. **Extend that stance; do not write a second guard beside it.**

## Phase 3 — A GIF is the same twice

Two runs of unmodified code produce **590 GIFs of which 0 are byte-identical**.
Sizes match; the first difference is inside the global colour table.
`PYTHONHASHSEED=0` does not fix it.

**Cause found and confirmed by measurement**, not inference:
`core/sprites/transparent_gif.py:98` invents the transparency colour with
**unseeded `randrange`**, and `_adjust_palette` fills every unused slot of the
256-entry table with it. Seeding makes the same frames encode identically twice.
**It is the only unseeded RNG in the codebase** — every other use is
`random.Random(20260829)` or seeded by name.

- `random.seed()` at module scope is **not** the fix; it mutates global state for
  every caller. Prefer a deterministic search, or a `Random` seeded from the
  frame's own content. Bring both as diffs.
- The file is **vendored** from Pillow#4644 and its docstring says the algorithm
  is untouched deliberately, warning this is the code that is easy to tidy into a
  subtle colour shift. You are departing from it for the first time — say so in
  the docstring, and why.
- **Colours must not shift.** Byte-stable with the wrong picture passes every
  check except the one that matters.

## Phase 4 — A README that is true, written last

It runs **after** the three above, so it describes the settled state rather than a
moving one. Every claim is **re-derived, not edited**:

| Claim | Measured 2026-08-31 |
| --- | --- |
| flat `extract/ models/ export/ logic/ diff/ store/ app/ tools/ cli/` | `core/ models/ overrides/ repos/ reports/`, 13 under `core/` |
| "Both trees are gitignored"; "`archive/` is gitignored and local" | **`archive/` is tracked** — 351 files, paks in LFS (decision 140) |
| "the version number is **not in the bundle**" | the bundle states it; `store/stated_version.py` reads it |
| `extract path/to/N.js --version 1.19` | no positional argument; it is `--bundle` |
| 5 captured · 304 sections · 8 repositories · 997 branches | **50 · 314 · 150 · 1,069** |
| stage 5 "batch 01 started" | 130/159 ported, 09 blocked on the developer |

**Seven of twenty-one commands are undocumented**: `commands`, `naming`, `app`,
`sprites`, `recover`, `sweep`, `release`. `docs/commands.md` and
`docs/steam-manifests.md` exist and nothing links to them.

**Ask what the README is for.** It is a full tour of every command; at 21
commands and a GUI that does not scale, and **that is why it drifted** — a tour
must be rewritten by every task, so no task does. The alternative is a front door
pointing at `docs/commands.md`. Bring both as real drafts of the same two
sections.

## Already decided

Decisions 22, 96, 102, 140 stand and are not reopened. **Decision 22 governs all
four phases, prose included: a confident wrong sentence is worse than an admitted
gap.** 48 unknown labels reported honestly is a pass; 48 guesses is a fail.

## Acceptance

- **Every capture resolves to a label or is listed as unable to** — paste the
  count. No capture reports a directory hash as its version. `1.20b` resolves, or
  the report says plainly that no capture claims it.
- A changelog spanning a renderer change **cannot** silently report the distorted
  number. Paste both figures under the new behaviour.
- **Two full sprite runs: 590 of 590 byte-identical.** The whole export, twice,
  into two roots — not a sample.
- **The picture is unchanged**: for 20+ kept GIFs across idle/walking/death,
  every frame's RGBA pixels match the pre-change output.
  `reports/sprite-grids.md` and the console summary diff clean.
- **Every command line in the README runs** — paste the transcript. **Every
  number, with how it was checked**, as a table. Every `--help` command is
  documented or deliberately omitted with a reason. Every `docs/` file linked.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.
- `archive/` is not rewritten in place without the maintainer approving the diff
  for one capture first — it is tracked, and this touches 48 captures.

## If you need more

`context/state/logic.md` for the 247/20 measurement and the label table;
`context/state/structural.md` for the GIF finding and the asset-family bug it is
**not** an instance of; `context/decisions/archive.md` for 140;
`core/diff/sections.py:108-140` for the existing guard;
`core/sprites/transparent_gif.py:83-126` for the palette remap;
`overrides/README.md` for the house tone the README should match.
