# Task W79 — Every archived build on the nested changelog, the old pages replaced

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: the changelog all the way back (depending on page sizes), in the nested one-page-per-build form (`Changelog/<build>`, `Module:Changelog/<build>/data.json`) grouped by the places every repository now declares; the old per-repository pages (`Changelog/<build>/<repository>`, 970 pages over about 60 builds) replaced. Start after W78, so no read failure is published as a removal.

## The work

0. **The page's design first, agreed before any backfill** (the maintainer, 2026-10-21). The page nests two levels (area, then each repository as its own fold: World 2 shows Alchemy Bubble, Arcade Bonus, Arcade Level Step... side by side), while places have three. Nest by place: area -> system -> subsystem where the game has one -> the repository's rows (World 6 -> Sneaking -> Jade Emporium -> Order, Upgrade); every row carries its full place in the data (today `place` holds the system only); a system with one repository takes no extra fold; the area cards count by system. The maintainer may redesign the page further: build it on 1.23 in the sandbox (`User:BigCoight/sandbox/Changelog 1.23` reads `Module:Changelog/1.23/data.json`), show it, and change it until agreed, at 375 px and desktop. Only then step 1.
1. **Every consecutive archived pair** through `wiki-changes <old> <new> --rebuild`, from the archive's data (no re-extraction of old builds), with the broken-repository hold. A system a build could not read shows as not read, never as a change.
2. **Size first**: measure every build's data page and its render (post-expand bytes, time) before any send. A page near the 2 MB cap or slow to render is split by area or its rows capped with "…and N more"; agree the rule with the maintainer on the measured numbers.
3. **Values compared whole, not field by field** (the maintainer, 2026-10-21): `core/diff/subjects.py`'s `SAID` writes a drop, an ingredient and a `Scaling` as one sentence; `LevelCurve` (113 model files, the Sushi `$` curves among them) is opened into Kind / Per / Base lines instead. Give every curve, growth, range and formula value one sentence, in the wiki's per-level notation for curves (`{1 per level}` → `{2 per level}`): `LevelCurve`, `TomeScaling`, `SneakingMasteryScaling`, `MenagerieCostGrowth`, `RollRange`, `DustRange`, `TypeRange`, `UnknownFormula`, and `BonusCurved` if it is a curve. A model declares it (a `Meta` flag beside its sentence) in place of a hand list, and a test fails on a curve- or range-shaped model with none. Before the backfill, so no build is compared field by field.
4. **A stable row key in the data**: each row carries the key its table uses beside its display name (W80 reads it).
5. **A system new in the later build is never held**: on 1.23, Clamworks Upgrade and Coral Kid Upgrade (with Breeding Arena Bonus and Legend Talent) were held because their 1.22 side read nothing; a system the older build lacks shows as new.
6. **Builds only the wiki holds**: map the wiki's labels (0.1.x, the 1.50–1.77 series) to the archive's. A build the archive lacks keeps its old pages, listed for the maintainer; nothing is parsed from them.
7. **Replace the old pages**: once a build's nested page is live, its old pages are listed for the maintainer to delete; links into them (`list=backlinks`) point at the nested page's anchors.
8. Sends in batches of builds, each with a dry run and the maintainer's go.

## Acceptance

Every build the archive holds has a nested page grouped by place, within the size rule; old pages listed for deletion with their links moved. **CHECK, DON'T RECALL.**
