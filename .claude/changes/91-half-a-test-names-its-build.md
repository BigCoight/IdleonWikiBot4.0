---
task: 91
bump: patch
format: false
renderer: false
---
- `tests/test_npcs.py` read two builds at once: the NPC sprite sheet came from
  "the newest capture that still has its pak" and the dialogue rows were pinned
  to `1.20d`. Capturing 1.21 turned `main` red on `Wavey_Wayne`, 1.21's new NPC,
  who has a sprite and a dialogue row and was extracted correctly on both sides.
  Both halves now name one build, in one module-level constant.
- The assertion is untouched. `questDisp` is still the one animation allowed to
  match no row, and the test still goes red on a sheet carrying a name no
  dialogue table has -- shown by giving it an invented `Nobody_Home`.
- **The sweep, which is the deliverable.** Of **37 tests whose colour depends on
  this checkout's own data**, **35 name a build and do not follow the archive**,
  **1** parametrises over every archived capture and names each in its own test
  id (`test_export.py`'s registry check, deliberate and marked `archive`), and
  **1** did both -- this one. **There is no second instance.** Task 77 swept 170
  tests that named *no* build; a test naming one in half of itself is the shape
  that sweep could not see.
- **Measured 2026-09-06**, all four pairings of the two builds. 1.21's sheet has
  **122** animations and 1.20d's **121**; 1.21's dialogue tables have **123**
  rows and 1.20d's **122**. Sheet and rows from the same build pass either way
  round -- which is what says the fix is *the halves agree* rather than *1.21
  specifically*. The mixed pairing the code produced fails; **the other mixed
  pairing passes and should not**, so an NPC the game had dropped would have
  gone unreported. Only one of the two ways to disagree was ever loud.
