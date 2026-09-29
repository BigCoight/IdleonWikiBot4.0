"""What improves this stat, keyed by the bonus a player would search for."""

from __future__ import annotations

from idleonwikibot.core.bonuses.match import grants
from idleonwikibot.core.bonuses.statements import gather
from idleonwikibot.models.misc.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import bonus_topics


class StatBonusRepo(Repository[StatBonus]):
    """Every row of every repository that grants a named bonus.

    **This declares no dependencies and sweeps the loader instead**, which is
    the one place in `repos/` that does. The reason is the archive: a hundred
    and three repositories state an effect, and a build from before half of them
    existed has no section for them. A declared dependency is built
    unconditionally and would raise on the first old capture; the sweep asks
    `sections_present` and skips, which is what every other whole-export reader
    in this project does.

    **Only pairings the routes reached strongly are published.** A word match is
    a proposal, and so is a phrase found inside a field that holds more than
    bonuses; a proposal in the export is a proposal that binds. They are printed
    in `reports/bonuses.md` and go no further.

    A bonus with no grants is still published. An empty page says the vocabulary
    claims something the export does not have, which is a finding about this
    project rather than about the game, and dropping it would hide it.
    """

    category = "Misc"

    def build(self) -> None:
        topics = bonus_topics()
        found: dict[str, list[StatBonusGrant]] = {topic.id: [] for topic in topics}
        sweep = gather(self.version)
        if sweep.unclassified:
            self.version.problem(
                f"{len(sweep.unclassified)} repository field(s) carry text that "
                f"`overrides/names/bonus_fields.toml` does not classify, so they "
                f"were not read: "
                + ", ".join(f"{repo}.{path}" for repo, path in sorted(sweep.unclassified))
            )
        for grant in grants(sweep.statements, topics):
            if not grant.binds:
                continue
            found[grant.topic].append(
                StatBonusGrant(
                    repository=grant.repository,
                    key=grant.key,
                    name=grant.name,
                    path=grant.path,
                    text=grant.text,
                    route=grant.route,
                    confidence=grant.confidence,
                )
            )
        for topic in topics:
            self.add(
                topic.id,
                StatBonus(
                    id=topic.id,
                    name=topic.name,
                    group=topic.group,
                    keys=list(topic.keys),
                    grants=found[topic.id],
                ),
            )
