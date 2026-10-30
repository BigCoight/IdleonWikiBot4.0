"""The wiki-side data layer: joins of repositories with wiki overrides that several pages or the machinery use.

Wiki names, item titles, pictures and display text live here. Layers: models, repos, views,
core/wiki, subjects. A view never holds game data (a repository's), page rows or one page's
assembly (its subject's), and never imports `core/wiki` or `subjects`
(`.claude/context/decisions/subject-pipeline.md`, "The wiki-side layer"; `tests/test_views.py`).
"""
