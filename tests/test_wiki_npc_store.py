"""The NPC, quest and dialogue rows reach their Cargo tables whole.

Each row crosses three hand-written lists: the keys the subject module writes, the
`|param=` mapping in the store module, and the parameters the store template
reads and the columns it declares. A key missing from any one of them is a
column that stores nothing, with no error anywhere.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"
SUBJECTS = ROOT / "idleonwikibot" / "core" / "wiki" / "subjects"

#: Builder, the subject file holding it, the module that stores its rows, and
#: the template it calls.
TABLES = [
    ("npc_rows", "npc.py", "Module_NPC.lua", "Template_NPCStore.wiki"),
    ("quest_rows", "quest.py", "Module_Quest.lua", "Template_QuestStore.wiki"),
    ("dialogue_rows", "npc_dialogue.py", "Module_NPCDialogue.lua", "Template_DialogueStore.wiki"),
]


def row_keys(builder: str, subject: str) -> set[str]:
    """The string keys of the dict literals a builder appends as rows."""
    tree = ast.parse((SUBJECTS / subject).read_text(encoding="utf-8"))
    function = next(
        node for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == builder
    )
    keys: set[str] = set()
    for node in ast.walk(function):
        if isinstance(node, ast.Dict) and len(node.keys) > 3:
            keys |= {k.value for k in node.keys if isinstance(k, ast.Constant)}
    return keys


def module_mapping(module: str) -> dict[str, str]:
    """Template parameter to row key, from `'|param=', value(one.key)` in a call
    built as text, or `param = value(one.key)` in an `expandTemplate` call."""
    text = (WIKI / module).read_text(encoding="utf-8")
    return dict(re.findall(r"'\|(\w+)=',\s*value\(one\.(\w+)\)", text)
                + re.findall(r"^\s*(\w+)\s*=\s*value\(one\.(\w+)\)", text, re.M))


def store(template: str) -> tuple[set[str], set[str], set[str]]:
    """Parameters the store reads, columns it stores, and columns it declares."""
    text = (WIKI / template).read_text(encoding="utf-8")
    declare = re.search(r"#cargo_declare:_table=\w+(.*?)\}\}", text, re.S)
    body = text[text.index("<includeonly>"):]
    return (
        set(re.findall(r"\{\{\{(\w+)\|", body)),
        set(re.findall(r"\|\s*(\w+)\s*=\s*\{\{\{", body)),
        set(re.findall(r"\|\s*(\w+)\s*=", declare.group(1))) if declare else set(),
    )


@pytest.mark.parametrize(("builder", "subject", "module", "template"), TABLES)
def test_every_row_key_is_passed_to_the_store(
    builder: str, subject: str, module: str, template: str
) -> None:
    keys = row_keys(builder, subject)
    assert keys, f"no row keys found in {builder}"
    passed = set(module_mapping(module).values())
    assert keys - passed == set(), f"{module} does not pass {sorted(keys - passed)}"
    assert passed - keys == set(), f"{module} passes keys {builder} does not write"


@pytest.mark.parametrize(("builder", "subject", "module", "template"), TABLES)
def test_every_parameter_passed_is_stored(
    builder: str, subject: str, module: str, template: str
) -> None:
    params = set(module_mapping(module))
    read, stored, declared = store(template)
    assert params - read == set(), f"{template} ignores {sorted(params - read)}"
    assert read - params == set(), f"nothing passes {template} {sorted(read - params)}"
    assert declared - stored == set(), f"{template} declares but never stores {sorted(declared - stored)}"
