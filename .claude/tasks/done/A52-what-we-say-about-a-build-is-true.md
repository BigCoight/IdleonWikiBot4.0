# Task A52 — What we say about a build is true

**Absorbs Task A53 (GIF determinism) and the README rewrite, under decision 94.**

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
was Tasks A33 and A37's rendering changes and none of it touched a model's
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

## Phase 5 — The seven slot spans get their names

Task A50 built the span as a first-class subject and shipped it empty:
`naming --version 1.20d` reports **`slot span  7 rows  confirmed 0  proposed 0
unreachable 7`**. The renderer already detects and annotates them — that is where
`# walks save.TowerInfo[9..17]` comes from. **What is missing is only the name.**

**Why no route reaches them, which is the finding this phase rests on.** Every
naming route keys on a slot being read *individually* somewhere the game attaches
a word to it. A span is by definition read only in bulk inside a loop. Measured:
in every container that has a span, the indices that *are* named sit outside it —
Divinity names 24,25,26,27,39 against a span of 12..23; Ninja names 100+ against
60..99; **FarmUpg names 1 and 19 against a span starting at 20.** So this is a
structural blind spot, not an oversight, and no amount of re-running the existing
routes will fill it.

### Where the evidence may come from, and the trap that is already caught one reader

Idleon Efficiency is on disk at
`C:/Users/AJZul/Downloads/idleon-efficiency-main/idleon-efficiency-main`.

**Only IE's own reading of save data counts.** Its `data/domain/world-*/**.tsx`
files interpret the save — `divinityData[...]`, `dreamData[...]`,
`upgradesData.slice(...)` — and that is real, independent evidence.

**`data/domain/data/*Repo.ts` is generated from this bot's own output and is
circular.** A name taken from `BuildingRepo.ts` is our data returning to us
wearing a different hat, and confirms nothing. The maintainer, 2026-08-31:
*"Dont look at the repos, those are built from our bot. Only look at the
data/save data sections."* **This trap has already fooled one reader** — the
scoping pass for this phase "confirmed" `TowerInfo[9..17]` out of `BuildingRepo.ts`
and had to withdraw it. Commented-out lines in IE do not count either; several
files carry pasted game source behind `//`.

### Leads found while scoping — verify, do not adopt

Each is a genuine save-data read. **Confirm each against the bundle before
recording it**, and give it a verdict like any other name:

| Span | Lead | Where |
| --- | --- | --- |
| `save.Divinity[12..23]` | the god each character is linked to | `world-5/divinity.tsx:161` `divinityData[playerIndex + 12]`, over 12 characters; `:178` *"24 is … after 12 characters worth of god/mantra info"* |
| `save.Dream[2..15]` | Equinox upgrade levels | `world-3/equinox.tsx:260` `dreamData[upgrade.index + 2]`. **`:269` also reads `[2]` as the active-challenge count** — resolve which, or record both |
| `save.FarmUpg[20..99]` | Exotic Market levels | `world-6/farming.tsx` `upgradesData.slice(20, 100)` — same offset, same extent |
| `save.Number2Letter[0..9]` | the ten digits' letter forms | The container names itself; no external source needed |

**`save.TowerInfo[9..17]` has no valid IE evidence.** IE never reads it outside a
`*Repo.ts` or a comment. The loop compares `> 50` and sums the excess, so the
slots are levels of *something* — that much is the bundle's own word. What they
are levels of is open.

**`save.Ninja[60..99]` and `save.CogOrder[228..251]` are not covered at all** — IE
reads `ninjaData` only at 100 and above, and never reads `CogOrder`.

**Decision 22 governs every gap above: an unnamed span goes to
`reports/questions-for-the-developer.md`, named with its container. Do not invent
a plausible name for any of them.**

**One cross-check worth repeating on whatever you confirm.** IE gives
`FarmUpg[1]` as `magicBeansOwned` and `[19]` as `instaGrowToolLeft`; our
overrides independently say "Magic beans owned" and "Insta-grow tools left". Two
sources agreeing where they overlap is what makes a lead into evidence.

### What to build

- **The schema takes a span.** Today `SectionIndex.index` is a single `int`
  (`repos/overrides.py:222`). A span needs a first and last, and it must not
  break the 4,095 single-index entries that exist.
- **A span name reaches the rendered logic** the way an index name does —
  `# walks save.TowerInfo[9..17 = the nine towers' levels]` or better. Confirmed
  binds; proposed shows only behind `--with-proposals`, marked `?`.
- **`naming` reports the spans as confirmed**, and the review view can edit them.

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
- **Every one of the 7 spans has a verdict**, and `naming` reports it. A span
  with no save-data evidence is `unreachable` and appears in
  `reports/questions-for-the-developer.md` — **that is a pass, not a failure.**
  Paste the count and say which source settled each name.
- **No name in the result traces to a `*Repo.ts`.** State how you checked.
- **The rendered logic shows a span's name**, and the 4,095 single-index entries
  still load and still bind.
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
