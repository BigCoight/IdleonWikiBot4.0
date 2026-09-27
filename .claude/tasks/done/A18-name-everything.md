# Task A18 — Link every name; file every image by its repository

**Status: done, 2026-08-26.** All four phases built. Phases 1-3 shipped as
4.5.0; phase 4 followed once the maintainer approved the dependency. What
follows is the brief as written, amended below.

**Status when written: ready.** One task because it is one idea: *the game already knows what
these things are called, and we keep not asking it.* Decision 109 proved the
one-hop version. This is the rest.

Four phases. **Phase 1 is a bug and goes first.**

## Phase 1 — 631 sprite atlases are catalogued and not exported

Measured on 1.20a: `assets/graphics/1x/` holds **962 images**, none of them an
`_x1` copy, and **only 331 reach the export**. Every `background-*` is absent.
These are the enemy sprite sheets, so from the maintainer's side the sprites have
simply vanished.

The export's own count cannot see it: 17,440 IMAGE assets minus 2,244 `_x1` is
exactly 15,196, which is what it reports writing, with "0 skipped". So either
they are written under some other name — decision 126's renaming routes are the
suspects — or they are lost. **Find out which, and make the report able to tell
the difference.** A count that reconciles while 631 files are unfindable is a
count that is measuring the wrong thing.

## Phase 2 — the repository decides the folder, `_other/` takes the rest

The maintainer: *"the repo based card categories [should] be in the images/
folder then an `_other/` subfolder to contain all the other images, as the images
we really care about are tied to repos."*

Today the tree is keyed on **filename spelling** (decisions 124–125):
`images/Card/CardBanner/CardBanner1.png`. Invert it. A picture a repository
claims is filed by that repository — cards under their category — and everything
else goes to `_other/`, keeping whatever grouping it has now.

Measured, and this is the number to keep honest: **3,951 of 17,440 pictures have
a repository behind them** — 2,412 an item's internal name, 112 a monster's,
1,427 a bound family. So `_other/` holds about **76%**, and that ceiling is the
point of phase 3, not a defect to hide.

## Phase 3 — link the names, and sweep for what is still unnamed

**Cards are the worked example, and 3.0 already solved them.**
`IdleonWikiBot3.0-master/repositories/item/CardRepo.py` built
`cardToName: Dict[str, str]` mapping `Cards{id}` to the enemy, plus `nameToCard`
back, plus a hand-written fix for `CardsA0` → `mushG`. Read it before designing.

4.0 already holds every link that needs:

```
image CardsA0.png -> CardRepo["A0"] -> monster "mushG"
                  -> MonsterDefinitions["mushG"].Name -> "Green_Mushroom"
                  -> CardRepo["A0"].category -> "Blunder Hills"
```

**So the generalisation is multi-hop.** Decision 109 resolves an id that is
*directly* a key in a name table. This resolves an id that reaches one *through
another repository's field*. Build that as the mechanism; cards are its first
caller, not a special case.

Then **sweep**: for every unnamed image, report what could name it and what is
missing. The output is a ranked report, not a binding — the override pattern is
unchanged, and a size coincidence is still not evidence (decision 24).

Say plainly how many pictures the game ships no data about at all. That number is
the honest ceiling and belongs in the report.

## Phase 4 — animate the sprites (ask first)

`D:\Projects\GIT\IdleonSprite` already does this: it cuts a frame grid out of an
atlas and writes `Baba Yaga Walking.gif`, `... Idle`, `... Death`. Read `main.py`
before proposing anything.

**It hardcodes what the game may already know.** `monster_map` pins each monster
to a sprite sheet, `hardcode_map` gives frame size, `hardcode_map_rc` rows and
columns. Meanwhile `scripts.MonsterDefinitions` carries `MonsterFace`,
`MovingFrame` (4), `DeathFrame` (12), `HeightOfMonster`, `MonsterOffsetX/Y`.
**Measure how much of that hardcoding the data replaces** before porting a line
of it. If the data covers it, this is a derivation; if not, it is another
override file. Say which, with the count.

**This needs Pillow, and the existing tool also uses OpenCV and numpy. That is a
new dependency and needs asking** — the project has taken none without a
decision. Propose the smallest set that works; the GIF writing is one vendored
helper (`PillowButBetter.save_transparent_gif`), not a framework.

## Verification

- Phase 1: every catalogued `assets/graphics/1x` image is either in the export or
  named in a report saying why not. The two numbers reconcile *by file*, not by
  arithmetic.
- Phase 2: `images/` has the repository-derived folders plus `_other/`; the split
  is counted and printed.
- Phase 3: `CardsA0.png` is findable as Green Mushroom under Blunder Hills.
  Nothing reaches `overrides/` unconfirmed.
- Phase 4: only after the dependency answer.
- Tests, ruff, mypy clean.

## Do not

- Rename anything in `archive/`. The catalogue's hashes are identity.
- Bind a name from a size match or a filename resemblance (decisions 22, 24).
- Widen phase 3 into the save-container question — that is the developer's list.

## If you need more

Decisions 99, 109, 117, 124–126 for how images are named and grouped today;
`context/state/assets.md` for what the last round measured.


---

## What happened (amended 2026-08-26)

**Phase 1 was not a bug in the export, and the brief's premise was wrong in a
useful way.** All 962 `assets/graphics/1x` images reach the export; 631 of them
arrive under the names Stencyl's resource table gives them, so
`background-228-0.png` is `Beach.png`. The defect was that no total can see a
rename. Fixed by `images/_index.json` and a by-file reconciliation that refuses
to finish unless the catalogue and the export agree (decision 127).

**Phase 3's multi-hop mechanism already existed and was not built again.**
`2CardsA0.png` resolved to Green Mushroom before this task, through the family
binding into `CardRepo` and the display name `CardRepo` had already taken from
`MonsterRepo`. What was missing was thirteen bindings and a guard: the item
table's display name for `CardsA0` is the string `CardsA0`, so the item route
answered first with the id spelled back (decisions 129-130).

**Three things the maintainer added mid-task, all built:** `Cards*` is the 1x
copy of `2Cards*` and leaves the export (131); a card's namespace comes from
`MonsterDefinitions.Type`, which found three cards published under a gemstone's
name (132); items are filed by their own `Type`, which turns `Item/` into 111
readable folders (128).

**Phase 4 was measured first and then built**, once the maintainer approved
Pillow. `resources.mbs` carries the monster-to-sprite-sheet map -- all 135 of
`IdleonSprite`'s hand-written entries, no mismatches -- and it turned into a
sixth naming route as well as the GIFs: 219 sprite sheets named, 549 animations
cut (decisions 134-137).

**The grid was the only thing the game does not ship**, so it is detected,
overridable and *audited*: 101 of 198 cuts sit inside the envelope of the twenty
cuts known to be right, 97 do not and are listed for a human, and 21 sheets have
no possible grid and are cut into nothing. The maintainer asked for that audit
after seeing the first output, and it found two silent overwrites and a gap in
decision 129's guard on the way.
