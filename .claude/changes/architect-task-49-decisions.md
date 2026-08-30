---
task: architect
bump: patch
format: false
---
- Task 49 settled four ways: **no `python` fence anywhere** (the pages are read
  locally, so the one argument for it is gone); **`save.`, `cache.` and shipped
  tables are three colours**, which is decision 65 made visible; **`is not set`
  becomes one phrase**; **the comment lines stay**.
- New scope: **table reads are clickable, in the app only.** Measured — **84
  distinct `CustomLists`/`CustomMaps` names, 76 reaching a repository, 553 of 571
  reference sites (96%) becoming links.** Read off `app/crossref.py`, which
  already links a repository to the rules that read its section; this is that
  mapping backwards, not a second one.
- **A section is not always one repository** — `Research` is read by three — and
  picking one arbitrarily is decision 22 wearing a hyperlink.
