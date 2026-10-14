---
task: 38-missing-data
bump: patch
format: false
renderer: false
---
- `/review` on a build lacking a section a repository reads (1.22 without `_server_leaderboard_history`) draws, and lists the repositories it could not build under "Repositories not built for this build" instead of answering "The page failed".
- The app server takes the fact-history root (`history_root`) as it takes `exported_root`; the crawler test points it at an empty folder, so the crawl no longer reads the checkout's `generated/facts/`.
