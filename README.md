# IdleonWikiBot 4.0

Reads game data out of the Legends of Idleon bundle and publishes it to
[idleon.info](https://idleon.info) and the wiki.

A rewrite of 3.0. The headline change is that the game code is now **parsed and
evaluated** rather than matched with regular expressions, which removed the
pre-processing step, the ~180-entry hand-maintained section registry, and the six
string-slicing helpers that stood in for a parser.

## Status

| Stage | State |
|---|---|
| 1. Extraction — bundle to per-section JSON | **done** |
| 2. Model and repository base layer | **done** |
| 3. Vertical slice (`JadeUpgrade`, `ItemDetail`) | **done** — both verified against 3.0 at 2.28 |
| 4. Section diff report | **done** |
| 4b. Version archive, `update` and `changelog` | **done** — 5 versions captured |
| 5. Port the remaining data types | **batch 01 started** — world 6 |
| 6. Recipes, items, enemies | not started |
| 7. Upload package and docs | not started |

## Where things live

```
idleonwikibot/    the code -- one package, so `python -m idleonwikibot` works
                  from a fresh clone with no install step (decision 102)
  extract/        bundle -> per-section JSON
  models/ repos/  one row, and one table, of validated data
  export/         JSON, ordered JSON and TypeScript
  logic/          the game's compiled formulas, rewritten
  diff/ store/    comparing versions, and archiving them
  app/ tools/ cli/  the local server, the evidence miners, the commands
  templates/      jinja2, shipped with the code
  overrides/      hand-confirmed TOML: data the package needs in order to run

generated/        deletable at any moment; two commands rebuild all of it
  sections/ exported/ cache/
  exported/<version>/  repo, list, ts, logic and that build's changelog page

archive/          NOT regenerable, and the only copy there will ever be. Steam
                  overwrites the bundle in place, so a build not captured on the
                  day is gone. It is a sibling of `generated/`, never a child.

tests/ docs/
```

Both trees are gitignored. The difference between them is the reason they are not
one directory: everything under `generated/` can be rebuilt from the installed
game, and nothing under `archive/` can be rebuilt from anything.

## Getting started

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements-dev.txt
```

There is no install step and no `PYTHONPATH` to set. `python -m idleonwikibot`
puts the working directory on `sys.path` by itself, so every command below works
from the repository root of a fresh clone.

## Extracting a version

The bundle is read straight out of the Steam install — no copying it out of the
`.asar`, no prettier, no pre-processing. `app.asar` is an Electron archive rather
than a directory, so the extractor reads the archive format directly.

Check what's installed:

```bash
python -m idleonwikibot game
```

```
install      : D:\SteamLibrary\steamapps\common\Legends of Idleon
steam build  : 23860451
last updated : 2026-08-23 19:05:56
bundle       : distBuild/static/game/N.js (24,606,572 bytes)
sha256       : 1251d9b28be3955e95e818e92bfb3d903651d27fa1b57ea48f7fb617ae4d51cc
```

Then extract. The version number is **not in the bundle** — the game fetches it
from the server — so you supply it:

```bash
python -m idleonwikibot extract --version 1.19
```

That writes one JSON file per data section to `generated/sections/1.19/`, plus a
`_manifest.json` inventory of everything found, including the bundle's sha256 and
Steam build id so two extractions can be proven to come from the same file. On the
live bundle it takes about 14 seconds and produces 304 sections.

To read a bundle from somewhere else, pass it as an argument, or point at a
different install with `--game-dir`:

```bash
python -m idleonwikibot extract path/to/N.js --version 1.19
```

Look at what came out:

```bash
python -m idleonwikibot sections --version 1.19 --match jade
```

Or at what could not be evaluated (almost all of it is engine code, not data):

```bash
python -m idleonwikibot sections --version 1.19 --failed
```

## Building the models

Turn the extracted sections into typed models and write them out:

```bash
python -m idleonwikibot export --version 1.19
```

```
  ItemDetailRepo              2441 rows   2439 keyed
  JadeUpgradeRepo               50 rows     47 keyed
  SummonUpgradeRepo             82 rows     81 keyed
  ...
8 repositories -> exported/1.19  (16 files)
```

That writes, mirroring 3.0's layout:

```
generated/exported/<version>/repo/<Category>/<Name>.json    JSON, keyed by name
generated/exported/<version>/list/<Category>/<Name>.json    JSON, ordered, every row
generated/exported/<version>/ts/model/<name>Model.ts        TypeScript interfaces
generated/exported/<version>/ts/enum/<name>Enum.ts          TypeScript enums
generated/exported/<version>/ts/data/<Name>Repo.ts          the data, as TypeScript
```

The keyed view leaves out placeholder rows (`FILLER`, `UNDER CONSTRUCTION`) and
keeps the first of any duplicate name. The ordered view keeps **everything**,
because the game indexes into these arrays and a missing entry would shift every
later one.

`--only SeedInfoRepo` builds a single repository. `--strict` turns a bad value
from a warning into an error, for verification runs. `--no-typescript` skips the
TypeScript half.

Enums are declared on the models, which buys two things: a real TypeScript enum
on the site, and validation here. An item carrying a `typeGen` the game has just
invented fails loudly rather than flowing through as an unrecognised string.

```ts
export interface ItemDetailModel {
    typeGen: TypeGenEnum,
    ...
}

new ItemDetailBase("Copper", <ItemDetailModel>{
    "typeGen": TypeGenEnum.bOre,
    ...
})
```

## Deciphering the game's formulas

The game keeps its rules in a handful of enormous functions that dispatch on a
string. In 1.19 there are **56 of them holding 997 named branches** — and each
branch is one game rule, buried under engine plumbing.

```bash
python -m idleonwikibot logic --version 1.19                             # what exists
python -m idleonwikibot logic --version 1.19 ArbitraryCode                # its branches
python -m idleonwikibot logic --version 1.19 ArbitraryCode CrystalSpawn   # one rule
```

What the bundle contains:

```js
return(5*m._customBlock_Summoning("EventShopOwned",42,0)+(1+k._customBlock_GetTalent
Number(1,26)/100)*(1+(c.asNumber(a.engine.getGameAttribute("DNSM").h.BoxRewards.h.Cr
ystalSpawn)+p._customBlock_Shrine(6))/100)*(1+k._customBlock_GetTalentNumber(1,619)/...
```

What you get:

```
return (5 * Summoning("EventShopOwned", 42, 0)
    + (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100)
    * (1 + (DNSM.BoxRewards.CrystalSpawn + Shrine(6 = Crescent Shrine)) / 100)
    * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100)
    * (1 + StampBonus("CrySpawn") / 100)
    * (1 + CardBonus(14 = +{% Crystal Mob Spawn Chance) / 100)) / 2e3

calls: CardBonus, Shrine, StampBonus, Summoning, Talent
reads: DNSM
```

The numeric ids are looked up in the extracted data, so `Talent(1, 26)` says which
talent it is. Add a lookup for another call in `overrides/logic_ids.toml`.

It is a **rewriter, not an evaluator**: nothing is computed or guessed, and
anything it cannot simplify is printed unchanged rather than dropped, so the
output always accounts for the whole original.

To write the lot out as browsable markdown — one page per function, each rule a
section, with links between rules that reference each other:

```bash
python -m idleonwikibot logic --version 1.19 --markdown
```

## Patch day

One command. It reads the installed build, runs the whole pipeline over it, files
the result in the archive, and prints what changed since the last capture:

```bash
python -m idleonwikibot update --label 1.20
```

The bundle is identified by its `sha256`, so running this again on an install
that has not been patched costs a read and a sentence:

```
already captured as 1.19 (1251d9b28be3, captured 2026-08-24 21:51:14)
Nothing was rebuilt. Pass --force to do it anyway.
```

The report is four comparisons, inventory first -- a section that appeared means
the bot is not reading something the game now ships, and that outranks a number
moving. It is also written to `generated/exported/<label>/changelog.md`, beside that
build's other output, because a report that only reaches the scrollback
accumulates nothing.

### The archive

The game carries no version number and Steam overwrites the bundle in place, so
everything a comparison reads exists only until the next patch. `archive/` keeps
both the game's own inputs and what our code made of them:

```
archive/
  index.json              the register, in capture order
  bundles/<hash>.js.gz    the game's N.js, 23.5 MB -> 4.2 MB
  paks/<hash>.pak         default.pak, 41 MB, stored raw -- it does not compress
  <hash>/
    manifest.json         section inventory
    assets.json           asset list, with content hashes
    rules.json            deciphered logic
    data.json             every keyed repository, merged
  blobs/<aa>/<hash>.png   frozen; the image store as it stood before Task 16
```

**The inputs are the half that cannot be replaced**, and they are archived on
every capture with no flag to remember. The derived directory beside them is what
our code produced *at the time*, kept because that is the only record of what we
saw -- 25.7% on top of a 45.6 MB capture.

A build is identified by its bundle hash. **The label is data**: it lives in
`overrides/versions.toml`, keyed by hash, so renaming a capture edits one line and
touches no archived byte. `archive/index.json` is in **capture** order, which is
not label order -- the game was renumbered, so `1.19` is newer than `2.35`.

```bash
python -m idleonwikibot archive list                       # what is captured, and what it holds
python -m idleonwikibot archive capture --version 1.19     # import what is on disk
python -m idleonwikibot archive relabel 1.20 1.20a         # rename, touching no archived byte
python -m idleonwikibot archive forget 1.20                # remove; keeps the inputs
python -m idleonwikibot changelog                          # the last two
python -m idleonwikibot changelog 1.19 1.20 --rederive     # ... rebuilt from the bundles
python -m idleonwikibot images --version 1.20              # the art, under readable names
```

`archive/` is gitignored and local. Note what that means: everything under
`generated/` is gitignored too, but it rebuilds from the installed game or from
the archive, and **an input rebuilds from nothing**. Back it up somewhere that is
not this machine.

#### At-the-time, and re-deriving

An archived artefact is never rewritten, so a comparison reads what each build
looked like *to us on the day*. When our own models change, that makes an old
capture stale against a new one and the diff reports our change as the game's --
1.19 to 1.20 once said `CardRepo: +1 ~272` when the game had changed one card.

The fix is `--rederive`: rebuild both captures from their archived bundles with
today's code, into `generated/cache/` rather than into `archive/`. Every report says which
of the two it did, and a comparison across differing **format versions** warns
and points at the switch. A capture with no archived bundle cannot be re-derived
at all, and the tool says so rather than doing half the job.

#### The art

Two stores, because neither replaces the other. `generated/cache/blobs/` is keyed by
content hash and deduplicated across every version, so art a patch has since
redrawn is still readable; `generated/exported/<v>/images/` is ordinary PNGs named
the way a person would name them. Both are gitignored and both rebuild from an
archived pak.

Names are not unique, so they are made unique rather than assumed to be: measured
on 1.20, 352 display names cover 1,566 images and `DONTFILL` alone covers 278, so
a shared name becomes `DONTFILL (Ccards27).png`. The 76.1% with no display name
keep the game's own internal name, which is unique across all 17,440.

The files sit in a directory per family -- `UISkillIcon/` holds all 690 of them
(decision 123) -- inside a folder for whatever accounts for them. **The
repository decides that** where one does (decision 125): the 2,412 pictures whose
filename is an item's internal name go to `Item/`, the 112 that are a monster's
go to `Enemies/`, and a family with a confirmed binding goes to that repository's
category. The other 76% have no repository behind them, so their folder is
clustered from the family names instead -- `aBrewBar` and `aBrewBox` under
`aBrew/` -- and `overrides/asset_groups.toml` overrides that wherever the names
do not say enough, as with the cards (decision 124).

A family needs two members to earn a directory, because 2,377 of the 3,284 have
exactly one; those and the images with no trailing number go to `_loose/`. The
game's 2,244 `_x1` copies are left out entirely -- they stay in the catalogue,
which is what the asset diff reads, but nobody wants to scroll past a second copy
of every picture (decision 126). On 1.20a that is 15,196 files under 309
top-level folders, with none loose among them. Names do not change with the
layout: uniqueness stays global, so a picture is not renamed by gaining or losing
a sibling.

A capture that lacks an artefact records that it lacks it, and a comparison that
needs a missing one says which command writes it rather than reporting no
changes:

```
4. ASSETS -- what art was added, removed or redrawn

1.18 has no assets.json, so what art was added, removed or redrawn cannot be
compared.
It is written by:
    python -m idleonwikibot extract --version 1.18 --pak <that build's default.pak>
```

### The comparisons on their own

Each is also a command, against the live `generated/sections/` and `generated/exported/` trees:

```bash
python -m idleonwikibot sections-diff 2.35 1.19    # what the bundle gained or lost
python -m idleonwikibot data-diff 1.18 1.19        # which rows and fields moved
python -m idleonwikibot logic-diff 1.18 1.19       # which rules changed
python -m idleonwikibot assets-diff 1.18 1.19      # what art changed
```

```
NEW sections (44)
    ArcaneUpg
    CompassUpg
    LegendTalents
    Research
    Spelunky
    Titans
    TournyStuff
    ZenithMarket
    ...
```

Because sections are *discovered* rather than registered by hand, a section that
appears, disappears or stops evaluating shows up here immediately. In 3.0 a
renamed section produced an empty string and the missing data went unnoticed.

Add `--strict` to any of them to exit non-zero when anything changed.

## Development

```bash
.venv/Scripts/python -m pytest      # tests
.venv/Scripts/python -m ruff check .  # lint
.venv/Scripts/python -m mypy          # types, strict
```

- [docs/architecture.md](docs/architecture.md) — how the pieces fit together and why.
- [docs/adding-a-data-type.md](docs/adding-a-data-type.md) — the workflow for adding a model and repository.
