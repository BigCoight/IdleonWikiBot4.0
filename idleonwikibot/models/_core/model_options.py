"""A model's ``Meta`` block, read once into typed options: what a changelog, the export and a diff ask of a model."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, ValidationError

from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.field_reads import class_attributes, nearest_meta


class Options(BaseModel):
    """Everything a model's ``Meta`` may declare, each at its default where it declares none (see ``Model``)."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    match_on: str | None = None
    width: int | None = None
    labels: dict[str, str] = {}
    hide: tuple[str, ...] = ()
    show: tuple[str, ...] = ()
    title: str = ""
    kind: str | None = None
    reported_by: dict[str, str] = {}
    first_only: tuple[str, ...] = ()
    lift: tuple[str, ...] = ()
    qualify: str = ""
    drawn: str | None = None
    whole: bool = False
    costs: tuple[Cost, ...] = ()
    follows: dict[str, tuple[str, ...]] = {}


#: Every key a ``Meta`` block may declare.
META_KEYS = frozenset(Options.model_fields)


def options_of(model: type) -> Options:
    """The options ``model``'s ``Meta`` declares, as attribute lookup finds the block.

    Raises:
        TypeError: Naming the model, for a key no option has (``mach_on``) or a value of the wrong
            type: a typo would otherwise be ignored and the model diffed by position.
    """
    meta = nearest_meta(model)
    if meta is None:
        return Options()
    declared = class_attributes(meta)
    unknown = sorted(name for name in declared if not name.startswith("_") and name not in META_KEYS)
    if unknown:
        raise TypeError(f"{model.__name__}.Meta has unknown key(s) {unknown}. Valid keys are {sorted(META_KEYS)}.")
    try:
        given: dict[str, object] = {name: value for name, value in declared.items() if name in META_KEYS}
        return Options.model_validate(given)
    except ValidationError as error:
        raise TypeError(f"{model.__name__}.Meta: {error}") from error
