# Task A91 — Half a test names its build

Capturing 1.21 turned `main` red on one test:

```
AssertionError: ['questDisp', 'Wavey_Wayne']
assert 2 <= 1
tests/test_npcs.py:96
```

**Nothing is wrong with the export.** `Wavey_Wayne` is 1.21's new NPC, he has a
sprite and he has dialogue, and both were extracted correctly.

**Everything below was measured 2026-09-06. Re-take it.**

## The two halves disagree about which build they are

`tests/test_npcs.py` compares the NPC sprite sheet's animation names against the
dialogue tables. One half follows the newest capture and the other is pinned:

```python
path = SECTIONS_ROOT / "1.20d" / f"{section}.json"     # :88 -- pinned
```

```python
def _npc_sprite() -> Sprite:
    """The NPC sprite of the newest capture that still has its pak."""
```

So it holds **1.21's sprites against 1.20d's dialogue**, and every NPC added
after 1.20d looks like a picture naming a row the game has not got — which is
precisely the defect the test exists to catch. It passed until now only because
the newest capture *was* 1.20d.

## Why this is not what Task A77 already fixed

77 swept **170 tests across 8 files** that asked the archive for whatever capture
was newest, and made each name its build. This one is subtler and the sweep did
not catch it: it **does** name a build, in one of its two halves. A test with no
build named is easy to find; a test with two builds is not.

**Worth asking whether any other test has the same shape** — one side pinned,
one side following. That question is the real value here; the failing assert is
five minutes.

## What to build

**Both halves read the same build.** Which build is the choice: the newest
capture, or a named one. The test's own comment says what it is protecting —
*"The claim this whole export rests on… A count matching would prove nothing —
decision 24 — so this matches on the names."* — and that claim is about a single
build, whichever it is.

`questDisp` stays the one allowed unmatched name: it is the animation on the
sheet that is not an NPC.

## Acceptance

- **The test passes against 1.21**, and its two halves name the same build.
- **It still fails when it should.** Show it: give it a sprite sheet with a name
  no dialogue table has, and watch it go red. A test fixed by loosening its
  assertion is not fixed.
- **The sweep**: any other test with one side pinned and one side following,
  listed. If there are none, say so — that is a result.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`tests/test_npcs.py:88` is the pinned half and `:100` is the following half;
`:96` is the assertion. `.claude/tasks/done/A77-*` is what the earlier sweep
covered and how it decided a test names its build.
