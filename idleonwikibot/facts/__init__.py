"""The facts the game keeps in its code rather than in a table, one declaration each.

A fact is a :class:`~core.extract.facts.Fact`: a name, where in the bundle it is
read (``at=``), the reader that reads it, and the model its record validates
against (``gives=``). Each module here holds a reader and its declaration, in the
folder of the system it belongs to, the way `repos/` and `models/` are laid out.

They are **discovered** by walking this package (`registry.py`), so adding a fact
is one new module with nothing registered by hand. The extract stage writes every
record to ``_customblocks.json``; a repository reads one typed with
``self.fact(DECLARATION)``, and a rule with ``self.rule(DECLARATION, key)``.
"""
