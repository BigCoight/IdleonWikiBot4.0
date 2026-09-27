# Task A53 — A GIF that is the same twice

The sprite GIF export is not byte-reproducible. Measured 2026-08-31 on 1.20c
during Task A48: two runs of identical, unmodified code produce **590 GIFs of
which 0 are byte-identical**. Sizes match exactly (`Baby Boa Death.gif` is 15,291
bytes both times) and the files first differ at byte 14 — inside the GIF global
colour table — with 11,283 differing bytes in that one file. `PYTHONHASHSEED=0`
does not fix it, so this is not the string-hash class of bug
`state/structural.md` already records for the asset-family report.

This matters because `archive capture` files a sprite export into an archive that
cannot be regenerated, and the project's entire comparison design rests on
telling "the game changed" from "the build differs". **A sprite export that
differs from itself reports every monster as redrawn on every run.**

## The cause is found; the fix is a design question

`core/sprites/transparent_gif.py:98` calls **unseeded `randrange`**:

```python
new_color = (randrange(256), randrange(256), randrange(256))
```

`_get_unused_color` invents a colour that does not collide with the palette. It
is called twice per frame — once for the transparency slot (`_process_palette`),
once in `_adjust_palette`, where it fills **every unused slot of the 256-entry
table**. That is why sizes match while thousands of bytes move.

Confirmed by measurement, not inference: seeding the RNG makes the same frames
produce a byte-identical GIF twice; unseeded, they do not. Same sizes both ways,
first difference at the first byte of the colour table.

**This is the only unseeded RNG in the codebase.** Every other use is
`random.Random(20260829)` or seeded by name; the convention already exists.

## What to build

- **Make the chosen colour deterministic.** `random.seed(...)` at module scope is
  not the fix — it mutates global state and silently changes any caller. Prefer a
  deterministic search for an unused colour, or a `Random` seeded from the frame's
  own content. **Bring both options to the maintainer with the diff before
  choosing.**
- **The file says the algorithm is untouched, deliberately.** It is vendored from
  Pillow#4644. This task departs from the original for the first time — say so in
  the docstring, and say why, so the next reader does not "restore" it.
- **Colours must not shift.** The transparency slot must still be a colour no
  visible pixel uses. Prove the rendered pixels are unchanged, not merely stable.

## Already decided

Decision 22 governs nothing here. The vendoring rationale is in the module
docstring and stands — this narrows it, it does not overturn it.

## Acceptance

- **Two full runs produce 590 byte-identical GIFs.** Paste the count.
- **The visible result is unchanged**: for a sample of at least 20 GIFs across
  idle/walking/death, every frame's RGBA pixels match the pre-change output.
  Byte-identity is not required against the old files — the palette moves by
  design — but **the picture must not**.
- Partial alpha still behaves as the docstring says; the death fade still fades.
- `reports/sprite-grids.md` and the console summary are **unchanged** — they are
  already stable and must stay so. Paste the diff proving it.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.
- A test that would have caught this: the same frames encoded twice are equal.

## If you need more

`core/sprites/transparent_gif.py` lines 83–126 for the palette remap;
`core/sprites/animate.py:159 write` for the call path;
`context/state/structural.md` for the asset-family nondeterminism this is *not*.
