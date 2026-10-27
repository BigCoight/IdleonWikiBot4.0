"""A patch as pages a person reads, one per thing that changed.

:mod:`diff.data` and :mod:`diff.logic` answer *what moved*; this answers *what
changed*, which is a different question and wants a different shape. The
reference is the wiki's own patch pages -- ``Changelog/1.19/Items`` -- a page
per subject, a row per thing, the detail indented under the thing it belongs to,
rather than the flat field paths a comparison naturally produces.

**A page per repository and a page per logic function**, including the ones that
arrived or vanished whole. A patch that adds a function of 63 rules or a
repository of 400 rows is making its largest single statement, and one line on
an index is the wrong amount of room for it.

Three things happen here and nowhere else:

* **Rows are named.** ``A0`` becomes *Green Mushroom Card*, with the id kept
  beside it so it can still be looked up. Which field carries the name is the
  model's to declare -- see ``Meta.title`` -- because thirty repositories are
  keyed by a bare number and eight of those ship a name.
* **Rows keep the game's order.** The comparison sorts its keys, which puts
  ``A0, A1, A10, A11`` in that order. The export is already in the order the
  game keeps its rows in, and that is the order a reader is following.
* **Fields are labelled and ordered by the model**, through
  :mod:`diff.presentation`.

**A change is carried, not announced**, in the three places where announcing
one is the shorter thing to write:

* A row a patch *added* shows its fields, the same ones a changed row would
  show. "Something appeared" is what the count already says, and a patch brings
  387 such rows across 1.19 to 1.20. Fields it has no value for are left out
  and counted: a new card's empty slots are not what a reader came for.
* A **long value** is cut around the difference rather than from the start. A
  list says which element moved, a nested object names the field inside it that
  moved, and a long string is windowed around the change -- a list that changed
  at element 40 has the same first 70 characters on both sides.
* A row keyed by a **number** is headed by its own name, with the number
  beside it.

**A page is structure, not text.** The changelog stays renderable outside the
app, and the way to keep that true is for the thing being rendered to know
nothing about how. So this builds pages and three thin
renderers read them: plain text for the terminal, markdown for the written
document, and the app's templates for HTML. A model that declared its own
wikitext -- a ``writeWiki`` returning ``|key=value`` -- can serve only one of
the three.
"""
