# Task A102 — A sprite is drawn at two pixels to one

The maintainer, 2026-09-06: the wiki's sprites are 2×2 pixels and ours are 1×1.
Held against the wiki's own files, that is exactly right.

**Everything below was measured 2026-09-06. Re-take it.**

## What the wiki has, and what we write

| | size | pixel block |
| --- | --- | --- |
| `File:Crystal Candalight Idle.gif` (on the wiki since 2024) | 84 × 108 | **2×2** |
| `File:Balloonfish Idle.gif` (ours, uploaded 2026-09-03) | 74 × 89 | **1×1** |

Every 2×2 block of the Candalight file is a single solid colour — it is
nearest-neighbour doubled. Balloonfish has no such structure.

## Where the doubling came from, which is not where anyone assumed

**Not from the maintainer's old script.** Its own output is 1×1, and the ratio
against the wiki is exactly 2.00 on both axes for every animation sampled:

| | old script wrote | the wiki holds | ratio |
| --- | --- | --- | --- |
| Crystal Candalight | 42 × 54 | 84 × 108 | 2.00 × 2.00 |
| Sprout Spirit | 31 × 42 | 62 × 84 | 2.00 × 2.00 |
| Leek Spirit | 45 × 66 | 90 × 132 | 2.00 × 2.00 |
| Mama Troll | 66 × 61 | 132 × 122 | 2.00 × 2.00 |
| Ricecake | 35 × 55 | 70 × 110 | 2.00 × 2.00 |

`main.py` and `PillowButBetter.py` contain no `resize`, no `NEAREST` and no
scale factor, and neither does `core/sprites/`. **The doubling was a manual step
between the script and the upload**, done once in 2024 and never written down.
So this is not a regression to undo — it is a step that was always by hand and
has to become part of the bot.

The source sheets are identical either side: `sprite-2-172.png` is 250 × 270 in
the maintainer's `sprites/` folder and 250 × 270 in ours. Nothing upstream
differs.

## What to build

**Double the finished frames, nearest-neighbour, in `core/sprites/animate.py`.**
`write` is the seam: `framed(part)` crops each animation to its shared box and
`save_transparent_gif` writes it.

**Upscale last.** `_fade` and `_dither` compose the death animation's fade at
native scale, and the wiki's files were made by doubling a *finished* GIF.
Doubling before the fade would double the dither cell too and give a pattern the
2024 files do not have.

## What must not break

- **Nearest-neighbour only.** Any interpolating filter destroys pixel art, and
  the 2×2 block test below is what proves it did not happen.
- **Task A48's determinism.** 590 animations come out byte-identical across two
  runs today; that was won by finding a single unseeded `randrange` and it is
  not to be given back.
- **Frame counts and durations.** Task A48 also found Pillow drops a frame
  matching its predecessor *without carrying its duration* — 16 of 590
  animations would silently lose frames. Doubling changes every frame's bytes,
  so re-check that the same guard still holds.

## Acceptance

- **Every 2×2 block of every written frame is one solid colour.** Run it over
  all of them, not a sample.
- **Each animation is exactly twice the dimensions it is today**, both axes, no
  rounding.
- **The five above match the wiki's sizes**, 84 × 108 for Candalight and so on.
- **Two runs produce identical files**, as they do now.
- **Frame counts and durations are unchanged** from today's output.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## Not in this

**Nothing is uploaded.** The maintainer says the wiki's 1× files are theirs to
replace and will do it; this task only changes what the bot writes.

## If you need more

`core/sprites/animate.py` — `write`, `framed`, `_fade`, `_dither`, `_durations`.
`core/sprites/transparent_gif.py` is the writer Task A48 made deterministic.
The reference is `D:/Projects/GIT/IdleonSprite/output/` (772 GIFs at 1×) and the
wiki's own files at 2×; a doubled copy of the former should match the latter.
