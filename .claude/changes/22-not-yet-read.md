---
task: 22
bump: minor
format: true
renderer: false
---
- `update` ends by writing an update report, shown in the app at `/report` and
  linked from the front page: the facts that refused, the repositories that
  failed or have problems the previous build did not record, what is new in the
  "Not yet read" lists, and one line per comparison of the changelog.
- "Not yet read: tables" (`/not-yet-read/tables`) lists sections no repository
  reads, columns the game's handlers read that no repository reads, and
  exported columns still unnamed. A repository's reads are recorded while it
  builds.
- "Not yet read: code" (`/not-yet-read/code`) lists literal data in rules and
  handlers that no fact reads -- arrays, packed number strings, threshold
  chains, constant rules, runs of strings -- most literals first. A fact has
  read a structure when its reader sliced the literals and its record keeps
  their values; lists of screen positions are set aside.
- Both lists mark what is new against the build before, and `?new=1` shows only
  that.
- `not-yet-read --version <label>` writes the lists for a build already
  captured.
- The export writes `problems.json`: each repository's problems, filed under
  the repository that was building when it was recorded.
- `update --sections-root` reaches the logic stage too; it had read the default
  root there.
- The rule and handler browsers open already searching with `?q=`.

On 1.22 against 1.21: 115 tables, 15 columns, 25 unnamed columns and 179 code
entries (37 new); 5 of the code list's top 20 are not data.

`format: true`, measured: 1.22 exported with main's code and with this branch's,
from the same sections. All 1,854 files are identical; `problems.json` is new.
`renderer: false`: no logic rendering code changed.
