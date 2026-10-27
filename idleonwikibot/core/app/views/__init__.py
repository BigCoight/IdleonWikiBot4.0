"""Build the data each page needs, without the ``http.server`` glue around it.

Kept apart from :mod:`app.server` so the meat of the app is plain functions
over an :class:`~store.archive.Archive` -- callable from a test with a temporary
archive, no server started and no HTTP involved. Every function here calls
straight into the same modules the CLI does; nothing recomputes game data.
"""
