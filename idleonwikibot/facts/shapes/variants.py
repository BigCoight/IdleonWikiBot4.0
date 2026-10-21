"""A fact whose code the game rewrote: one shape per form, newest first.

When a build restructures the code a fact reads (an arm added to a chain, a
literal hoisted into a local, a value that became an assignment), the shape
for the new form is added **in front of** the shape that read the old builds,
never in its place. Every archived build the fact read before still reads, and
``facts-history`` refuses a fact that reads fewer builds than its history holds.

Each shape must give a record the fact's model accepts: a field only the newer
form holds is optional in the model.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound, Reader, Record


@dataclass(frozen=True, eq=False)
class Variants:
    """The record of the first of ``shapes`` that reads, newest first. Compared
    and hashed as itself, as a reader function is.

    Raises:
        ValueError: At declaration, with fewer than two shapes.
    """

    shapes: tuple[Reader, ...]

    def __post_init__(self) -> None:
        if len(self.shapes) < 2:
            raise ValueError("Variants needs two shapes or more: one shape is the shape itself")

    def __call__(self, node: Node, source: bytes) -> Record:
        return self.first(node, source)[1]

    def first(self, node: Node, source: bytes) -> tuple[int, Record]:
        """The index of the first shape that reads ``node``, and its record.

        Raises:
            FactNotFound: The newest shape's refusal, where none reads: what a
                new build changed is told against the newest form.
        """
        newest: FactNotFound | None = None
        for at, shape in enumerate(self.shapes):
            try:
                return at, shape(node, source)
            except FactNotFound as error:
                newest = newest or error
        assert newest is not None
        raise newest
