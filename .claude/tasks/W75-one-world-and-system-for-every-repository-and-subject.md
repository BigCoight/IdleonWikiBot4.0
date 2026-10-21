# Task W75 — One world and system for every repository and subject, shared by the changelog, the bonuses and the export

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: categorise every repository and subject by the world and system it comes from, with subcategories (World 7 → Luminous Menagerie), in one way that the changelog, the bonus lists and the export directory all use.

## What is there now (measured 2026-10-21; measure again)

- **Repositories (440)** carry a free-text `category` (`repos/base.py`, default `"Misc"`), 26 values. 82 are `Misc`. 77 are just `Worlds/7` with no system. Names disagree (`Item`/`Items`, `Dungeon`/`Dungeons`, `Npc`/`NPCs`). Folders split by world (`repos/world1`…`world7`) and by system (`arcade`, `talent`, `misc`…) at once.
- **The export** (`core/cli/export.py`) files each repository under `generated/exported/<build>/repo/<category>/`, so it inherits the mess.
- **The bonus lists** keep their own system names, pages and families in `overrides/wiki/bonus_systems.toml`, a second scheme beside `category`.
- **Subjects (109)** in `subjects/` have no world or system.
- **The changelog** (W69) nests area → system and needs exactly this grouping. It has no source for it today.
- World names are typed in four or five places that disagree (`overrides/tables/worlds.toml` lacks Shimmerfin Deep; "Yum-Yum" against "Yum Yum").

## The work

1. **One taxonomy** in the library: area (World 1…7, or a cross-world area such as Items, Talents, Arcade, Dungeons, Events) → system (Luminous Menagerie) → subsystem where the game has one (Caverns → The Well). Names are the game's own where it has them (its tab, menu and map names, read from the build), the wiki's section names otherwise, each with its source. One list of world names, read from the game where it holds them, replaces the typed copies.
2. **Every repository declares its place** in that taxonomy, once, replacing `category`. A test fails on a repository with no place or a place not in the taxonomy. Plumbing repositories (server, names, fonts) get a place of their own, so the changelog's gameplay-only filter (W69) reads from the same declaration.
3. **Subjects take their place from the repositories they read** (`_reads.json` traces them), never typed. A subject reading several systems is listed under each, or under the one it names, as agreed in the round.
4. **The three readers move onto it**: the export's folder tree (`repo/<area>/<system>/`); the bonus lists' system names and grouping (`bonus_systems.toml` keeps only what the taxonomy cannot say: page links, families); and the changelog's nesting, handed to W69 as the source of its areas and systems.
5. Folders under `repos/` may follow the declaration as a later, separate step. Not in this task unless the maintainer asks.

## Hand lists this replaces (added 2026-10-21)

- `overrides/layout/changelog_systems.toml` (the changelog's gameplay/plumbing list and areas, from the registry `category`) moves onto the declaration.
- `bonus_systems.toml`'s `family` (a system's world, such as Compass under World 6) is read from it.

## Open questions (ask first, on real repositories)

- Where cross-world systems go (Arcade, Talents, Items, Cards, Stamps): an area of their own, the world they unlock in, or both.
- Game names against wiki names where they differ, shown side by side.
- How deep subsystems go, and what a repository with no subsystem shows.
- What a subject reading many systems is filed under (the bonus lists themselves, Item data).

## Limits

The repository layer is the Master Architect's. **Agree the declaration's shape with it, and ask the maintainer before changing any repository.** This task is not on the list of W tasks that may build repositories. No wiki writes are expected; a bonus-list page that changes because of a renamed system goes through the usual dry run and go.

## Acceptance

Every repository and subject has one place; the test enforces it; the export, the bonus lists and the changelog read it; no world name is typed twice. Tests check invariants on every build. **CHECK, DON'T RECALL.**
