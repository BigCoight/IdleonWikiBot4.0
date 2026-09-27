# Task A62 — An NPC knows where it stands

`NpcRepo` records a `location` the game declares, and Task A60 decoded every map
the game ships. **Nothing joins the two**, so an NPC's recorded location is
unchecked and 10 NPCs that stand in a named map carry no location at all.

The maintainer, 2026-08-31: *"I want each npc to derive its location. We can have
two fields, repo and map if needed, not sure though."*

**Everything below was measured on 1.20d after Task A60 merged. Re-take it.**

## The join already exists

An NPC actor in a decoded map carries the NPC's own name, put there by the map's
own code, and `MapNameRepo` turns a map's internal name into its display name:

```
_maps.json   actor typeName="NPCs"  animationFromCode=["Woodsman"]  in map "GrasslandsA"
MapNameRepo  internalName="GrasslandaTown"  ->  name="Blunder Hills"
```

## What it says today

| | |
| --- | --- |
| NPCs | **121** |
| placed by a map's own code | **95** — every one matching an `NpcRepo` internal name, no orphans either way |
| of those, in **more than one** map | **8** — `Clown` in three, `Sprout` and `Toadstall` in two |
| not placed by any map's code | **26** — 6 declare a location anyway, 20 declare nothing |

Of the 95 placed, 85 also declare a location:

| | |
| --- | --- |
| declared location **is** the map's display name | **80** |
| disagrees | **5** |

**All five disagreements are the game's own, and none is ours:**

| NPC | declared | the map it stands in |
| --- | --- | --- |
| Lord of the Hunt | `Trappers Folly` | `Trappers Folley` |
| Telescope | `Where The Branches End` | `Where the Branches End` |
| Secretkeeper | `Tutorial` | `TutorialA` |
| Meel | `Secret` | `Meel's Crypt` |
| Obol Altar | `Encroaching Forest Villas, YumYum Grotto` | `YumYum Grotto` |

Two are the developer's own spelling and case. One names a place loosely. One
records a *kind* of place rather than a place. **And one is the field failing:
`Obol Altar` holds two locations comma-joined into a single string, because the
shape cannot hold what is true.**

## What to build

**Two fields, and the derived one is a list.** The maintainer was unsure; the
data is not. Eight NPCs stand in more than one map and `Obol Altar` shows the
developer working around the same limit with a comma. One field cannot hold it,
and a field that silently picks one is worse than one that admits both.

- **The declared `location` stays exactly as it is.** It is the game's word.
- **The derived field lists every map the NPC is placed in**, each with the
  internal name and the display name, because the two disagree in ways that
  matter and both are useful.
- **A disagreement is recorded, never resolved.** This project already has a
  test called `test_a_disagreement_is_kept_rather_than_resolved`; the same rule
  applies. Do not "correct" `Trappers Folly` to `Trappers Folley` or the reverse
  — nothing here knows which the developer meant.
- **An NPC placed in no map gets an empty list, not a guess.** 26 of them, and
  the 6 that declare a location without appearing in a map are interesting —
  `Giftmas Blobulyte`, `Loveulyte`, `Egggulyte`, `Falloween Pumpkin` are
  seasonal. Say so; do not invent a placement for them.
- **The five disagreements are reported**, wherever a reader would meet them.
  They are findings about the game's data, and today nobody sees them.

## Already decided

Decisions 22 and 24 stand. The derived value is evidence from the game's own map
code, so it is not a proposal and does not need the naming pipeline — but it also
does not overwrite a declaration. **`MapSceneRepo` already has a `mainNpc`
field**; check what it says before adding a third opinion, and reconcile or
explain rather than ignoring it.

## Acceptance

- **Every NPC carries a derived placement**, a list, empty where the maps do not
  place it. Paste the counts: placed, multi-map, unplaced.
- **The 8 multi-map NPCs list every map**, not the first one found.
- **The 5 disagreements survive as disagreements** and are reported. Paste them.
- **The declared field is byte-identical to before** for all 121 rows.
- **`MapSceneRepo.mainNpc` is reconciled or explained**, not silently ignored.
- The export is regenerated and the changed rows are only the new field. Paste a
  data diff.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`generated/sections/<v>/_maps.json` for the decoded maps (re-extract if a
version predates Task A60); `repo/Misc/MapNameRepo.json` for internal-to-display;
`repos/npc/npc_repo.py` and the NPC model for where the field goes;
`core/store/npcs.py` for how Task A60 joined NPC art by the resource table's own
word — the same discipline applies here.
