# IdleonWikiBot 4.0

Reads game data out of the Legends of Idleon bundle and publishes it to
[idleon.info](https://idleon.info) and the wiki.

A rewrite of 3.0. The headline change is that the game code is now **parsed and
evaluated** rather than matched with regular expressions, which removed the
pre-processing step, the ~180-entry hand-maintained section registry, and the six
string-slicing helpers that stood in for a parser.

**This page is the front door.** It says what the project is, how to run it, and
where everything else is written down. It deliberately does not restate any
command's arguments -- [docs/commands.md](docs/commands.md) is generated from the
argument parser itself, so it cannot drift, and a README that copied it would.

## Status

| Stage | State |
|---|---|
| 1. Extraction — bundle to per-section JSON | **done** |
| 2. Model and repository base layer | **done** |
| 3. Vertical slice (`JadeUpgrade`, `ItemDetail`) | **done** — both verified against 3.0 at 2.28 |
| 4. Section diff report | **done** |
| 4b. Version archive, `update` and `changelog` | **done** — 51 captures |
| 5. Port the remaining data types | **130 of 159**; the outstanding 29 are blocked on the game's developer |
| 6. Recipes, items, enemies | not started |
| 7. Upload package and docs | not started |

## Where things live

```
idleonwikibot/    the code -- one package, so `python -m idleonwikibot` works
                  from a fresh clone with no install step
  core/           the machinery, in 12 subpackages: app, cli, diff, export,
                  extract, harness, logic, naming, save, sprites, store, tools
  models/ repos/  one row, and one table, of validated data
  overrides/      hand-confirmed TOML: data the package needs in order to run
  reports/        what the tools write for a person to read, never hand-edited

generated/        deletable at any moment; two commands rebuild all of it
  sections/ exported/ cache/
  exported/<version>/  repo, list, ts, logic and that build's changelog page

archive/          NOT regenerable, and the only copy there will ever be. Steam
                  overwrites the bundle in place, so a build not captured on the
                  day is gone. A sibling of `generated/`, never a child.

docs/ tests/ outside_data/
```

**`generated/` is gitignored. `archive/` is not** — 358 of its files are
committed, with the paks in Git LFS. That is deliberate and it was learned the
expensive way: the archive was local-only once, a stray `git worktree remove
--force` followed a junction into it, and seven captures, both bundles and both
paks went with it. 1.19's bundle was gone permanently. Everything under
`generated/` rebuilds from the installed game or from the archive; **an archived
input rebuilds from nothing.**

`outside_data/` is the other half of that: real cloud saves and answers recorded
from a running game, which this project cannot produce and cannot produce again.

## Getting started

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements-dev.txt
```

There is no install step and no `PYTHONPATH` to set. `python -m idleonwikibot`
puts the working directory on `sys.path` by itself, so every command works from
the repository root of a fresh clone.

Check what the Steam install holds:

```bash
python -m idleonwikibot game
```

```
install      : D:\SteamLibrary\steamapps\common\Legends of Idleon
steam build  : 25023609
last updated : 2026-08-31 08:04:50
bundle       : distBuild/static/game/N.js (25,006,984 bytes)
sha256       : 84cff975ded2a53343a48f0565bfc8468275b288af74ebca3fad5b9e0918c3ea

captured     : yes, as 84cff975ded2 (2026-08-31 08:13:28)
```

A capture shows its short hash where nobody has yet said what the build is
called, and its label once somebody has — the label is a person's word, and a
hash is not a person saying anything.

The bundle is read straight out of the Steam install — no copying it out of the
`.asar`, no prettier, no pre-processing. `app.asar` is an Electron archive rather
than a directory, so the extractor reads that format directly.

## The pipeline

Four commands, in order. Each takes `--version`, naming a build the archive
holds; omit it and the newest capture is used.

```bash
python -m idleonwikibot extract --version 1.20c   # bundle -> one JSON per section
python -m idleonwikibot export  --version 1.20c   # sections -> typed models
python -m idleonwikibot logic   --version 1.20c   # the game's formulas, readable
python -m idleonwikibot images  --version 1.20c   # the art, under readable names
```

On the current build that is **314 sections**, **165 repositories** in 711 files,
and **1,069 named rules** across 57 dispatching functions.

`--version` is the only way to name a build. **There is no positional argument
for a file**; `--bundle` and `--pak` take explicit paths when the file is not one
the archive holds.

### What `logic` is for

The game keeps its rules in a handful of enormous functions that dispatch on a
string, and each branch is one game rule buried under engine plumbing. What the
bundle contains:

```js
return(5*m._customBlock_Summoning("EventShopOwned",42,0)+(1+k._customBlock_GetTalent
Number(1,26)/100)*(1+(c.asNumber(a.engine.getGameAttribute("DNSM").h.BoxRewards.h.Cr
ystalSpawn)+p._customBlock_Shrine(6))/100)*(1+k._customBlock_GetTalentNumber(1,619)/...
```

What `python -m idleonwikibot logic --version 1.20c ArbitraryCode CrystalSpawn`
gives:

```
ArbitraryCode.CrystalSpawn
==========================

return (5 * Summoning("EventShopOwned", 42, 0) + (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100) * (1 + (cache.DNSM.BoxRewards.CrystalSpawn + (Shrine(6 = Crescent Shrine) + (Companions(171 = Armadillo) + CardBonus(14 = +{% Crystal Mob Spawn Chance)))) / 100) * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100) * (1 + StampBonus("CrySpawn") / 100))
    / 2000

calls: CardBonus, Companions, Shrine, StampBonus, Summoning, Talent
reads: DNSM
```

The numeric ids are looked up in the extracted data, so `Talent(1, 26)` says
which talent it is. It is a **rewriter, not an evaluator**: nothing is computed
or guessed, and anything it cannot simplify is printed unchanged rather than
dropped, so the output always accounts for the whole original.

## Patch day

One command. It reads the installed build, runs the whole pipeline over it, files
the result in the archive, and prints what changed since the last capture:

```bash
python -m idleonwikibot update
```

**Nothing is named by hand.** The build states its own base version in
`RANDOlist`, and where that base is already captured this is a hotfix of it and
takes the next unused letter. `--label` exists for when that inference is wrong.

The bundle is identified by its `sha256` and the hash is checked before any work
is done, so running it again on an install that has not been patched costs a few
hundred milliseconds and a sentence saying which capture it already is, rather
than a re-extraction. `--force` rebuilds anyway. The report is four
comparisons — inventory, data, rules, art — with inventory first, because a
section that appeared means the bot is not reading something the game now ships
and that outranks any number moving. It is also written to
`generated/exported/<label>/changelog.md`.

`changelog` re-runs the whole report out of the archive, and each of the four
comparisons is a command of its own against any pair of captures:

```bash
python -m idleonwikibot changelog     1.20b 1.20c   # all four, out of the archive
python -m idleonwikibot sections-diff 1.20a 1.20c   # what the bundle gained or lost
python -m idleonwikibot data-diff     1.20a 1.20c   # which rows and fields moved
python -m idleonwikibot logic-diff    1.20a 1.20c   # which rules changed
python -m idleonwikibot assets-diff   1.20a 1.20c   # what art changed
```

**`changelog` reads the archive; the four `*-diff` commands read the live
`generated/` trees.** So a `*-diff` pair needs both versions extracted and
exported locally, and says which command would write the missing one when they
are not.

Because sections are *discovered* rather than registered by hand, a section that
appears, disappears or stops evaluating shows up immediately. In 3.0 a renamed
section produced an empty string and the missing data went unnoticed. `--strict`
on any of them exits non-zero when anything changed.

To see what one extraction found, without comparing anything:

```bash
python -m idleonwikibot sections --version 1.20c --match jade
```

```
reading C:\Users\AJZul\Desktop\IdleonWork\wt-52\generated\sections\1.20c\_manifest.json
JadeUpg                                          50 entries

1 section(s) with status 'extracted'
```

`--failed` lists what could not be evaluated instead, almost all of which is
engine code rather than data.

### The archive

```bash
python -m idleonwikibot archive list
```

```
label    bundle        steam      captured             format inputs      held
1.20b    f189f5ea7665  24938667   2026-08-31 07:55:42  6      bundle+pak  manifest:314 assets:18311 rules:1070 data:165
1.20     399de2ced67d  -          2026-08-31 07:53:40  6      bundle+pak  manifest:314 assets:18311 rules:1070 data:165
...
51 capture(s), oldest first. Order is capture order.
```

A build is identified by its bundle hash, and **the label is data**: it lives in
`overrides/archive/versions.toml` keyed by hash, so renaming a capture edits one
line and touches no archived byte. Capture order is not label order — the game
was renumbered, so `1.19` is newer than `2.35`.

**An archived artefact is never rewritten**, so what a capture holds is what
each build looked like to us on the day. When our own models or our rewriting of
the game's logic change, that makes an old capture stale against a new one — and
**a command that asked for a comparison re-derives it rather than warning about
it**, rebuilding both sides from their archived bundles with today's code. Every
report says which of the two questions it answered, and `--at-the-time` asks for
the artefacts as each capture recorded them instead. Nothing re-derives that a
command did not ask for.

A re-derivation is the whole pipeline over 23.5 MB of JavaScript — 144 seconds
and 124 MB per build, measured — and is then cached, so the same pair afterwards
is milliseconds. The app serves that cache and builds one on the page, with the
reason and the wait shown, where there is nothing to serve.
`archive rederived --prune` clears entries this code can no longer use.

## What the project does not know

```bash
python -m idleonwikibot naming --version 1.20c
```

```
save slot           2270 rows  confirmed    0  proposed 1191  rejected   0  unreachable  1079
section index        500 rows  confirmed   84  proposed  347  rejected   0  unreachable    69
slot span              7 rows  confirmed    3  proposed    1  rejected   0  unreachable     3
rule input           600 rows  confirmed    0  proposed  433  rejected   0  unreachable   167
asset family         354 rows  confirmed   36  proposed   28  rejected   0  unreachable   290
dispatch function    236 rows  confirmed   56  proposed    0  rejected   0  unreachable   180
unread table         136 rows  confirmed    0  proposed    4  rejected   0  unreachable   132
```

`unreachable` means no route reaches it — not that nobody has got round to it.
Those become questions in `reports/questions-for-the-developer.md`. A name with
evidence but nobody's word for it stays `proposed` and never reaches a page
unless `--with-proposals` is passed, where it is marked `?` rather than `=`. A
confident wrong name is worse than an admitted gap, and that rule governs the
prose here as much as the data.

## Sprites

```bash
python -m idleonwikibot sprites --version 1.20c
```

Cuts each monster's sheet into its idle, walking and death animations — **590
GIFs** on the current build, a few minutes' work. `images` writes the stills;
this writes the animations, and it is a separate command because cutting 219
sheets is time the great majority of image exports do not want to spend.

## Development

```bash
.venv/Scripts/python -m pytest        # 2,375 tests
.venv/Scripts/python -m ruff check .  # lint
.venv/Scripts/python -m mypy          # types, strict, over the whole tree
```

Bare `pytest` runs everything. Two markers subtract and only when asked:
`-m "not archive and not slow"` is the development loop.

## The rest of the manual

- **[docs/commands.md](docs/commands.md)** — every command and every argument,
  25 of them. Generated from the parser by `commands --write`, so it is the one
  page that cannot go stale.
- [docs/app.md](docs/app.md) — the local app: how to start it, what each page
  shows, every route it answers, and which two of them write.
- [docs/architecture.md](docs/architecture.md) — how the pieces fit together, and
  why.
- [docs/adding-a-data-type.md](docs/adding-a-data-type.md) — the workflow for
  adding a model and repository.
- [docs/steam-manifests.md](docs/steam-manifests.md) — recovering a lost build
  from Steam, which is where `recover` and `sweep` are explained.
- `idleonwikibot/overrides/README.md` — the hand-maintained data, and what
  evidence an entry in each folder needs.
- `idleonwikibot/reports/README.md` — which tool writes which report.
