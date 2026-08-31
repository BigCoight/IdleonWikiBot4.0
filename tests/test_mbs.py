"""Reading Stencyl's ``.mbs`` container with the types the bundle declares."""

from __future__ import annotations

import gzip
import struct

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.mbs import TYPE_KEY, MbsError, read_mbs
from idleonwikibot.core.extract.mbs_types import MbsTypeError, Typedefs, read_typedefs

#: The seven built-in types and the header's three, in the order the engine's
#: ``basicTypes`` appends them. Their typecodes are 0 to 9.
BUILT_IN = [
    ("aa.BOOLEAN", "boolean", 1),
    ("aa.INTEGER", "integer", 4),
    ("aa.FLOAT", "float", 4),
    ("aa.STRING", "string", 4),
    ("aa.LIST", "list", 4),
    ("aa.DYNAMIC", "dynamic", 8),
    ("aa.NULL", "null", 0),
]

#: The engine's own hash of its type set, as the bundle states it: the same
#: number every ``.mbs`` header carries, written signed.
HASH = -1349349184


def declare(
    composed: list[tuple[str, str, str, list[tuple[str, str]]]],
    *,
    hashed: int = HASH,
    order: list[str] | None = None,
) -> bytes:
    """A bundle-shaped snippet declaring these types, the way the engine does.

    Args:
        composed: ``(expression, name, parent expression or "", fields)``, where
            a field is ``(name, type expression)``.
        hashed: What ``getHash`` returns.
        order: What ``addTypes`` pushes, defaulting to every composed type in
            the order given.
    """
    primitives = ",".join(f'{key}=new ng("{name}",{size})' for key, name, size in BUILT_IN)
    header = [
        ("pd.MBS_HEADER", "MbsHeader", "", _HEADER_FIELDS),
        ("Id.MBS_TYPE_INFO", "MbsTypeInfo", "", [("name", "aa.STRING")]),
        ("Ud.MBS_FIELD_INFO", "MbsFieldInfo", "", [("name", "aa.STRING")]),
    ]
    basic = ",".join(
        f"e.push({key})" for key, _name, _size in BUILT_IN
    ) + "," + ",".join(f"e.push({key})" for key, _n, _p, _f in header)
    initialisers = "".join(
        _initialiser(key, name, parent, fields)
        for key, name, parent, fields in header + composed
    )
    pushes = ",".join(
        f"this.types.push({key})"
        for key in (order if order is not None else [key for key, *_ in composed])
    )
    return (
        f'A["mbs.core.MbsTypes"]=aa,{primitives};'
        f"Pi.basicTypes=function(e){{return(e=[]),{basic},e}}(this);"
        f"{initialisers}"
        f"dg.prototype=E(Pi.prototype,{{addTypes:function(){{"
        f"gc.initializeType(),{pushes}}},"
        f"getHash:function(){{return {hashed}}},__class__:dg}});"
    ).encode()


#: ``MbsHeader``'s own fields, which are what say where everything else is.
_HEADER_FIELDS = [
    ("version", "aa.INTEGER"),
    ("typeTableHash", "aa.INTEGER"),
    ("typeTablePointer", "aa.INTEGER"),
    ("stringTablePointer", "aa.INTEGER"),
    ("root", "aa.DYNAMIC"),
]


def _initialiser(key: str, name: str, parent: str, fields: list[tuple[str, str]]) -> str:
    inherit = f",{key}.inherit({parent})" if parent else ""
    made = "".join(
        f',{key}.createField("{field}",{held})' for field, held in fields
    )
    holder = key.split(".")[0]
    return f'{holder}.initializeType=function(){{{key}=new oc("{name}"){inherit}{made}}};'


def typedefs(
    composed: list[tuple[str, str, str, list[tuple[str, str]]]],
    *,
    hashed: int = HASH,
    order: list[str] | None = None,
) -> Typedefs:
    """The declared types of a snippet, as the extractor reads them."""
    return read_typedefs(parse(declare(composed, hashed=hashed, order=order)))


