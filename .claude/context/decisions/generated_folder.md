# One generated folder, branch overlays

Answered by the maintainer, 2026-11-03.

---

**A worktree's reads fall back path by path.** Its defaults point at its overlay,
`generated/branches/<branch>/` in the main checkout; every read goes through
`paths.reading`: a file or folder the overlay holds wins, otherwise the shared
folder's same path. Writes land in the overlay. On main, and for an explicit
`--sections-root`/`--exported-root`, nothing changes. Whole-version fallback was
refused: a command that writes one subfolder (`wiki/files`) would hide the rest
of that build.

**`exported/latest/` is the running checkout's own tracked copy.** A branch's
refresh writes its worktree's `generated/exported/latest/`, so the change shows in
the branch's diff and reaches main by merge; main's copy is never written by a
branch.

**Caches keyed by the code that made them are shared.** The export cache, the
unpacked pictures and the app's built pages go to main's `generated/cache/`: one key
is the same bytes whichever branch built it. What is not keyed that way (facts
histories, update checklists, subject drafts, the whole-bundle query list,
re-derived entries until they carry a shareable stamp) goes to the overlay.
