# `overrides/archive/`

A file here claims what a build is called.

2 files. Generated from each file's header by `python -m idleonwikibot.core.tools.reports.override_readmes`; edit the header, not this table.

| File | What it controls | Read by | Written by code | Check |
| --- | --- | --- | --- | --- |
| `former_labels.toml` | The label each build from before the renumbering at 1.00 was captured and published under, by the label it has now: a version the game stated (`O1.81`), or the day of a build that stated none (`2021-04-02`). | `core/cli/wiki_build_names.py`, `core/wiki/changelog_page/titles.py` | -- | NOT CHECKABLE: what this project's own changelog pages were called before their builds were renamed; nothing in the game names them. |
| `versions.toml` | What each archived bundle is called, keyed by the hash that identifies it. | `core/store/archive.py`, `core/store/versions.py` | yes | NOT CHECKABLE: the game ships no build label; a bundle is identified by its own SHA-256, which `archive capture` computes. |
