# Task A82 — Release writes its message to a file

`release` wrote 4.61.0's files and then failed to commit them:

```
FileNotFoundError: [WinError 206] The filename or extension is too long
```

`core/store/release.py:435`:

```python
subprocess.run(["git", "commit", "-m", subject, "-m", body], cwd=root, check=True)
```

**The whole changelog entry goes on a command line.** Task A79's note is 733
lines, which is past what Windows accepts in a process's arguments. The release
left `pyproject.toml`, `RELEASES.md` and the consumed fragment staged and
uncommitted, and the architect committed them by hand.

**Everything below was measured 2026-09-06. Re-take it.**

## Why it matters more than the crash

The half-finished state is the fault, not the exception. `release` does three
things — bump the version, write `RELEASES.md`, consume the fragments — and then
commits them as one act. Failing at the commit leaves all three done and
unrecorded, and the next `release` run starts from a tree that already has the
new numbers in it. Nothing said that; the traceback is about a filename.

It has never fired before because no note was long enough. It will fire again,
because notes are getting longer: this one was a task that ran for two days.

## What to build

- **The message goes to a file, not an argv.** `git commit -F <path>`, or `-F -`
  on stdin. The subject and body join with a blank line as they do now.
- **A failed commit is not a half-done release.** Either the write and the commit
  are one recoverable step, or the failure says what was written and what to do
  about it. Say which you chose and why.
- **The size that broke it is a test.** A fragment long enough to have failed
  before now passes, exercised through the real path rather than a mocked
  `subprocess`.

## Already decided

Decision 95 stands: a worker declares a level, the number is assigned on `main`
after the merge. **This changes how the commit is made and nothing about how the
number is chosen.** `RELEASES.md`'s content is unchanged — the entry 4.61.0
carries is right, and was written before the failure.

## Acceptance

- **A release whose fragment is 733 lines commits.** The number is the one that
  actually failed; use it or larger.
- **A release that cannot commit leaves nothing half-applied**, or says exactly
  what it left. Show the failure path, not only the success.
- **The commit's content is unchanged** — subject, blank line, body — compared
  byte for byte against one made the old way with a short fragment.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/store/release.py` is the whole of it — `:433-436` is the commit, and the
`Result` dataclass at `:105` is what reports the hash. `.claude/changes/README.md`
is the fragment format. 4.61.0's entry in `RELEASES.md` is what a long one looks
like.
