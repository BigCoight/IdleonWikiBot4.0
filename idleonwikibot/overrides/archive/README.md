# `overrides/archive/`

A file here claims what a build is called.

1 files. Generated from each file's header by `python -m idleonwikibot.core.tools.reports.override_readmes`; edit the header, not this table.

| File | What it controls | Read by | Written by code | Check |
| --- | --- | --- | --- | --- |
| `versions.toml` | What each archived bundle is called, keyed by the hash that identifies it. | `core/store/archive.py`, `core/store/versions.py` | yes | NOT CHECKABLE: the game ships no build label; a bundle is identified by its own SHA-256, which `archive capture` computes. |
