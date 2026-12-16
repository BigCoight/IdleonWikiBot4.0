"""The words a changelog shows for this project's names: a field or model split into words, a heading, an internal name told apart."""

from __future__ import annotations

import re

from idleonwikibot.models._core.base import Model

#: A field whose name says only where it sits in the game's row. Left exactly as
#: it is: `x1` admits that nobody knows what the column holds, and a prettified
#: "X 1" would only make the admission look like a name.
PLACEHOLDER = re.compile(r"[xi]\d+")


#: Where one word ends and the next begins in a camelCase name.
_WORDS = re.compile(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")


#: The words that make a field bookkeeping rather than a value: where a row
#: sits, what it is keyed or referenced by, where it came from, which of the
#: game's code blocks computes it or reads it. Read as whole words of the field's name
#: (``map_index``, ``companion_id``), never as substrings.
INTERNAL_KINDS = frozenset({
    "block", "code", "id", "ids", "idx", "index", "internal", "key", "keys", "order",
    "origin", "pos", "position", "read", "reads", "ref", "reference", "references",
    "route", "routes", "row", "slot", "source", "sources",
})


def internal(name: str) -> bool:
    """Whether a field's name says it is bookkeeping (:data:`INTERNAL_KINDS`)."""
    return not PLACEHOLDER.fullmatch(name) and any(
        word in INTERNAL_KINDS for word in name.split("_")
    )


def unconfirmed(model: type[Model]) -> list[str]:
    """The model's own written fields :func:`internal` names that it neither hides nor shows.

    A field excluded from the dump never reaches a changelog, so it needs no decision.
    """
    decided = model.declared("hide") | model.declared("show")
    own = model.__dict__.get("__annotations__", {})
    return sorted(
        name for name, field in model.model_fields.items()
        if name in own and not field.exclude and internal(name) and name not in decided
    )


def split(name: str) -> list[str]:
    """A camelCase or snake_case name as its words."""
    return _WORDS.sub(" ", name).replace("_", " ").split()


def words(name: str) -> str:
    """A field name as a label: sentence case, acronyms left alone.

    Sentence case rather than title case, and the two are separated because a
    field is not a heading. `displayName` and `display_name` are the same field
    and have to come out the same way -- capitalising every word makes the
    camelCase one "Display Name" and the snake_case one "Display name", which
    would put the same field under two labels depending on how the model
    happened to spell it.

    **A name that already contains a space is left alone.** No field is spelled
    that way, so such a name is a key out of the data -- an actor called
    ``NPCs 18``, a region called ``Region 0`` -- and splitting it on its case
    boundaries as though it were a field turns ``NPCs 18`` into ``NP cs 18``.
    """
    if " " in name:
        return name
    parts = split(name)
    if not parts:
        return name
    rest = [part if part.isupper() else part[:1].lower() + part[1:] for part in parts[1:]]
    return " ".join([parts[0][:1].upper() + parts[0][1:], *rest])


def heading(name: str) -> str:
    """A class name as a heading, keeping the capitals it was written with."""
    return " ".join(split(name)) or name


def title_of(repo_name: str, model_name: str = "") -> str:
    """A repository, said the way a reader would say it.

    The repository's own name, except where the model's name says the same
    thing with the part that matters restored: `SpelunkingUpgradeRepo` under
    `world7/spelunking/` is `SpelunkingUpgrade`, and "Upgrade" on its own is a
    heading that could be any of eleven repositories. The repository still wins
    where it is the more specific of the two -- `OrionUpgradeRepo` and
    `PoppyUpgradeRepo` share the model `OwlUpgrade`, and collapsing them to one
    heading would merge two different things.
    """
    stem = repo_name.removesuffix("Repo")
    if model_name.endswith(stem) and len(model_name) > len(stem):
        return heading(model_name)
    return heading(stem)
