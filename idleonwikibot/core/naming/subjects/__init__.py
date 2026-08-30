"""One collector per backlog, each answering in the shape `verdicts.Row` sets.

A collector's whole job is to run its routes and say what they found. It does
not order, does not print, and never promotes: where a person has written a
verdict down, that replaces the derived one rather than being averaged with it.
"""
