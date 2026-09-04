---
task: 78
bump: patch
format: false
renderer: false
---
- **One tree per kind of page.** The wikitext export is
  `wikitext/repo/` and `wikitext/changes/` rather than nine repository
  directories beside `_changes/`. `_omitted.json` and `_uploaded.json` are
  records about the export rather than pages, and stay at the top of
  `wikitext/`.
- **The uploader is told which tree it walks.** `wiki.trees` holds the
  `wikitext` name, the `Tree` enum and `title_of`, and the tree decides the
  title -- an entity page is its own title, a changelog page is
  `Changelog/<version>/<Name>`. **The underscore rule is deleted**, not kept as
  a second guard: it could only say what a directory was not, and a repository
  whose name began with an underscore would have stopped publishing with
  nothing reporting it.
- **`logic/` is not created.** Nothing writes it, and a directory that always
  exists and is always empty claims something does. `Tree` has no `LOGIC`
  member for the same reason.

Paths moved and nothing else, measured against a copy of the export taken
before the move and run against the main checkout's sections: **2,898 entity
pages** compared by *(repository, published title, text)* and **19 changelog
pages** by *(filed path, published title, text)* -- none added, none missing,
none whose text changed. The comparison against the reference export is
unchanged to the line: 2,505 shared, 407 identical, 393 new, 107 missing.

`format` measured false: the JSON export is **782 files identical** either
side, and nothing under `core/store/` reads or writes `wikitext/`, so it is not
an archived artefact and `formatVersion` does not describe it. A consumer
reading the wikitext tree by path does see the move.
