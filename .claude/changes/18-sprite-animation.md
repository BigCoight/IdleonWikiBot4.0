---
task: 18
bump: minor
format: true
---
- `python -m idleonwikibot sprites` cuts the monster sprite sheets into the
  three animations the game's own markers divide them into, and writes **284
  GIFs** into `images/Enemies/Sprites/<world>/` beside the sheets themselves.
- **The game says which sheet is which monster, and nobody had asked it.**
  `resources.mbs` carries each sprite's animations, and sprite 2's animation
  names are the monsters' own registration keys. That reproduces all 135 of the
  entries the previous tool hardcoded by hand, with no mismatches -- and it is a
  sixth naming route as well: **219 sprite sheets named**, 5,035 -> 5,250
  (27.5% -> 28.7%), and the unnamed sweep's `resource` verdict drops 238 -> 19.
- **The frame grid is the one thing the game does not ship**, so it is worked
  out from the picture and the frame count, and every cut is measured against
  the envelope of the twenty cuts known to be right. **101 of 198 come out
  clean and are written; 97 do not and are not written**; 21 sheets have no
  possible grid and are cut into nothing. `docs/sprite-grids.md` ranks what is
  left and `overrides/sprite_grids.toml` always wins.
- `Pillow` is a new dependency, and the only one: `getbbox()` on an alpha
  channel does the work the previous tool used OpenCV contours for, so numpy
  and cv2 were measured as unnecessary rather than assumed to be.
- Every naming route is now guarded against the game's own placeholder words,
  not just the item route. Four sprite sheets were all called `Error` and three
  of them were silently overwriting each other.

`format: true`, measured rather than judged: 1.20a exported with the released
code and with this one gives 78 files either way, none added or removed, and
one key difference in one file -- `AssetRepo` gains `frames`. Nothing else in
any of the 78 changed a key or a value.

Three approaches were tried against the twenty known-correct cuts and dropped,
recorded so nobody spends the afternoon again: column-major frame order
explains one sheet of 231, connectedness is not a signal at all (`rift1` is 0%
single-blob and correct), and `HeightOfMonster` gives the right frame height
140 times in 223.

Two groups under `Sprites/` are deliberately unnamed. A `Miniboss` folder was
built over `mini3a`-`mini6a` and taken back out when the maintainer said titans
and minibosses are different things; those four and the six `T1`/`T2` champions
sit in `_other/` with the candidates written into the override file. Measured
while looking: no titan and no world boss has a sprite sheet at all, so neither
of those folders would hold anything.
