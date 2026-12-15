"""What a stat's formula reads, by the game code it reads it with: a term that reads a repository's rows
(``source``); the terms that are no bonus are `core/bonuses/vocabulary.WORKING`."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import RowParts
from idleonwikibot.models.overrides.names.bonus_terms import BonusTermsSource


class BonusTerm(Model):
    """One term the stat formulas read: the code (``call``, ``table`` or ``save``, its key arguments) and
    the repository whose rows it reads, with the evidence in the game's code; a working term's reason."""

    kind: str
    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    prefix: str = ""
    #: The file's, or else the one the called code shows; None where neither gives one.
    key: int | list[int] | None = None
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
    reading: str = ""
    text: str = ""
    via_repository: str = ""
    via_match: str = ""
    via_value: str = ""
    normalise: str = ""
    where: str = ""
    evidence: str = ""
    #: The game's lists the called branch's code reads (``HolesInfo``); none where the formulas' fact
    #: holds no such branch, or it reads a save or another block.
    lists: list[str] = []
    #: One of ``lists`` is a section of ``repository`` (or of the repository a Combined joins onto): the
    #: game's code shows the term reads that repository's rows.
    read_from_code: bool = False

    class Meta:
        hide = ("key", "key_divisor", "key_max", "key_min", "key_offset", "key_prefix", "key_times", "read_from_code", "slot", "slot_from")

    @classmethod
    def entered(cls, kind: str, entry: BonusTermsSource, lists: frozenset[str] = frozenset(),
                read_from_code: bool = False, code_key: int | list[int] | None = None) -> BonusTerm:
        """The term an entry of the file names, of ``kind``, with the lists its called code reads and,
        where the file leaves it out, the key the code shows."""
        given: dict[str, object] = {"kind": kind, "lists": sorted(lists), "read_from_code": read_from_code}
        if entry.key is None and code_key is not None:
            given["key"] = code_key
        return cls.model_validate(RowParts(entry, {*type(entry).model_fields, *given}, _kept, given),
                                  from_attributes=True)


def _kept(name: str, value: object) -> object:
    return value
