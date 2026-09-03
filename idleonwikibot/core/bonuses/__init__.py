"""What improves a stat, gathered from every repository that states one.

Every repository answers *what does this thing do*. This answers the other
question a player has -- *what improves this number* -- by reading the one field
of each repository that states an effect, and grouping the rows a person has
grouped.

Three modules, and the split is the argument. :mod:`text` knows what the game's
substitution markers are and nothing else. :mod:`statements` sweeps the built
repositories for the fields `overrides/names/bonus_fields.toml` marks as stating
an effect, and refuses any it does not know about. :mod:`match` puts a statement
under a topic, by the game's own key, by a hand-written phrase, or -- weakly and
never bindingly -- by sharing a word.
"""
