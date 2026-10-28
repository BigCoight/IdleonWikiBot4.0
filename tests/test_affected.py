"""``check`` runs the tests a change reaches: those that import a changed module, read from their own imports."""

from __future__ import annotations

from idleonwikibot.core.tools.checks import affected


def test_a_package_file_is_its_module() -> None:
    assert affected.module_of("idleonwikibot/core/wiki/blocks.py") == "idleonwikibot.core.wiki.blocks"
    assert affected.module_of("idleonwikibot/core/wiki/__init__.py") == "idleonwikibot.core.wiki"
    assert affected.module_of("tests/test_affected.py") is None


def test_a_from_import_names_its_modules_and_a_local_import_counts() -> None:
    source = "from idleonwikibot.core.wiki import blocks\n\ndef test_x():\n    import idleonwikibot.core.wiki.row\n"
    assert {"idleonwikibot.core.wiki.blocks", "idleonwikibot.core.wiki.row"} <= affected.imported(source)


def test_a_change_reaches_the_tests_importing_it_and_itself() -> None:
    reached = affected.tests_reaching(["idleonwikibot/core/tools/checks/affected.py", "tests/test_typed_rows.py"])
    assert "tests/test_affected.py" in reached and "tests/test_typed_rows.py" in reached
    assert "tests/test_rule_environment.py" not in reached
