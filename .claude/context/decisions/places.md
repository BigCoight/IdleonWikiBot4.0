# Places: one world and system for every repository and subject

The maintainer, 2026-10-21. Replaces the repositories' free-text `category`,
`overrides/tables/worlds.toml`, the changelog's gameplay/plumbing lists and
areas, and `bonus_systems.toml`'s `family`.

## Measured before (1.22 / 1.23)

- 491 registered repositories (130 `*Facts`), 26 `category` values: 92 `Misc`,
  90 `Worlds/7`, 34 `Worlds/5/Hole`; `Dungeon`/`Dungeons`, `Item`/`Items`,
  `Npc`/`NPCs` both spelled. 23 readers of `category`.
- World names typed in five places; `worlds.toml` has six.
- The game holds no full list of world names. The only list of all seven is
  the Armory's militia (`Yumyum Desert`, `Smouldering Plateau`); its other
  texts spell World 2 four ways. The wiki's pages are `Yum-Yum Desert` and
  `Smolderin' Plateau` (`Yum Yum Desert` redirects).
- 99 subject pages traced: 47 read one system, 32 only shared areas, 20 two or
  more (`Bonuses` 14).

## Decisions

1. **A cross-world system sits in the world the game opens it in** (Arcade in
   World 2, Equinox in World 3, Compass in World 6, Tesseract in World 7,
   Stamps in World 1); an area of its own only where no world opens it (Items,
   Cards, Talents, Achievements, Gem Shop, Dungeons, Events). The assignment is
   kept where the maintainer can correct it in one line.
2. **World names are the wiki's page titles**, held once. A test checks each
   appears in the build's text in some spelling (spaces, underscores, hyphens
   and apostrophes ignored).
3. **Three levels: area → system → optional subsystem.** A subsystem only where
   the game has a named sub-screen (The Caverns → The Bell); a repository with
   none sits at its system, and the export folder stops there.
4. **A subject is filed under the system it reads most** when that system holds
   at least half of its system reads; otherwise under `All systems`. Shared
   lookups (Items, NPCs, Enemies, Plumbing, General) are not counted. Never
   typed.
5. **Each repository declares only its system and subsystem**
   (`place = Place("Sneaking")`); `overrides/layout/places.toml` lists the areas
   in order with their systems and subsystems. Moving a system to another world
   is one line there. A test fails on a repository with no place or a system
   the file does not list. Code facts declare a place too.
6. **Plumbing**: the project's own indexes and the server repositories are the
   area `Plumbing`; a system's own fill or order table stays in its system with
   `plumbing=True`. The changelog publishes neither.
7. **Pictures follow their repository's place**, as `repo/` does.
8. **Go to edit every repository** given by the maintainer, 2026-10-21, without
   waiting on the Architect.
