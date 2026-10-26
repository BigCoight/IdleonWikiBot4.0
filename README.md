# IdleonWikiBot 4.0

Reads the game data out of the Legends of Idleon bundle, keeps every build in an
archive, reports what each patch changed, and publishes the data to the
[IdleOn wiki](https://idleon.wiki).

The game code is **parsed and evaluated**, not matched with regular expressions:
every data section the bundle defines is found and read without a list of them
being kept by hand, so a section that appears in a patch is reported the day it
appears.

**This page is the front door.** It says what the project is, how to run it, and
where everything else is written down.

## Where things live

```
idleonwikibot/    the code -- one package, so `python -m idleonwikibot` works
                  from a fresh clone with no install step
  core/           the machinery: extraction, export, the logic rewriter, the
                  archive, the comparisons, the app, the wiki, the commands
  models/ repos/  one row, and one table, of validated game data
  overrides/      what a person worked out, as TOML: the package needs it to run
  reports/        what the tools write for a person to read; never hand-edited

generated/        deletable at any moment; `update` and the archive rebuild it
  sections/<version>/   one JSON file per data section of a build
  exported/<version>/   the exports, the rules and the build's changelog

archive/          every captured build, and the only copy there will ever be
archive-server/   snapshots of the values the game's server holds
docs/ tests/
```

**`generated/` is gitignored and `archive/` is not.** Everything under
`generated/` rebuilds from the archive. The archive rebuilds from nothing: Steam
overwrites the bundle in place, so a build not captured on the day it is
installed is gone.

`tests/fixtures/outside_data/` holds what this project cannot produce itself and cannot produce
again: real cloud saves, and answers recorded from a running game.

## Getting started

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements-dev.txt
```

There is no install step and no `PYTHONPATH` to set: `python -m idleonwikibot`
puts the working directory on `sys.path` itself, so every command works from
the repository root of a fresh clone.

Check what the Steam install holds:

```bash
python -m idleonwikibot game
```

```
install      : D:\SteamLibrary\steamapps\common\Legends of Idleon
steam build  : 25394689
last updated : 2026-09-22 09:49:38
bundle       : distBuild/static/game/N.js (25,160,946 bytes)
sha256       : 49a106e5ea60bd6eb3ec36173b7f43720a2805329d1fe08a4fada822c617165c

captured     : yes, as 1.22 (2026-09-22 09:53:48)
```

The bundle is read straight out of the Steam install -- no unpacking, no
reformatting. A build is identified by that hash, and its name (`1.22`) is a
label kept beside it.

## Patch day

```bash
python -m idleonwikibot update
```

One command reads the installed build, extracts and exports it, files it in the
archive, names it, and prints what changed since the previous capture: the
sections the bundle gained or lost, the rows and fields that moved, the rules
that changed, the art that was redrawn. [docs/workflow.md](docs/workflow.md)
walks through it, and through publishing the result.

To look at any two captures again:

```bash
python -m idleonwikibot changelog 1.21 1.22
python -m idleonwikibot app          # the same, and the rest, in a browser
```

## The pipeline

`update` runs these; each is also a command of its own, and each takes
`--version` to name a build the archive holds.

```bash
python -m idleonwikibot extract --version 1.22   # bundle -> one JSON per section
python -m idleonwikibot export  --version 1.22   # sections -> repositories -> JSON and TypeScript
python -m idleonwikibot logic   --version 1.22   # the game's rules, readable
python -m idleonwikibot images  --version 1.22   # the art, under readable names
```

What `export` writes -- the JSON, the TypeScript, the `GameText` class and the
format version a consumer watches -- is in [docs/export.md](docs/export.md).
`archive list` shows every capture and what it holds; `naming` shows what the
project knows and what it does not.

### What `logic` is for

The game keeps its rules in a handful of enormous functions that dispatch on a
string, each branch one rule buried under engine plumbing:

```js
return(5*m._customBlock_Summoning("EventShopOwned",42,0)+(1+k._customBlock_GetTalent
Number(1,26)/100)*(1+(c.asNumber(a.engine.getGameAttribute("DNSM").h.BoxRewards.h.Cr
ystalSpawn)+p._customBlock_Shrine(6))/100)*...
```

`python -m idleonwikibot logic --version 1.22 ArbitraryCode CrystalSpawn`:

```
ArbitraryCode.CrystalSpawn
==========================

return (5 * Summoning("EventShopOwned", 42, 0) + (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100) * (1 + (cache.DNSM.BoxRewards.CrystalSpawn + (Shrine(6 = Crescent Shrine) + (Companions(171 = Armadillo) + JellyOperation("RoG_BonusQTY", 8, 0)))) / 100) * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100) * (1 + StampBonus("CrySpawn") / 100) * (1 + CardBonus(14 = +{% Crystal Mob Spawn Chance) / 100))
    / 2000

calls: CardBonus, Companions, JellyOperation, Shrine, StampBonus, Summoning, Talent
reads: DNSM
```

Numeric ids are looked up in the extracted data, so `Talent(1, 26)` says which
talent it is. It is a **rewriter, not an evaluator**: nothing is computed or
guessed, and anything it cannot simplify is printed unchanged, so the output
always accounts for the whole of the original.

## What the project does not know

A name nobody has confirmed is not published as though it were. `naming`
reports, subject by subject, what is confirmed, what is only proposed, and what
nothing reaches; a column the game's code does not explain is named for what is
known of it and asked about. Those questions are collected in
`idleonwikibot/reports/questions-for-the-developer.md`.

## Development

```bash
.venv/Scripts/python -m pytest        # every test
.venv/Scripts/python -m ruff check .  # lint
.venv/Scripts/python -m mypy          # types, strict, over the whole tree
```

Bare `pytest` runs everything. Two markers subtract, only when asked:
`-m "not archive and not slow"` is the development loop.

## The manual

- **[docs/maintaining.md](docs/maintaining.md)** -- the game updated, now what:
  update day, the "Not yet read" lists, labelling a table, capturing a fact,
  finding things, keeping facts healthy and releasing, in the app, with worked
  examples on 1.22. Start here.
- **[docs/workflow.md](docs/workflow.md)** -- a new Steam build, end to end:
  capturing, labels, reading the report, re-deriving an old build, the server's
  values, publishing, and the credentials each account needs.
- **[docs/guide.md](docs/guide.md)** -- every command: what it is for, when to
  reach for it, its main flags, and an invocation to copy.
- [docs/commands.md](docs/commands.md) -- every argument of every command,
  generated from the parser by `commands --write`.
- [docs/export.md](docs/export.md) -- the JSON and TypeScript exports,
  `GameText`, and what a consumer does when the format changes.
- [docs/app.md](docs/app.md) -- the local app: what each page is for.
- [docs/adding-a-data-type.md](docs/adding-a-data-type.md) -- adding a model and
  a repository, and naming them.
- [docs/publishing-to-the-wiki.md](docs/publishing-to-the-wiki.md) -- what the
  bot writes to the wiki, and the wiki's constraints.
- [docs/architecture.md](docs/architecture.md) -- how the pieces fit together,
  and why.
- [docs/steam-manifests.md](docs/steam-manifests.md) -- recovering a lost build
  from Steam's depot history.
- `idleonwikibot/overrides/README.md` -- the hand-maintained data, and what
  evidence an entry in each folder needs.
- `idleonwikibot/reports/README.md` -- which tool writes which report.
