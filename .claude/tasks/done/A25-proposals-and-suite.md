# Task A25 — Proposals you can see, and a suite you can run

Two unrelated asks, merged for read-in economy (decision 94). Independent: either
order, each green as its own commit.

---

# Part A — Show the proposed save-slot names, marked as proposals

Task A24 produced **595 proposals** and binds none: only `verdict = "confirmed"`
reaches the deciphered logic, so today the formulas read
`save.OptionsListAccount[369]`. The maintainer wants to see the proposed names
without confirming 595 entries first.

**The rule that must survive is decision 22**, and it is narrower than it looks:
the harm is a wrong name that *looks confirmed*. `emperorKills` printed as though
it were known is the failure. A name printed as a visible guess is not — it says
what somebody thinks and admits it is thinking.

So: **opt in, and mark every one.**

- A flag — `--with-proposals`, or whatever reads best; say what you chose.
- **Off by default.** The default output stays exactly as it is today.
- Every proposed name is marked in the rendering itself, not in a legend at the
  top of the page that the reader scrolls past. `save.OptionsListAccount[369
  ?emperorKills]` or similar — your call, but a reader landing mid-page must be
  able to tell.
- The mark survives copy-and-paste. Colour or styling alone does not.

**Do not let a proposal reach an archived artefact unmarked.** A capture's
`_rules.json` feeds the logic diff and is compared across versions; a proposal
that lands in it unmarked becomes a published fact, and confirming or retracting
it later reads as a game change. Say plainly which artefacts the flag may touch —
and if it changes their shape at all, that is `format: true` and a bump
(decision 137).

**Report the count.** A run with proposals on says how many names it printed and
how many were proposed rather than confirmed. A reader who cannot see the
proportion cannot calibrate.

---

# Part B — The suite is 1,596 tests and five of them cost 43 seconds

The maintainer: *1,600 tests running over and over is making these tasks take
forever.* Measured, and the framing changes:

| | Seconds |
| --- | ---: |
| Five real-bundle tests | **43.2** |
| The other 1,591 | ~20 |
| Total | 63.4 |

**Deleting tests would be the wrong fix.** The cost is not the count.

## They parse the same bundle five times

There is **no `tests/conftest.py`**. `Decipherer("1.19")` is constructed:

- three times inside test bodies in `tests/test_logic.py` (lines 258, 269, 279)
- once in `tests/test_logic_markdown.py` (line 128)
- once in a **module**-scoped fixture in `tests/test_residue.py`

Each parses 24 MB of JavaScript at roughly 8 seconds a time. **One
session-scoped fixture makes that one parse.** Expect the suite to fall to
around 25 seconds with no coverage lost at all.

Measure it before and after and report both; if it does not fall as expected,
that is a more interesting finding than the fix.

## Then make the inner loop cheap

Even at 25 seconds, a worker runs this many times an hour. Mark the real-bundle
tests — `@pytest.mark.slow` or similar, registered in `pyproject.toml` so it is
not a warning — so the development loop can be:

```
pytest -q -m "not slow"      # ~20 seconds, everything that does not need the game
pytest -q                    # step 6, everything
```

**Step 6 still runs everything.** The marker speeds up iteration; it does not
change what verification means. Do not let a marker become a way to skip a
failing test.

## Do not

- Delete or weaken a test to save time. The five slow ones are the ones that
  check against the real game, which is the coverage most worth having.
- Add a dependency. `pytest-xdist` would fight a session fixture — each worker
  process re-parses — and is not obviously faster here. If you think otherwise,
  measure it and say so rather than adding it.

---

## Verification

- **Part A:** default output is byte-identical to today. With the flag, proposed
  names appear and every one is visibly marked in the text itself. The counts are
  printed. State which artefacts the flag touches.
- **Part B:** the full suite time, before and after, both stated. `-m "not slow"`
  runs the non-bundle tests. No test is deleted, skipped by default in the full
  run, or weakened.
- Both: tests, ruff, mypy clean.

## If you need more

`overrides/save_indexes.toml`'s own header for the proposed/confirmed contract;
decisions 22 and 24 for why a wrong name costs more than no name; decision 137
for when a shape change needs a bump.
