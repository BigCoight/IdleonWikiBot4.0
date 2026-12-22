"""The History section's data: what each build changed, by the article it is drawn on.

``{{History}}`` at the foot of an article draws every build that changed it. It reads one page:

- a system's article, ``Module:History/<area>/<system>/data.json`` (:class:`shapes.SystemPage`), which
  ``Module:History/systems/data.json`` finds by the article's title;
- an item's, enemy's, NPC's or class's article, ``Module:History/pages/<00-ff>/data.json``
  (:class:`shapes.EntityPage`), the first two hex digits of the MD5 of ``<kind>:<title>`` (:func:`pages.bucket`).

**No page is shared by every article**: an update re-renders the articles whose page it changed, so each page
carries the builds, dates and introducing builds its own rows need.

**Everything is read from the stored comparisons** (``generated/history/changes/``): the rows each build
changed, the build that brought each row, and every item's sources. No capture is read, so a new build costs its
own comparison and nothing older.
"""
