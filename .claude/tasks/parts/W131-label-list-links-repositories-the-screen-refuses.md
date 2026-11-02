# Task W131 — The Label list links repositories its screen refuses

**Touches:** `core/app/templates/label_list.html`, `core/app/labelling_view.py`

## Measured

On 1.22 (main's sections and export), `/label` lists 190 sections and links
237 repositories in their "read by" column. **153 of the 237** open
`/label?version=1.22&repo=<name>` to a 404: `labelling_view.page_context`
raises `ValueError` for a repository of more than one table or whose model
binds no column, e.g. `AchievementRepo reads 4 table(s) and its model binds 0
column(s); the screen opens a repository of one table`. The fixture crawl in
`tests/test_app_crawl.py` has no such repository, so it does not see this.

## What to build

A repository the screen cannot open is not linked from the list, or its link
opens the section the repository reads instead. Either way, no link on `/label`
leads to a 404; the archive crawl (`tests/test_app_crawl_archive.py`) then
asserts no 404 as well as no 5xx.
