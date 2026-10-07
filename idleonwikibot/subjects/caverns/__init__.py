"""The Caverns: every table the game holds for them, on one data page.

Each module here builds one section of ``Module:Caverns/data.json`` -- the
villagers, the schematics, and so on -- and :mod:`.page` puts them together.
``Module:Caverns`` draws each table from its section. One page rather than one
per subject: an article loads it once, however many tables it draws.
"""
