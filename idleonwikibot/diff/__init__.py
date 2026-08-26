"""The four patch-day comparisons, gathered behind one shared shape.

Sections, assets, logic and data each answer a different question about what a
patch changed, and each lived in a different package -- ``extract/diff.py``,
``extract/asset_diff.py``, ``logic/diff.py``, ``export/diff.py`` -- with nothing
declaring that they already share one. All four expose the same two things:
``old_version``/``new_version``, ``needs_attention``, and a ``render()`` that
opens with ``"<Label>: {old} -> {new}"``. :class:`Comparison` states that shape.

The four ``render()`` methods keep their own extra, defaulted parameters --
``AssetDiff.render(limit=40)``, ``LogicDiff.render(limit=30, context=2, ...)``
and so on. Nothing here strips those away: ``cli/diff.py``'s standalone
``sections-diff``/``assets-diff``/``logic-diff``/``data-diff`` commands
genuinely need per-invocation control (an operator typing ``--limit 100``), and
``store/report.py``'s changelog wants a different cut-off for a table of 4,700
rows than for a list of 30 rules. Moving those into the constructors would only
relocate the same parameter, not remove it, while coupling *what changed* to
*how much to print*. So :class:`Comparison` asks only for what every caller
already gets for free -- calling ``render()`` with no arguments produces a
complete report using that comparison's own sensible default -- which is what
:class:`CombinedReport` relies on.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class Comparison(Protocol):
    """What all four comparisons already share, made explicit.

    A structural protocol, not a base class: the four dataclasses --
    ``SectionDiff``, ``AssetDiff``, ``LogicDiff``, ``ExportDiff`` -- satisfy it
    as they stand, with no inheritance and no change to any of their fields.
    """

    old_version: str
    new_version: str

    @property
    def needs_attention(self) -> bool: ...

    def render(self) -> str: ...


@dataclass
class CombinedReport:
    """All four comparisons, run and rendered through one loop.

    Deliberately smaller than ``store.report.Changelog``: it does not know
    about the archive, a missing artefact, or a markdown page -- those are what
    makes a changelog a changelog, and stay there. This is the plain version,
    for a caller that already has some built comparisons in hand and wants
    them rendered uniformly.
    """

    comparisons: list[Comparison] = field(default_factory=list)

    @property
    def needs_attention(self) -> bool:
        return any(comparison.needs_attention for comparison in self.comparisons)

    def render(self) -> str:
        return "\n\n".join(comparison.render() for comparison in self.comparisons)
