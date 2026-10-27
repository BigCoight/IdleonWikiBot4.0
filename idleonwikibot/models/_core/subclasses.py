"""The models that inherit a model: what a repository whose model is the root can build."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


def descendants(model: type[Model]) -> list[type[Model]]:
    """Every model that inherits from this one, in name order.

    **A repository's declared model is not always the model of its rows.**
    `SpecificItemRepo` says `Repository[BaseItem]` and builds one of twenty
    subclasses per row, so a style read off the root alone knows five fields of
    a helmet's eighteen -- and, worse, silently drops what those twenty declare.
    `CardItem.Meta.hide` naming `card_data` did nothing at all, because the root
    has no such field for the name to match.

    So a style is built over the root **and everything that inherits it**: the
    rows a repository actually produces are what its presentation is about.
    Where two subclasses declare the same field name they agree about it -- they
    inherit the alias rule -- and the last one seen wins, which is the same
    answer either way.
    """
    found: dict[str, type[Model]] = {}
    stack = list(model.__subclasses__())
    while stack:
        one = stack.pop()
        if one.__name__ in found:
            continue
        found[one.__name__] = one
        stack.extend(one.__subclasses__())
    return [found[name] for name in sorted(found)]
