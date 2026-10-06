"""Label a game table into a repository: the evidence, the labels and the writer.

The app's labelling screen is a view over this package. A section's columns
come with what the data says about them (:mod:`.evidence`); a person names
them and picks their types (:mod:`.labels`); the writer renders the model, the
repository and the test (:mod:`.render`) or edits an existing model's field
lines in place (:mod:`.existing`), and records the side lists the change needs
(:mod:`.side_lists`). :mod:`.save` puts the files on disk.

**Nothing here chooses a type.** A suggestion carries its evidence and is
applied only by the person reading it: a column of ``"500"`` looks like a count
and a column of ``"0"`` like a flag, and both readings are wrong often enough
that a plausible answer in the wrong place is worse than none.
"""
