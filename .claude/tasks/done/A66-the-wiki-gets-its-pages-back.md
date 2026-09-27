# Task A66 — The wiki gets its pages back

3.0 wrote the wiki's pages and 4.0 writes none. **The wiki is the project's other
consumer**, and where Task A65's reader vendors our TypeScript, this one reads
MediaWiki templates that a person then sees. Until the pure JSON uploader exists,
those pages are how the data reaches anybody.

The maintainer, 2026-09-01: *"we should also work on the wiki exporter and
uploader… It should be as identical to 3.0's output as possible."*

**Everything below was measured against `../IdleonWikiBot3.0-master` on 2026-09-01.
Re-take it; do not trust it.**

## What 3.0 produced

`exported/wikitext/`, **2,669 entity files across 11 repositories**, plus
**72 changelog files** under `_changes/` in 8 categories:

| repository | files | | repository | files |
| --- | ---: | --- | --- | ---: |
| `ItemRepo` | 2,103 | | `TrapBoxRepo` | 8 |
| `EnemyRepo` | 355 | | `RecipeRepo` | 6 |
| `NpcRepo` | 96 | | `GemShopRepo` | 1 |
| `DropTableRepo` | 41 | | `SlabItemSortRepo` | 1 |
| `TalentTreeRepo` | 37 | | `WeeklyBossRepo` | 1 |
| `VendorRepo` | 8 | | | |

**We already emit all eleven.** That is the whole reason this is tractable.

The output is MediaWiki template calls, one `.txt` per entity:

```
{{npc
|world=Yum-Yum Desert
|location=Bandit Bob's Hideout
|noquest=3
|birthweight=5.09
|starsign=Aries
|mmm=Sanchez
|notes=[[Bandit Bob]] is found in [[Worlds#D3 - Bandit Bob's Hideout|...]]...
}}
{{Quest/head}}
{{Quest|name=Bullets for Bandit Bob!
|requirements=300x{{ItemDisplay|Bullet}}
|rewards=2x{{ItemDisplay|Warped Weapon Upgrade Stone}}, ...
}}
```

3.0 built these with a `writeWiki()` method on **31 classes** under
`definitions/`. Ours are pydantic models in `models/`; the shape of the answer is
a serialiser, not 31 methods.

The changelog pages are the two-column layout the maintainer showed from
`Changelog/1.19` — the columns are literal markup, not a wiki skin:

```
<div class="GenericFlex"><div class="GenericChild">
==Changes==
</div><div class="GenericChild">
==New==
</div></div>
```

## The uploader does not exist anywhere

**3.0 has no uploader.** Nothing in it mentions `mwclient`, `pywikibot`,
`api.php`, `action=edit` or a login. The pages were exported and got to the wiki
some other way. So the uploader is new work with no prior art in either tree, and
the exporter is the half with a reference to match.

## What to build

**Phase 1 — the exporter, measured against 3.0 file by file.**

- One `.txt` per entity, under `generated/exported/<version>/wikitext/<Repo>/`,
  matching 3.0's layout so a diff is possible at all.
- **The acceptance is a diff against `../IdleonWikiBot3.0-master/exported/wikitext`,
  not a description of similarity.** Report how many of the 2,669 match exactly,
  how many differ, and what each class of difference is.
- **A difference is not automatically a defect.** 3.0's export is from an older
  build, so some differences are the game changing. Separate *we render it
  differently* from *the data moved*, and only the first is a bug.
- **Do not invent template parameters.** If a field has no counterpart in 3.0's
  call, it does not go in the page. The wiki's templates decide what is legal,
  and a parameter they do not know is silently dropped by MediaWiki — which looks
  like success.

**Phase 2 — the changelog pages**, in the `GenericFlex` two-column form, from
the comparison Task A57 already renders in the app. Same facts, different output.

**Phase 3 — the uploader, and it does not upload by itself.**

- **A dry run is the default and prints what would change.** Uploading is
  opt-in per run, never a side effect of exporting.
- **It never edits a page it did not write.** Establish how a page says it is
  ours before writing one — a bot marker, a category, whatever the wiki
  supports — and refuse anything else.
- **Credentials are read from the environment, never stored in this repository**,
  and never printed. Follow `recover`'s precedent: it takes `--username`,
  defaults to an environment variable, and *"never types a password"*.
- **It reports what it changed**, page by page, and a failure stops the run
  rather than continuing.

## Already decided

Decisions 22 and 94 stand. **This is the interim path, not the destination** —
the maintainer's own framing is *"before it's ready for the pure json uploader"*.
Build it to be replaced: the wikitext generator is a serialiser over the models
we already have, and nothing else in the project should learn about MediaWiki.

## Acceptance

- **A count, not an impression**: of 3.0's 2,669 files, how many we reproduce
  byte for byte, how many differ, and every class of difference named with which
  side is right.
- **All 11 repositories emit**, and the file counts are reported beside 3.0's.
- **The changelog pages render in the `GenericFlex` two-column form** and carry
  the same facts as the app's changelog for the same pair.
- **A dry run is the default**, proven by a test that an upload does not happen
  without the flag.
- **No credential is in the repository**, and none is printed. State how you
  checked.
- **A page the bot did not write is never edited**, proven by a test.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`../IdleonWikiBot3.0-master/exported/wikitext/` for the reference output and
`definitions/` for the 31 `writeWiki` methods that made it;
`models/` and `repos/` for what we have to serialise; `core/diff/` for the
comparison phase 2 renders; `core/cli/recover.py` for the house pattern on
credentials; `docs/commands.md` for how a new command joins the surface.
