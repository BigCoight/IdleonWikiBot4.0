"""Each repository's row style, read from its model: its key, its name field, the models it holds, by repository."""

from __future__ import annotations

from dataclasses import replace
from functools import cache
from typing import Any, get_args, get_origin

from pydantic.alias_generators import to_camel

from idleonwikibot.core.diff.presentation.row_style import DISPLAY_NAME, RowStyle
from idleonwikibot.core.diff.presentation.words import (
    PLACEHOLDER,
    internal,
    title_of,
    words,
)
from idleonwikibot.core.diff.subjects import SubjectKind
from idleonwikibot.models.base import Model
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import folder_of
from idleonwikibot.repos.registry import all_repositories


def _exported_key(model: type[Model], name: str) -> str:
    """What one field is called in the exported JSON.

    The models declare their aliases through ``alias_generator=to_camel`` and a
    handful override it by hand, so the alias is asked for rather than
    recomputed -- the hand-written ones are exactly the fields that would be got
    wrong by recomputing.
    """
    info = model.model_fields[name]
    return info.alias or info.serialization_alias or to_camel(name)


def _declared(model: type[Model], key: str) -> dict[str, Any]:
    value = model.meta(key, None)
    return dict(value) if isinstance(value, dict) else {}


def style_of_model(model: type[Model], title: str, category: str = "") -> RowStyle:
    """One model's presentation: what its fields are called, and in what order.

    Split from :func:`style_of` so the declaration can be exercised without a
    repository around it -- the thing being declared is the model's, and a test
    that has to invent a repository to reach it is testing the wrong seam.
    """
    kin = [model, *_descendants(model)]
    labels: dict[str, str] = {}
    hidden: set[str] = set()
    shown: set[str] = set()
    deferred: dict[str, Any] = {}
    keys: dict[str, str] = {}
    for one in kin:
        labels.update(_declared(one, "labels"))
        hidden |= one.declared("hide")
        shown |= one.declared("show")
        deferred.update(one.meta("reported_by", {}) or {})
        keys.update(
            {name: _exported_key(one, name) for name in one.model_fields}
        )
    hidden |= {name for name in keys if internal(name) and name not in shown}
    declared = model.meta("title", None)
    sort = model.meta("kind", None)
    shape = model.meta("drawn", None)
    return RowStyle(
        title=title,
        category=category,
        labels={
            key: labels.get(name, name if PLACEHOLDER.fullmatch(name) else words(name))
            for name, key in keys.items()
        },
        order=tuple(keys.values()),
        hidden=frozenset(keys[name] for name in hidden if name in keys),
        nested={
            keys[name]: replace(
                style_of_model(held, title_of(held.__name__, held.__name__)),
                by_key=get_origin(one.model_fields[name].annotation) is dict,
            )
            for one in kin
            for name, held in _held_models(one).items()
        },
        reported_by={
            keys[name]: where for name, where in deferred.items() if name in keys
        },
        title_field=keys.get(str(declared), DISPLAY_NAME),
        kind_field=keys.get(str(sort), "") if sort else "",
        key_field=keys.get(str(model.match_on()), ""),
        model=model,
        first_only=frozenset(
            keys[name] for name in (model.meta("first_only", ()) or ()) if name in keys
        ),
        lifted=frozenset(
            keys[name] for name in (model.meta("lift", ()) or ()) if name in keys
        ),
        qualify_field=keys.get(str(model.meta("qualify", "") or ""), ""),
        drawn=SubjectKind(shape) if shape else None,
    )


def _descendants(model: type[Model]) -> list[type[Model]]:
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


def _held_models(model: type[Model]) -> dict[str, type[Model]]:
    """Each field of one model that holds another model, and which model.

    Reads the annotation rather than a row, so a field that happens to be empty
    on the build being read still knows what it holds. A model in a list, in
    an optional, or declared directly all answer the same -- those are the three
    shapes the models here use, and a field holding two different models is not
    one of them and is left out rather than guessed at.
    """
    found: dict[str, type[Model]] = {}
    for name, declared in model.model_fields.items():
        held = _model_in(declared.annotation)
        if held is not None and held is not model:
            found[name] = held
    return found


def _model_in(annotation: Any) -> type[Model] | None:
    """The `Model` a type holds, one container or union deep."""
    if isinstance(annotation, type) and issubclass(annotation, Model):
        return annotation
    inside = [
        found
        for argument in get_args(annotation)
        if (found := _model_in(argument)) is not None
    ]
    return inside[0] if len(inside) == 1 else None


def style_of(repo: type[Repository[Any]]) -> RowStyle:
    """One repository's presentation, derived from its model and its overrides."""
    model = repo.model_class()
    return replace(
        style_of_model(model, title_of(repo.__name__, model.__name__), folder_of(repo)),
        names=repo.key_namespace(),
    )


@cache
def styles() -> dict[str, RowStyle]:
    """Every repository's presentation, by repository name."""
    return {repo.__name__: style_of(repo) for repo in all_repositories()}


def style_for(name: str, category: str = "") -> RowStyle:
    """One repository's presentation, or a derived one for a name nothing claims.

    An archived export can name a repository this build no longer has -- that is
    what an archive is for. Falling back to the derivation rather than raising
    keeps such a comparison readable, and a repository that has genuinely gone
    is reported by the comparison itself rather than by a crash in the renderer.
    """
    found = styles().get(name)
    if found is not None:
        return found
    return RowStyle(
        title=title_of(name),
        category=category,
        labels={},
        order=(),
        hidden=frozenset(),
    )
