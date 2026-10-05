"""What feeds a stat, read from the game's own formulas.

Every repository answers *what does this thing do*. This answers the other
question a player has -- *what improves this number* -- from the formula the game
computes the number with.

Three modules, and the split is the argument. :mod:`terms` reads a formula's
terms out of the game's code: a block called with a row's key, a value read from
the game's totals table by key, a read of the player's save. :mod:`resolve`
finds the rows each term's key reads, by ``overrides/names/bonus_terms.toml``,
never by the words of a description. :mod:`marks` knows what the game's
substitution marks are, for whoever draws a row's text.
"""
