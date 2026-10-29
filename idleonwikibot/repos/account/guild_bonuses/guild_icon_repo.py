"""Guild emblems."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.account.guild_bonuses.guild_icon import GuildIcon
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: ``["Time_Candy", "0", "5", "Blue", "Red", ...]`` -- shape, then the first and
#: last icon number it covers, then one colour name per icon in that range.
SHAPE = section_column(0)
FIRST = section_column(1)
LAST = section_column(2)
COLOURS = section_column(3)


class GuildIconRepo(Repository[GuildIcon]):
    """Guild emblems, one row per picture rather than one per shape."""

    rows = Section(Texts, "GuildIcons")
    place = Place("Guild Bonuses", plumbing=True)

    def build(self) -> None:
        for group, entry in self.rows.items():
            row = entry.values
            try:
                first, last = int(row[FIRST]), int(row[LAST])
            except (ValueError, IndexError) as error:
                self.version.problem(f"GuildIcons row {group}: {error}")
                continue
            colours = row[COLOURS:]
            span = last - first + 1
            if span != len(colours):
                self.version.problem(
                    f"GuildIcons row {group} ({row[SHAPE]}) covers icons "
                    f"{first}..{last} but names {len(colours)} colours."
                )
            for offset, colour in enumerate(colours):
                icon = GuildIcon(
                    shape=row[SHAPE], colour=colour, index=first + offset
                )
                self.add(str(icon.index), icon)
