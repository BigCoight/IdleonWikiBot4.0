# 1.21's label is not committed

**Seen 2026-09-06**, verifying task A88 in a worktree taken from `main`.

`changelog 1.20d 1.21` fails in any fresh checkout:

```
error: No capture labelled '1.21'. The archive holds: 1.20b, 1.20, 1.20a, ...
       1.20c, 1.20d, 47a60ba994e6
```

The capture itself is committed -- `archive/47a60ba994e6/` with its bundle and
its pak, and a register row in `archive/index.json`. What is not committed is
the row in `idleonwikibot/overrides/archive/versions.toml` that names it, which
sits as an uncommitted modification in the main checkout:

```
 M idleonwikibot/overrides/archive/versions.toml
```

Without it the build resolves under its own short hash, so every command that
takes a label needs `47a60ba994e6` and every report is headed with a hash. The
capture is not lost and nothing has to be re-run; one line has to be committed.

Left alone by task A88 on purpose: it is the archiving run's row, and putting
somebody else's uncommitted change into a task branch is how two changes come to
share one commit.

Worth a check on the next capture: nothing failed when the label was not
committed, and nothing said it had not been.
