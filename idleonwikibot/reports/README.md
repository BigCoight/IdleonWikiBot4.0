# Reports

**Everything in this directory is written by a tool. Do not hand-edit it.**

Each file is a *proposal with its evidence*, for a person to read and confirm.
A tool never writes a binding: a confirmed answer goes into `overrides/*.toml`
by hand, and the next run's evidence is better for it. That cycle is the whole
point (see `context/decisions/foundations.md`, decision 21).

They live inside the package rather than in `docs/` because `docs/` is the
manual -- how to use this and how it works -- and none of these are that. They
are this project's own working notes about the game's data: which columns
nobody has named, which pictures no repository accounts for, which save slots
are still guesses. A reader who wants to *use* the tool never needs one.

| File | Written by |
| --- | --- |
| `asset-families.md` | `core.tools.assets.asset_families` |
| `behaviours.md` | `core.tools.reports.behaviours` |
| `bonuses.md` | `core.tools.reports.bonuses` |
| `stat-coverage.md` | `core.tools.reports.stat_coverage` |
| `logic-inputs.md` | `core.tools.reports.logic_inputs` |
| `maps.md`, `maps/` | `core.tools.scenes.map_picture` |
| `named-columns.md` | `core.tools.reports.named_columns` |
| `maps-changed.md`, `maps/changed/` | `core.tools.scenes.map_diff` |
| `npc-placement.md` | `core.tools.reports.npc_places` |
| `questions-for-the-developer.md` | `core.tools.reports.questions` |
| `questions-internal.md` | `core.tools.reports.questions` |
| `repo-overlap.md` | `core.tools.reports.repo_overlap` |
| `save-slots.md` | `core.tools.saves.save_slots` |
| `save-spans.md` | `core.tools.saves.save_spans` |
| `shipped-names.md` | `core.tools.reports.shipped_names` |
| `sprite-grids.md` | `sprites --report` |
| `still-to-port.md` | `core.tools.port.port_coverage` |
| `typescript-against-3.0.md` | `core.tools.port.ts_changelog` |
| `unknown-indexes.md` | `core.tools.reports.index_atlas` |
| `unnamed-images.md` | `core.tools.assets.unnamed_images` |
| `unread-sections.md` | `core.tools.reports.unread_sections` |

Two of them are also **read back**, so deleting one costs more than a re-run:
`unknown-indexes.md` feeds `core.tools.reports.questions`, and the confirmed end
of that loop is `overrides/names/section_indexes/`.

`docs/steam-manifests.md` is the mirror image and is deliberately *not* here: a
person pastes Steam console output into it and `sweep` reads it back. It is an
input, so it stays where a person will look for it.
