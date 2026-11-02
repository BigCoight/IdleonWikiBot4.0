"""``new-repo --rule``: write a declared repository, a game rule on each row of another, and its test.

A repository that runs a rule is a declaration (:mod:`repos._core.declared`): the rule, and the
repository whose rows it runs on. The rest is the fact's: the arguments a row's key gives, the save
slot a step sets, the page input a price is written in. This writes that declaration where the source
repository's module lives, with a test that the rule runs on every row of the newest build.

**Nothing is overwritten**, and a rule or source that does not resolve stops the run, naming it.
"""

from __future__ import annotations

import argparse
import importlib
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.extract.rule_expressions import RulesRead
from idleonwikibot.core.text import snake
from idleonwikibot.paths import REPO_ROOT
from idleonwikibot.repos._core.base import Repository


class Unresolved(ValueError):
    """A ``--rule`` or ``--over`` that names nothing the package declares."""


@dataclass(frozen=True)
class Declared:
    """One declared repository to write."""

    #: The repository's class name, without ``Repo``.
    name: str
    fact_module: str
    fact: str
    rule: str
    over_module: str
    over: str
    #: The source's place, as its declaration writes it.
    place: str
    stepped: bool
    #: The page input a price is written in, where the fact declares one.
    input: str | None

    @property
    def module(self) -> str:
        return f"{self.over_module.rpartition('.')[0]}.{snake(self.name)}_repo"

    @property
    def path(self) -> Path:
        return REPO_ROOT / Path(*self.module.split(".")).with_suffix(".py")

    @property
    def test_path(self) -> Path:
        return REPO_ROOT / "tests" / f"test_{snake(self.name)}_repo.py"


def _module(spec: str, what: str) -> tuple[ModuleType, str]:
    """The module ``<module>:<name>`` names, and the name."""
    module, _, name = spec.partition(":")
    if not name:
        raise Unresolved(f"{what} {spec!r} is not <module>:<name>")
    try:
        return importlib.import_module(module), name
    except ImportError as error:
        raise Unresolved(f"{what} {spec!r}: {error}") from error


def resolved(args: argparse.Namespace) -> Declared:
    """The declaration ``--rule``, ``--over`` and ``--stepped`` name, each checked against the package.

    Raises:
        Unresolved: The fact, its branch or the source repository is not what the arguments say.
    """
    fact_spec, _, rule = str(args.rule).rpartition(".")
    held, fact_name = _module(fact_spec, "--rule")
    fact = vars(held).get(fact_name)
    if not isinstance(fact, Fact) or not isinstance(fact.read, RulesRead) or rule not in fact.read.keys:
        raise Unresolved(f"--rule {args.rule!r}: no rules fact holds a branch {rule!r} there")
    source, over_name = _module(str(args.over), "--over")
    over = vars(source).get(over_name)
    if not isinstance(over, type) or not issubclass(over, Repository) or over.place is None:
        raise Unresolved(f"--over {args.over!r} is no repository with a place")
    inputs = {name for at, name, _term in fact.read.page_inputs if at == rule}
    place = over.place
    written = ", ".join(f'"{one}"' for one in (place.system, place.subsystem) if one)
    return Declared(name=args.name, fact_module=held.__name__, fact=fact_name, rule=rule,
                    over_module=source.__name__, over=over.__name__, place=f"Place({written})",
                    stepped=bool(args.stepped), input=next(iter(sorted(inputs)), None))


def repository_source(declared: Declared) -> str:
    """The declared repository's module."""
    kind, mode = ("SteppedRepo", "STEPPED") if declared.stepped else ("PricedRepo", "PRICED")
    extra = f', input="{declared.input}"' if declared.input not in (None, "L") and not declared.stepped else ""
    return f'''"""{declared.rule}, on each row of `{declared.over}`."""

from __future__ import annotations

from {declared.fact_module} import {declared.fact}
from idleonwikibot.repos._core.declared import {kind}
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from {declared.over_module} import {declared.over}


class {declared.name}Repo({kind}):
    """TODO: what the rule gives each row, in the game's words."""

    place = {declared.place}
    declared = Rule({declared.fact}, "{declared.rule}", over={declared.over}{extra}, mode=Mode.{mode})
'''


def test_source(declared: Declared) -> str:
    """The declared repository's test: the rule runs on every row of the newest build."""
    return f'''"""{declared.name}Repo runs {declared.rule} on every row of `{declared.over}`."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from {declared.module} import {declared.name}Repo
from {declared.over_module} import {declared.over}


def test_every_row_runs_its_rule(newest: Callable[[], Version]) -> None:
    version = newest()
    built = Loader(version).get({declared.name}Repo)
    assert len(built.as_list) == len(Loader(version).get({declared.over}).as_list)
    assert not [one for found in version.problems_by_repository().values() for one in found
                if one.startswith("{declared.name}Repo")]
'''


def write(declared: Declared) -> list[Path]:
    """Write the repository and its test.

    Raises:
        FileExistsError: Naming a file that is already there.
    """
    files = ((declared.path, repository_source(declared)), (declared.test_path, test_source(declared)))
    for path, _text in files:
        if path.exists():
            raise FileExistsError(f"{path.relative_to(REPO_ROOT)} is already there")
    for path, text in files:
        path.write_text(text, encoding="utf-8")
    return [path for path, _text in files]
