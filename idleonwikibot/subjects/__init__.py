"""The data pages, one module per ``Module:*/data.json`` page.

Every module here builds exactly one page as a
:class:`~idleonwikibot.core.wiki.data_page.DataPage`. A module declaring
a `Subject` class (``core/wiki/subject.py``) is found by discovery; one still
writing a builder function is listed in `data_pages.BUILDERS`. A subject too
large for one file is a package that still builds one page (`caverns/`,
`spelunking/`). What more than one subject uses is in the library (``docs/library.md``),
never in a subject.
"""
