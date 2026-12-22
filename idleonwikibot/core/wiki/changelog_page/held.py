"""The changes a page holds back: a broken read or an unread fact, kept off the page and listed."""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Mapping

from idleonwikibot.core.export.parts import UNBUILT
from idleonwikibot.core.logic.run_rule import REFUSED
from idleonwikibot.core.wiki.changelog_page.marking import published_in
from idleonwikibot.repos._core.combined_captures import holding_repositories

#: A problem that means the repository's rows are not the game's: a code fact
#: the extract stage could not read, a rule reading a value nothing binds, or
#: any refused read a repository reported for a row.
BROKEN = re.compile(rf"is not in _customblocks|is not bound|{REFUSED}|{UNBUILT}")


#: A code fact a build could not read, named in a repository's problem.
UNREAD_FACT = re.compile(r"(\w+) is not in _customblocks")


def held(
    names: Iterable[str],
    old_problems: Mapping[str, Iterable[str]],
    new_problems: Mapping[str, Iterable[str]],
    old_rows: Mapping[str, int],
    new_rows: Mapping[str, int],
    old_label: str,
    new_label: str,
    old_lacks: Callable[[str], bool] = lambda fact: False,
) -> dict[str, str]:
    """Gameplay repositories whose changes are not the game's, each with its reason.

    **A problem on the older build counts only where that build had rows.** A
    system the newer build brings reads code the older one lacks, so its facts
    fail there by nature, and every row it has is news (the Luminous Menagerie
    on 1.23, whose rules 1.22 does not hold).

    **A code fact the older build's code does not hold is new code, not a
    failure** (``old_lacks``: none of the fact's anchors is in that build): the
    repository is compared as each build reads it, and the fields the fact gives
    show as new. A fact whose anchor is there and that still did not read is a
    read failure and holds the repository.

    **A combined repository answers for its sources.** Its row holds every
    source's fields, so a source's problem on a side is the combined
    repository's too: Clamworks Upgrade joins Clamworks Fill, and a fill that
    did not read on 1.22 is not a field the game added on 1.23.

    Args:
        names: The repositories the comparison touched; only gameplay ones are asked about.
        old_problems: Each repository's problems on the older build.
        new_problems: The same on the newer.
        old_rows: Each repository's row count on the older build.
        new_rows: The same on the newer.
        old_lacks: Whether the older build's code holds none of a fact's anchors, by fact name.
    """
    joined = {repo.__name__: [one.__name__ for one in repo.sources()] for repo in holding_repositories()}
    found: dict[str, str] = {}
    for name in sorted(set(names) & published_in({**old_rows, **new_rows})):
        if not new_rows.get(name):
            found[name] = f"builds no rows on {new_label}"
            continue
        sides = [(new_label, new_problems)]
        # A table the older build could not build at all has no rows there, and
        # is still not new: it is held, never drawn as arriving.
        if old_rows.get(name) or any(
            UNBUILT in one for repo in (name, *joined.get(name, ())) for one in old_problems.get(repo, ())
        ):
            sides.insert(0, (old_label, old_problems))
        for label, problems in sides:
            own = [*problems.get(name, ()), *(one for source in joined.get(name, ()) for one in problems.get(source, ()))]
            broken = [
                one for one in own
                if BROKEN.search(one)
                and not (label == old_label and (fact := UNREAD_FACT.search(one)) and old_lacks(fact.group(1)))
            ]
            if broken:
                found[name] = f"{label}: {broken[0]}"
                break
    return found
