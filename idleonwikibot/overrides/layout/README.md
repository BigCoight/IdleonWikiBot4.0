# `overrides/layout/`

A file here claims where you would rather look for something; it can only be wrong about what is useful.

6 files. Generated from each file's header by `python -m idleonwikibot.core.tools.reports.override_readmes`; edit the header, not this table.

| File | What it controls | Read by | Written by code | Check |
| --- | --- | --- | --- | --- |
| `asset_groups.toml` | Which folder a family of pictures belongs in. | `repos/_core/overrides/layout.py` | no | NOT CHECKABLE: where a family of pictures is filed in the export; a choice of layout, not a claim about the game. |
| `changelog_pages.toml` | Repositories that get no changelog page of their own. | `repos/_core/overrides/layout.py` | no | NOT CHECKABLE: which repositories get a changelog page; a choice of what to publish. |
| `changelog_systems.toml` | How the changelog makes a system's rows readable. `Changelog/<build>` is drawn from this. | `core/wiki/changelog_page/marking.py` | no | NOT CHECKABLE: how the changelog draws a system's rows; a choice of presentation. |
| `placeholders.toml` | Names the game ships for rows that are not real content: unfinished upgrades, padding to keep an array a fixed length, error sentinels. | `repos/_core/overrides/layout.py` | no | NOT CHECKABLE: that a name marks padding is read from no field of the game; a repository that can tell padding from its own rows decides there (the spelunking chapters' `Filler` bonuses). |
| `places.toml` | station opens sits in a world one of its stations stands in. The order is the wiki's grouping. | `repos/_core/places.py` | no | CHECKED BY: `tests/test_places.py`, which checks every repository has a place, and that a system a map station opens sits in a world one of its stations stands in. The order is the wiki's grouping. |
| `scale_families.toml` | Families that are the game's second, smaller copy of art it already ships. | `repos/_core/overrides/layout.py` | no | NOT CHECKABLE: that a family is a smaller copy is judged from the pictures; the export skips what is listed and nothing in the game names it. |
