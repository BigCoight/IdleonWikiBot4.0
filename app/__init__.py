"""A local web app over the archive: the changelog, the rule browser and the
data browser, served by stdlib ``http.server`` and opened in a browser.

The constraint that shapes everything here: this is a view over the archive,
not a second implementation. Every page is built from the same functions the
CLI calls -- :func:`store.report.build_changelog`, :func:`diff.logic.diff_rules`
and friends -- reading the same ``archive/`` the CLI reads. Where a page needs
data the archive does not hold, the archive gains it first (see
:mod:`logic.rules`'s ``RuleRecord``, added alongside this package); nothing here
re-derives game data on its own.

Read-only, and single-user: it binds to localhost only and has no
authentication, because it is a developer's own tool over their own machine's
archive, not a service anyone else reaches.
"""

from __future__ import annotations
