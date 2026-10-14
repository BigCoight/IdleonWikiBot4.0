# Five server-snapshot tests fail on main

**Touches:** `tests/test_server_data.py`, `tests/test_friend_bonuses.py`, `tests/test_export.py`, the server pass

## Measured

On main `78400fe5` (2026-10-15), run in the main checkout with `-m "not slow"`:

- `test_server_data.py::test_the_pass_writes_each_document_read_and_nothing_refused`:
  the pass writes `_server_tournament_history` (1), `_server_leaderboard_history`
  (6) and two more sections before `_server_vars` (78); the test expects only
  `_server_vars`.
- `test_server_data.py::test_a_bundle_no_snapshot_was_taken_against_gets_no_section`:
  a bundle with no snapshot still gets `_server_tournament_history`.
- `test_server_data.py::test_server_variables_are_a_repository_keyed_by_name`:
  `GameVERSION` was taken `2026-10-14T06:11:46Z`; the test expects
  `2026-09-28T23:20:33Z`.
- `test_friend_bonuses.py::test_each_bonus_is_dated_by_the_builds_that_offered_it`:
  `KeyError: 'from'` on Total Damage.
- `test_export.py::TestRegistry::test_every_registered_repository_builds[1.22]`:
  `TournamentSeasonRepo` built empty on 1.22 and recorded no problem naming
  `_server_tournament_history`.

The tournament sections arrived with the Pet Mart and Tournament pages; the
snapshot time follows the newest snapshot in the server archive.

## What to build

The server tests pin what they read (a fixed snapshot, not the archive's
newest), the pass's expected sections include the tournament ones or a bundle
with no snapshot gets none, and `TournamentSeasonRepo` names its missing
section when it builds empty.
