# Task A31 — 30 tests are pinned to a capture that no longer exists

**Status: ready, and it blocks everything.** The suite is red: **4 failed, 26
errors**, every one of them the same cause.

```
FileNotFoundError: No extracted sections for version '1.19' at
  generated/sections/1.19
```

## Why 1.19 is not coming back

The archive was destroyed on 2026-08-28 — a junction from a throwaway git
worktree pointed at `archive/`, and `git worktree remove --force` followed it.
Seven captures went, along with both archived bundles and both paks.

Only the installed build survived, because Steam still had it: `f189f5ea7665`,
capture **1.20a**, re-archived and verified.

**1.19's bundle was never archived** — Steam overwrote it before Task A16 landed.
So its sections cannot be re-extracted from anything, and no amount of care now
recovers them. 1.18, 1.20 and the three codefile captures are gone the same way.

`archive/` is committed from this point (decision 140), so this cannot recur.

## What to do

**Repoint the corpus at `1.20a`**, the only capture there is.

That is mostly mechanical, and the part that is not is the point of the task:
some of these tests assert **numbers measured against 1.19** — row counts,
site counts, rule counts. A test that says `assert len(rules) >= 900` is fine on
any capture; one that says `assert x == 272` was measuring 1.19.

- **Re-measure each pinned number against 1.20a and say what it was and is.**
  Do not adjust a number until the test passes — that is how a corpus stops
  meaning anything.
- **Where a test's number changed, say why.** 1.20a has 314 sections against
  1.19's 308, and 150 repositories against 61, so most changes have an obvious
  cause. One that does not is a finding.
- Where a test genuinely needs *two* captures to compare, it cannot run with one.
  **Skip it with a reason that names this**, rather than deleting it — the next
  capture makes it runnable again.

## Do not

- Hard-code `1.20a` where the fixture should ask for "the newest capture".
  Pinning to a label is what made this a 30-test outage rather than a one-line
  one. The suite should follow the archive, not a string.
- Weaken an assertion to make it pass.
- Delete a test that needs two captures.

## Verification

- The suite is green.
- Every number that changed is listed with its old value, new value and reason.
- Tests needing two captures are skipped with a message naming the cause, and a
  comment saying they return when a second capture exists.
- The fixture asks the archive what the newest capture is, so the next loss or
  relabel does not repeat this.

## If you need more

Decision 140 for why the archive is now committed; `store/archive.py` for asking
the archive what it holds; `tests/conftest.py` for the session fixture Task A25
added.
