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
| 5. Port the remaining data types | **batch 01 started** — world 6 |
| 6. Recipes, items, enemies | not started |
| 7. Upload package and docs | not started |

## Getting started

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements-dev.txt
```

## Extracting a version

The bundle is read straight out of the Steam install — no copying it out of the
`.asar`, no prettier, no pre-processing. `app.asar` is an Electron archive rather
than a directory, so the extractor reads the archive format directly.

Check what's installed:

```bash
python -m cli game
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
python -m cli extract --version 1.19
```

That writes one JSON file per data section to `sections/1.19/`, plus a
`_manifest.json` inventory of everything found, including the bundle's sha256 and
Steam build id so two extractions can be proven to come from the same file. On the
live bundle it takes about 14 seconds and produces 304 sections.

To read a bundle from somewhere else, pass it as an argument, or point at a
different install with `--game-dir`:

```bash
python -m cli extract path/to/N.js --version 1.19
```

Look at what came out:

```bash
python -m cli sections --version 1.19 --match jade
```

Or at what could not be evaluated (almost all of it is engine code, not data):

```bash
python -m cli sections --version 1.19 --failed
```

## Building the models

Turn the extracted sections into typed models and write them out:

```bash
python -m cli export --version 1.19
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
exported/<version>/repo/<Category>/<Name>.json    JSON, keyed by name
exported/<version>/list/<Category>/<Name>.json    JSON, ordered, every row
exported/<version>/ts/model/<name>Model.ts        TypeScript interfaces
exported/<version>/ts/enum/<name>Enum.ts          TypeScript enums
exported/<version>/ts/data/<Name>Repo.ts          the data, as TypeScript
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
python -m cli logic --version 1.19                             # what exists
python -m cli logic --version 1.19 ArbitraryCode                # its branches
python -m cli logic --version 1.19 ArbitraryCode CrystalSpawn   # one rule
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
python -m cli logic --version 1.19 --markdown
```

## Patch day

Extract the new version, then ask what changed:

```bash
python -m cli sections-diff 2.35 1.19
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
appears, disappears or stops evaluating shows up here immediately. In 3.0 a renamed
section produced an empty string and the missing data went unnoticed.

Add `--strict` to exit non-zero when anything appeared, vanished or broke.

## Development

```bash
.venv/Scripts/python -m pytest      # tests
.venv/Scripts/python -m ruff check .  # lint
.venv/Scripts/python -m mypy          # types, strict
```

- [docs/architecture.md](docs/architecture.md) — how the pieces fit together and why.
- [docs/adding-a-data-type.md](docs/adding-a-data-type.md) — the workflow for adding a model and repository.
