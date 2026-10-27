"""Every asset family of eight files or more, with a verdict on each.

A family is a set of pictures named ``<prefix><number>``, which is the game
rendering some table. Naming them means saying which table -- and the rules for
when that may be said are settled and are not loosened here:

- **A family enters a round only if the bundle builds its filename by name.**
  Padding a round with size matches would fill it with coincidences.
- **A size match is not evidence.** 127 families match some repository's row
  count exactly and nearly all of it means nothing, so a family whose only
  candidate is the same size as it is ``unreachable``, with ``size`` recorded in
  ``tried`` so the next round does not offer it again.
- **A family every file of which another route already names is not proposed.**
  The filename *is* an item's internal name there, so the game has already
  answered; a binding could only restate it or override it with something worse.

The one route that can name a family is the game reading a table's own section
where it builds the filename. That is the game's own answer, and where the file
count and the row count are equal it wants a sanity check rather than a
judgement. **Where they are not equal it keeps its question**: `ChestB` is ten
files for a six-row table and was being offered in the same words as `Sushi`'s
63 for 63.
"""

from __future__ import annotations

from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
)
from idleonwikibot.core.tools.assets.asset_families import Family
from idleonwikibot.repos._core.overrides import FamilyBinding, asset_families

SUBJECT = "asset family"


def _sites_route(family: Family) -> Route | None:
    """The bundle building this family's filenames somewhere it named.

    This is what admits a family to a round at all, and on its own it says
    *where to look* rather than *which table*. A family with sites and no
    candidate section is a real question with nothing to accept yet.
    """
    if not family.sites:
        return None
    listed = ", ".join(f"`{name}`" for name, _ in family.sites.most_common(3))
    reads = ", ".join(f"`{name}`" for name, _ in family.reads.most_common(3))
    return Route(
        origin="sites",
        strength=Strength.WEAK,
        name=None,
        evidence=f"the bundle builds this filename in {listed}"
        + (f", reading {reads} nearby" if reads else ""),
    )


def _section_route(family: Family) -> Route | None:
    """The game reading a table where it builds this family's filenames."""
    if not family.by_section:
        return None
    repo = family.by_section[0]
    rows = family.by_section_rows.get(repo)
    exact = rows == family.members
    settled = (
        "one file for each of its rows"
        if exact
        else f"{family.members} files against {rows} rows, so the fit is a question"
    )
    sites = ", ".join(f"`{name}`" for name, _ in family.sites.most_common(2))
    where = f" in {sites}" if sites else ""
    return Route(
        origin="filename",
        strength=Strength.STRONG if exact else Strength.WEAK,
        name=repo if exact else None,
        evidence=f"the game reads `{repo}`'s section where it builds this "
        f"filename{where}; {settled}",
    )


def _bound_row(prefix: str, family: Family, binding: FamilyBinding) -> Row:
    """A family somebody has already answered for.

    A rejected binding keeps the repository that was turned down, and is why
    the next round does not offer the same one again.

    A binding a *route* proposed keeps the score that route derived. Reading it
    back off the file rather than scoring it 0.0 is what stops a proposal
    losing its band the moment it is written down, which would send it to the
    bottom of a queue ordered by how unsure it is.
    """
    return Row(
        subject=SUBJECT,
        key=prefix,
        name=binding.repo,
        verdict=Verdict(binding.verdict),
        confidence=1.0 if binding.is_confirmed else binding.confidence,
        source="hand",
        impact=family.members,
    )


def _already_named_row(prefix: str, family: Family, files: int) -> Row:
    """A family every file of which another route names, so it is not a question."""
    return Row(
        subject=SUBJECT,
        key=prefix,
        name=None,
        verdict=Verdict.UNREACHABLE,
        confidence=0.0,
        source="",
        tried=("already-named",),
        impact=family.members,
        note=f"every one of its {files} files is named "
        "by another route, so a binding has nothing to add",
    )


def _judged_row(prefix: str, family: Family) -> Row:
    """A family nobody has answered for, judged on filename and call site."""
    route = _section_route(family)
    sites = _sites_route(family)
    routes = [one for one in (route, sites) if one]
    tried = ["filename"] if route is None else []
    # Recorded so the next round can see that a size match was looked at and
    # refused, rather than offering the same coincidence again.
    if family.same_size and not route:
        tried.append("size")
    judged = judge(routes)
    return Row(
        subject=SUBJECT,
        key=prefix,
        name=judged.name,
        verdict=judged.verdict,
        confidence=judged.confidence,
        source=judged.source,
        routes=tuple(routes),
        tried=tuple(tried) if judged.verdict is Verdict.UNREACHABLE else (),
        impact=family.members,
    )


def collect(found: dict[str, Family], already: dict[str, int]) -> list[Row]:
    """Every gathered family, judged.

    Args:
        found: What `asset_families.families` gathered, after `find_sites` and
            `match_repositories` have run over it.
        already: Prefixes every file of which another route names, from
            `asset_families.already_named`. These are not questions.
    """
    bound = asset_families()
    rows: list[Row] = []
    for prefix, family in sorted(found.items()):
        binding = bound.get(prefix)
        if binding is not None:
            rows.append(_bound_row(prefix, family, binding))
        elif prefix in already:
            rows.append(_already_named_row(prefix, family, already[prefix]))
        else:
            rows.append(_judged_row(prefix, family))
    return rows
