"""What a stat's formula reads, by the game code it reads it with: a term that reads a repository's rows
(``source``), a total summed over what is worn (``total``), or a term that is no bonus (``working``)."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import RowParts
from idleonwikibot.models.overrides.names.bonus_terms import (
    BonusTermsSource,
    BonusTermsTotal,
    BonusTermsWorking,
)


class BonusTerm(Model):
    """One term the stat formulas read: the code (``call``, ``table`` or ``save``, its key arguments) and
    the repository whose rows it reads, with the evidence in the game's code; a total's field and label;
    a working term's reason."""

    kind: str
    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    prefix: str = ""
    key: int | list[int] = 0
    key_min: int | None = None
    key_max: int | None = None
    key_offset: int = 0
    key_times: int = 1
    descends: bool = False
    key_divisor: int = 0
    key_prefix: str = ""
    slot: int | None = None
    slot_from: int = 0
    rule: str = ""
    repository: str = ""
    #: How the row is read, as the file still writes it; each leaves for a typed read on the row's model.
    match: str = ""
    text: str = ""
    via_repository: str = ""
    via_match: str = ""
    via_value: str = ""
    normalise: str = ""
    where: str = ""
    #: A total's field, its stat's label and the total it is kept in.
    field: str = ""
    label: str = ""
    total: str = ""
    evidence: str = ""
    reason: str = ""

    @classmethod
    def entered(cls, kind: str, entry: BonusTermsSource | BonusTermsTotal | BonusTermsWorking) -> BonusTerm:
        """The term an entry of the file names, of ``kind``."""
        return cls.model_validate(RowParts(entry, {*type(entry).model_fields, "kind"}, _kept, {"kind": kind}),
                                  from_attributes=True)


def _kept(name: str, value: object) -> object:
    return value
