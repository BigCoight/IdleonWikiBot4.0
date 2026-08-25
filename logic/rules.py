"""The saved-rules artefact: ``_rules.json``, and reading it back.

Deciphering needs the bundle, and old bundles cannot be fetched again -- so
``logic --markdown`` (:func:`logic.markdown.write_all`) writes ``_rules.json``
beside the pages, once per version, and everything downstream reads that file
rather than the bundle: the logic diff (:mod:`diff.logic`) and the archive
(``store/capture.py``).

Split out of ``logic/diff.py`` while gathering the four comparisons into
``diff/`` (Task 03). The brief that moved guessed these were archive concerns
that might belong in ``store/`` instead; measured, they are not -- ``store/``
only ever wants the ``RULES_FILE`` name for a path and the comparison itself
(``diff_rules``), while ``logic/markdown.py`` calls :func:`rules_of` and
:func:`write_rules` as part of writing the pipeline's own output. Putting them
in ``diff/`` would have made ``logic/`` reach into the comparison package for
its own artefact -- backwards from every other dependency in the codebase, and
the opposite of what moving code into its own package is for.
"""

from __future__ import annotations

import json
from pathlib import Path

from logic.report import Decipherer

#: Written beside the markdown pages, and the only thing the diff needs.
RULES_FILE = "_rules.json"


def rules_of(decipherer: Decipherer) -> dict[str, str]:
    """Every rule in one bundle, as ``function.rule -> rewritten body``."""
    rules: dict[str, str] = {}
    for name, _count in decipherer.names():
        for rule in decipherer.decipher_all(name):
            rules[f"{name}.{rule.key}"] = rule.formula
    return rules


def write_rules(rules: dict[str, str], destination: Path) -> Path:
    """Save a version's rules so it can be compared after its bundle is gone."""
    path = destination / RULES_FILE
    path.write_text(
        json.dumps(rules, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8"
    )
    return path


def load_rules(version: str, exported_root: Path) -> dict[str, str]:
    """Read one version's saved rules.

    Raises:
        FileNotFoundError: If that version's logic was never written out. The
            bundle is the only other source and old ones cannot be re-fetched,
            so this says how to produce it rather than guessing.
    """
    path = exported_root / version / "logic" / RULES_FILE
    if not path.is_file():
        raise FileNotFoundError(
            f"No saved logic for version {version}: {path}\n"
            f"Write it while that version's bundle is to hand:\n"
            f"    python -m cli logic --version {version} --markdown"
        )
    rules: dict[str, str] = json.loads(path.read_text(encoding="utf-8"))
    return rules
