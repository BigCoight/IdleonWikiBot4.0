"""The data pages, one module per ``Module:*/data.json`` page.

Every module here builds exactly one page as a
:class:`~idleonwikibot.core.wiki.subjects.shared.DataPage`, and
`data_pages.BUILDERS` lists its builder. A subject too large for one file is a
package that still builds one page (`caverns/`, `spelunking/`). What more than
one subject uses is in :mod:`.shared`, which builds no page.
"""
