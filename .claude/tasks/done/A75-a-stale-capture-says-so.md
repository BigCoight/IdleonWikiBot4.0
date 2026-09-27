# Task A75 — A stale capture says so

Task A61 gave `_resources.json` a new shape, and **46 of the 51 captures still
hold the old one**. Read today, they do not fail — they hand back nulls:

```
AssetRepo('1.19b')  sprite-2-214.display_name = None    (it is 'Dreadnaught Captain')
                    'k' == 'GrassMaps'
```

**`main` is red: 54 tests fail, and every one is a pre-1.20 capture.** The five
at the current format pass.

The maintainer's policy, 2026-09-03: *"only if we need to generate them should
they be updated. As in, if I want a changelog then we would regen them, or if I
need 1.20d then we do that. Otherwise leave them."*

**So a stale capture is not a defect to bulk-fix. It is a fact to state.**

**Everything below was measured on 2026-09-03. Re-take it.**

## What is wrong

| | |
| --- | ---: |
| captures | 51 |
| at the current format | **5** |
| holding an older shape | **46** |
| failing tests, all on those 46 | **54** |
| of them, `test_export.py` | 46 |
| `test_asset_repo.py` | 8 |

Two separate faults, and the second is the worse one:

1. **A test demands every capture on disk be current.**
   `test_export.py::test_every_registered_repository_builds` parametrises over
   every capture and fails on the 46. Under the maintainer's policy that is the
   test asking the wrong question.
2. **A stale capture returns `None` rather than refusing.** `display_name=None`
   and `'k'` for `GrassMaps` are *wrong answers*, not absent ones, and nothing
   says the capture is out of date. **That is the fault worth fixing** — the
   test merely surfaced it.

## What to build

**Refuse, and name the command.** This project already does exactly this
elsewhere and the wording is settled — `store/archive.py:147`,
`store/rederive.py:312`, `app/views.py:77`:

```
1.18 has no assets.json, so what art was added, removed or redrawn cannot be
compared.
It is written by:
    python -m idleonwikibot extract --version 1.18 --pak <that build's default.pak>
```

- **Reading a section written by an older shape raises**, saying which capture,
  which section, and the command that brings it current. **A null is never the
  answer.**
- **The capture records the shape it was written with**, so the check is a
  comparison rather than a guess at the data. `formatVersion` is already on
  every index entry — establish whether it is enough on its own before adding
  anything.
- **The suite stops demanding currency.** A capture at an older format is
  skipped with its reason, not failed. `test_export.py`'s parametrisation is the
  one to change; **do not weaken what it asserts about a current capture.**

## The blind spot that let this through

61's suite was green in its own worktree — 36 tests, 9 seconds. The same files on
`main` run 64 tests in 32 seconds, because **a worktree checks out almost no
`generated/sections/`**, so every test that parametrises over captures had
nothing to parametrise over.

**A worker cannot see these failures from inside a worktree.** Say what would
have caught it, and put that somewhere a future worker meets it — this is the
second time a worktree's missing data has misled a reading of the suite.

## Already decided

Decision 22 governs: a capture that cannot be read honestly says so. **Do not
add a compatibility path that reads the old shape** — the maintainer's policy is
that a capture is brought current when it is needed, so the answer to an old
shape is *re-derive it*, not *interpret it*. Carrying two readers forever is the
thing being refused.

Bulk re-deriving the 46 is also refused. All 46 have their bundle and pak, so it
remains possible on demand, one at a time.

## Acceptance

- **`pytest` is green on `main`** with the 46 stale captures present and
  untouched.
- **Reading a stale section raises, naming the capture, the section and the
  command.** Paste one.
- **No reader returns a null where the shape is wrong.** State how you checked.
- **A current capture asserts exactly what it did before** — paste the count of
  what still runs against 1.20d.
- **Re-deriving one stale capture makes it pass**, and the other 45 stay stale.
  Paste the before and after for that one.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/store/archive.py:147` and `core/store/rederive.py:312` for the wording and
the shape of a refusal; `repos/misc/asset_repo.py` for the reader that returns
nulls today; `tests/test_export.py::TestRegistry` for the parametrisation;
`archive/index.json` for `formatVersion`, which is already recorded per capture.