class Writer:
    """A ``.mbs`` buffer built the way the engine's writer lays one out.

    The header comes first, then a zero-length string at byte 24 -- which is
    string 0, and how a field says it has no text -- and then whatever the test
    allocates. The string table is written last, at the address the header names.
    """

    def __init__(self, defs: Typedefs) -> None:
        self.defs = defs
        self.body = bytearray()
        self.strings: list[str] = [""]

    @property
    def at(self) -> int:
        """Where the next allocation will land."""
        return 28 + len(self.body)

    def integer(self, value: int) -> None:
        self.body += struct.pack(">i", value)

    def string(self, text: str) -> int:
        if text not in self.strings:
            self.strings.append(text)
        return self.strings.index(text)

    def code(self, name: str) -> int:
        for index, one in enumerate(self.defs.types):
            if one.name == name:
                return index
        raise AssertionError(f"no type called {name}")


def _file(defs: Typedefs, writer: Writer, root: tuple[str, int], **rest: int) -> bytes:
    """A file whose string table sits after the body, as the game writes one."""
    pool_at = writer.at
    text = bytearray()
    offsets = bytearray(struct.pack(">i", len(writer.strings)))
    starts = []
    for index, one in enumerate(writer.strings):
        starts.append(24 if index == 0 else pool_at + len(text))
        if index:
            text += struct.pack(">i", len(one)) + one.encode("ascii")
    table_at = pool_at + len(text)
    offsets += b"".join(struct.pack(">i", start) for start in starts)
    header = struct.pack(
        ">iiii",
        rest.get("version", 2),
        rest.get("hashed", HASH),
        0,
        table_at,
    ) + struct.pack(">ii", writer.code(root[0]), root[1])
    return bytes(header + b"\x00\x00\x00\x00" + writer.body + text + offsets)


# ----------------------------------------------------------------------
# The declarations
# ----------------------------------------------------------------------

RESOURCE = ("gc.MBS_RESOURCE", "MbsResource", "", [("id", "aa.INTEGER"), ("name", "aa.STRING")])
SPRITE = (
    "kd.MBS_SPRITE",
    "MbsSprite",
    "gc.MBS_RESOURCE",
    [("loop", "aa.BOOLEAN"), ("scale", "aa.FLOAT"), ("frames", "aa.LIST")],
)


def test_the_built_in_types_keep_the_typecodes_the_engine_gives_them() -> None:
    # A file names a type by its position in this list. Sorting it, or building
    # it from the composed types alone, decodes every object as another type.
    defs = typedefs([RESOURCE])
    assert [one.name for one in defs.types[:7]] == [
        "boolean", "integer", "float", "string", "list", "dynamic", "null"
    ]
    assert defs.types[7].name == "MbsHeader"
    assert defs.types[10].name == "MbsResource"


def test_a_field_sits_at_the_total_of_the_sizes_before_it() -> None:
    defs = typedefs([RESOURCE])
    resource = defs.named("MbsResource")
    assert [(one.name, one.address) for one in resource.fields] == [("id", 0), ("name", 4)]
    assert resource.size == 8


def test_an_inherited_type_starts_where_its_parent_ends() -> None:
    # The one-byte boolean is the point: MbsSprite's float would be four bytes
    # further along if anything here rounded a field up to a word.
    defs = typedefs([RESOURCE, SPRITE])
    sprite = defs.named("MbsSprite")
    assert [(one.name, one.address) for one in sprite.fields] == [
        ("id", 0), ("name", 4), ("loop", 8), ("scale", 9), ("frames", 13)
    ]
    assert sprite.size == 17


def test_the_hash_is_the_one_the_bundle_states() -> None:
    assert typedefs([RESOURCE]).hash == HASH


def test_a_typecode_naming_a_type_the_bundle_never_declares_is_refused() -> None:
    with pytest.raises(MbsTypeError, match="never declares"):
        typedefs([RESOURCE], order=["gc.MBS_RESOURCE", "zz.MBS_NOTHING"])


def test_a_bundle_with_no_declarations_at_all_is_refused() -> None:
    with pytest.raises(MbsTypeError, match="complete type set"):
        read_typedefs(parse(b"var a=1;"))


def test_a_field_typed_as_something_undeclared_is_refused() -> None:
    with pytest.raises(MbsTypeError, match="not a type"):
        typedefs([("x.MBS_X", "MbsX", "", [("a", "aa.NOPE")])])


def test_asking_a_type_for_a_field_it_has_not_got_says_so() -> None:
    with pytest.raises(MbsTypeError, match="declares no field"):
        typedefs([RESOURCE]).named("MbsResource").field("colour")


# ----------------------------------------------------------------------
# The container
# ----------------------------------------------------------------------


