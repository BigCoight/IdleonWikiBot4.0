# `/review` fails where a build lacks the leaderboard section

On 1.22's sections as the main checkout held them on 2026-10-14, `/review`
answers "The page failed": `SectionNotFound: Section
'_server_leaderboard_history' was not found in version 1.22`. The review page
loads every repository, and the leaderboard history repository reads a server
section a build extracted before it existed does not have.

## What to build

- A repository whose section a build lacks is reported on the review page as
  not built for that build, as the report page reports a repository that
  failed, and the rest of the page draws.

## Acceptance

- `/review?version=1.22` draws on sections without
  `_server_leaderboard_history`, and names the repository it could not build.
