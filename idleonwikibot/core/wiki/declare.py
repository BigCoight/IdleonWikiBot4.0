"""Everything a subject declares with, under one import: ``from idleonwikibot.core.wiki import declare as d``.

A subject reads its repositories from its places' indexes (``repos/<area>/<system>/index.py``) and
declares with ``d.Subject``, ``d.Place``, ``d.Table``, ``d.Keyed``, ``d.Listed``, ``d.Values``, ``d.Sampled``,
``d.Shown`` and ``d.page_rows``.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.blocks import Keyed, Values
from idleonwikibot.core.wiki.listed import Listed
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.sampled import Sampled, page_rows
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place

__all__ = ["Keyed", "Listed", "Place", "Sampled", "Shown", "Subject", "Table", "Values", "page_rows"]
