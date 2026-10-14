"""Draft a fact no shape fits: a declaration, its model, a test and a one-row repository.

``new-repo`` drafts a table's model from row 0. This drafts a code-held fact
from one string in the code: the string anchors a hand-written reader, and the
draft reader returns the code around it -- the largest expression holding the
string, at most :data:`LIMIT` bytes, inside one statement. That is a record
that reads and validates on the build it was drafted from, and the place a
person starts: the TODO is to name the values the game holds there and read
each one out.

Two files, neither overwritten:

- ``idleonwikibot/facts/<system>/<name>.py``: the record's model, the reader,
  and the :class:`~core.extract.facts.Fact`, published as a repository of one
  row (:class:`~core.extract.facts.OneRow`);
- ``tests/test_fact_<name>.py``: the code read, as the smallest bundle that
  holds it, and the record the reader takes from it.

**A string the code holds more than once is refused**, each place listed: a
reader that picks one of several matches by position picks another the day the
code moves.
"""

from __future__ import annotations

import json
import keyword
import re
from dataclasses import dataclass
from pathlib import Path

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.anchors import Literal, around, occurrences

#: The most code around the string a drafted reader takes, in bytes.
LIMIT = 400
#: A fact's name: what ``_customblocks.json`` files it under.
NAME = re.compile(r"^[a-z][a-z0-9_]*$")
#: How much of each place a refusal for a repeated string shows.
SHOWN = 160


class DraftRefused(ValueError):
    """The draft cannot be written: a bad name, a file in the way, an ambiguous string."""


@dataclass(frozen=True, slots=True)
class FactDraft:
    """What ``new-fact`` writes, and where."""

    declaration_path: Path
    test_path: Path
    declaration: str
    test: str
    #: The code the reader takes on the build drafted from.
    code: str


def model_name(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("_")) + "Record"


def default_category(system: str) -> str:
    """``world3`` is ``Worlds/3``; any other system its own name, capitalised."""
    found = re.fullmatch(r"world(\d+)", system)
    return f"Worlds/{found.group(1)}" if found else system.capitalize()


def code_around(root: Node, source: bytes, string: str) -> str:
    """The code a drafted reader takes for ``string``.

    Raises:
        DraftRefused: If the code holds the string other than exactly once.
    """
    found = occurrences(root, source, Literal(string))
    if not found:
        raise DraftRefused(f"the code holds no string {string!r}")
    if len(found) > 1:
        places = "\n".join(
            f"  {at + 1}. {text_of(around(one, LIMIT), source)[:SHOWN]}" for at, one in enumerate(found[:10])
        )
        raise DraftRefused(
            f"the code holds {string!r} {len(found)} times; pick a string held once. The places:\n{places}"
        )
    return text_of(around(found[0], LIMIT), source)


def test_bundle(code: str) -> str:
    """The smallest bundle holding ``code``: one function, one statement."""
    return f"function drafted(){{{code}}}"


def draft(
    root: Path, name: str, system: str, string: str, code: str, about: str, label: str,
    category: str | None = None, taken: frozenset[str] = frozenset(),
) -> FactDraft:
    """The two files, checked to be writable.

    Raises:
        DraftRefused: If the name is not a fact name or is taken, the system is
            no package of facts, a file is in the way, or the code read alone
            does not read back.
    """
    declaration_path = root / "idleonwikibot" / "facts" / system / f"{name}.py"
    test_path = root / "tests" / f"test_fact_{name}.py"
    problems = []
    if not NAME.match(name) or keyword.iskeyword(name):
        problems.append(f"{name!r} is not a fact name: lower case, digits and _")
    if name in taken:
        problems.append(f"a fact is already named {name!r}")
    if not (declaration_path.parent / "__init__.py").is_file():
        problems.append(f"facts/{system} is not a package of facts")
    problems += [f"{one} exists" for one in (declaration_path, test_path) if one.exists()]
    bundle = test_bundle(code).encode()
    read_back = code_around(parse(bundle).root_node, bundle, string) if not problems else code
    if read_back != code:
        problems.append(f"the code read alone reads back as {read_back!r}, not as on {label}")
    if problems:
        raise DraftRefused("; ".join(problems))
    return FactDraft(
        declaration_path,
        test_path,
        declaration_source(name, string, code, about, label, category or default_category(system)),
        test_source(name, system, code, label),
        code,
    )


def write(found: FactDraft) -> list[Path]:
    """Write both files; never over one that exists.

    Raises:
        DraftRefused: If a file appeared since the draft was checked.
    """
    for path in (found.declaration_path, found.test_path):
        if path.exists():
            raise DraftRefused(f"{path} exists")
    found.declaration_path.write_text(found.declaration, encoding="utf-8")
    found.test_path.write_text(found.test, encoding="utf-8")
    return [found.declaration_path, found.test_path]


def _sentence(about: str) -> str:
    text = about.strip() or "A fact read from the game's code"
    return text[0].upper() + text[1:] + ("" if text.endswith(".") else ".")


def declaration_source(name: str, string: str, code: str, about: str, label: str, category: str) -> str:
    model = model_name(name)
    shown = "\n".join(f"    {line}" for line in code.replace("\\", "\\\\").splitlines()[:12])
    return f'''"""{_sentence(about)}

Drafted by ``new-fact`` from the string {json.dumps(string, ensure_ascii=False)} on {label}. The code around it::

{shown}

TODO: name the values the game holds here, give the record one field for each,
and read each out of the code. The draft's one field is the code itself.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.facts.shapes.anchors import Literal, around, occurrences
from idleonwikibot.models.base import Model

#: The string the reader starts from.
ANCHOR = Literal({json.dumps(string, ensure_ascii=False)})
#: The most code around the string the reader takes, in bytes.
LIMIT = {LIMIT}


class {model}(Model):
    """The ``{name}`` record."""

    #: TODO: replace with the values the game holds here.
    code: str


def _read(root: Node, source: bytes) -> Record:
    """The code around the one occurrence of the anchor."""
    found = occurrences(root, source, ANCHOR)
    if len(found) != 1:
        raise FactNotFound(f"{{len(found)}} occurrences of {{ANCHOR.value!r}}; the reader wants exactly one")
    return {{"code": text_of(around(found[0], LIMIT), source)}}


{name.upper()} = Fact(
    name="{name}",
    at=WHOLE_FILE,
    about={json.dumps(about.strip() or name, ensure_ascii=False)},
    read=_read,
    gives={model},
    publish=OneRow("{name}", category="{category}"),
)
'''


def test_source(name: str, system: str, code: str, label: str) -> str:
    return f'''"""The ``{name}`` fact reads the code it was drafted from."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.{system}.{name} import {name.upper()}

#: The code the fact read on {label}, as the bundle writes it.
SOURCE = {json.dumps(test_bundle(code), ensure_ascii=False)}


def test_{name}_reads_the_code_it_was_drafted_from() -> None:
    raw = SOURCE.encode()
    records, refused = read_facts(parse(raw), raw, ({name.upper()},))
    assert refused == {{}}
    assert records["{name}"] == {{"code": {json.dumps(code, ensure_ascii=False)}}}
'''


__all__ = [
    "LIMIT",
    "DraftRefused",
    "FactDraft",
    "code_around",
    "declaration_source",
    "default_category",
    "draft",
    "model_name",
    "test_bundle",
    "test_source",
    "write",
]