def _one_resource(defs: Typedefs) -> bytes:
    writer = Writer(defs)
    at = writer.at
    writer.integer(7)
    writer.integer(writer.string("Scenery"))
    return _file(defs, writer, ("MbsResource", at))


def test_a_record_reads_each_field_at_its_declared_address() -> None:
    defs = typedefs([RESOURCE])
    root = read_mbs(_one_resource(defs), defs).root
    assert root == {TYPE_KEY: "MbsResource", "id": 7, "name": "Scenery"}


def test_a_gzipped_file_is_unpacked_the_way_the_game_packs_it() -> None:
    defs = typedefs([RESOURCE])
    packed = gzip.compress(_one_resource(defs))
    assert read_mbs(packed, defs).root["name"] == "Scenery"


def test_string_zero_is_the_empty_string_and_not_a_missing_one() -> None:
    # Every text field the game left blank points at index 0, so reading that as
    # absent would turn "no description" into a hole in the record.
    defs = typedefs([RESOURCE])
    writer = Writer(defs)
    at = writer.at
    writer.integer(1)
    writer.integer(0)
    assert read_mbs(_file(defs, writer, ("MbsResource", at)), defs).root["name"] == ""


def test_a_list_carries_its_own_length_and_element_type() -> None:
    defs = typedefs([RESOURCE, SPRITE])
    writer = Writer(defs)
    listed = writer.at
    writer.integer(3)
    writer.integer(writer.code("integer"))
    for value in (40, 50, 60):
        writer.integer(value)
    at = writer.at
    writer.integer(2)
    writer.integer(writer.string("Monster"))
    writer.body += b"\x01"
    writer.body += struct.pack(">f", 1.0)
    writer.integer(listed)
    found = read_mbs(_file(defs, writer, ("MbsSprite", at)), defs).root
    assert found["frames"] == [40, 50, 60]
    assert found["loop"] is True
    assert found["scale"] == pytest.approx(1.0)


def test_a_null_list_and_an_empty_one_stay_different() -> None:
    # The game writes address zero for a field it never set and a real list of
    # length zero for one it set to nothing. Folding them together would say the
    # editor had emptied a list it never touched.
    defs = typedefs([RESOURCE, SPRITE])
    writer = Writer(defs)
    empty = writer.at
    writer.integer(0)
    writer.integer(writer.code("integer"))
    at = writer.at
    writer.integer(2)
    writer.integer(0)
    writer.body += b"\x00"
    writer.body += struct.pack(">f", 1.0)
    writer.integer(empty)
    assert read_mbs(_file(defs, writer, ("MbsSprite", at)), defs).root["frames"] == []

    writer = Writer(defs)
    at = writer.at
    writer.integer(2)
    writer.integer(0)
    writer.body += b"\x00"
    writer.body += struct.pack(">f", 1.0)
    writer.integer(0)
    assert read_mbs(_file(defs, writer, ("MbsSprite", at)), defs).root["frames"] is None


def test_a_file_written_against_other_types_is_refused_rather_than_read() -> None:
    # The whole point of the hash. Every offset in the file is a field address
    # this build computed, so a file from a build with one more field decodes
    # into numbers that are all the right shape and all wrong.
    defs = typedefs([RESOURCE])
    writer = Writer(defs)
    at = writer.at
    writer.integer(1)
    writer.integer(0)
    with pytest.raises(MbsError, match="type set"):
        read_mbs(_file(defs, writer, ("MbsResource", at), hashed=99), defs)


def test_another_container_version_is_refused() -> None:
    defs = typedefs([RESOURCE])
    writer = Writer(defs)
    at = writer.at
    writer.integer(1)
    writer.integer(0)
    with pytest.raises(MbsError, match="version"):
        read_mbs(_file(defs, writer, ("MbsResource", at), version=3), defs)


def test_a_file_too_short_to_hold_a_header_is_refused() -> None:
    with pytest.raises(MbsError, match="too short"):
        read_mbs(b"\x00\x00\x00\x02", typedefs([RESOURCE]))


def test_a_record_reaching_past_the_end_of_the_file_is_refused() -> None:
    defs = typedefs([RESOURCE])
    writer = Writer(defs)
    writer.integer(1)
    writer.integer(0)
    built = _file(defs, writer, ("MbsResource", 10_000))
    with pytest.raises(MbsError, match="outside"):
        read_mbs(built, defs)
