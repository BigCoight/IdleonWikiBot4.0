"""``Module:Guilds/data.json``: the guild bonuses.

- **Bonuses** (`GuildBonusListingRepo`): each bonus in the game's order, with its text,
  its growth (the game's function and two coefficients), highest level, the
  bonus and level it needs first (by name), and its GP cost and increase.
  ``curve`` is its ``{`` as a curve of the level; where the guild screen
  (`GuildBonusScreenRepo`) writes more, ``inverseCurve`` is its ``}`` (a number
  less the value), ``membersCurve`` its ``]`` (the level plus a number), and
  ``screenText`` the text with the screen's second line joined to it, as one text.
- **Tasks** (`GuildTaskListingRepo`): each task's name, objective and the guild points
  it pays, in the game's order. **A weekly task pays 30 GP, a daily one 10**:
  that is how the game's list tells them apart, and ``kind`` says which. The
  list's ``Filler`` rows are no task and are left out.
- **Giftbox** (`GuildGiftboxListingRepo`): each outcome of opening a Guild Giftbox, in
  the code's order: the item, its type, how many (one figure, or a range), and
  its chance.

The bonuses' summary, the tasks and the Giftbox are declared tables; each
bonus's calculator box stays drawn by ``Module:Guilds``, which reads
``bonuses``, published beside the declared tables.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.curves import (
    PerLevel,
    inverse_curve,
    members_curve,
    scaling_curve,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import screen_text
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.repos.account.guild_bonuses import index as guild


class BonusShown(d.Shown[guild.GuildBonusListing]):
    """A bonus's growth as the game holds it (``form`` and its two coefficients, as a bubble's are published), its
    fills as curves of the level (``{`` its value, ``}`` the screen's number less it, ``]`` the members it allows),
    its text joined to the screen's second line where it cuts it, and the effect the screen shows."""

    x1: Numeric | None = None
    x2: Numeric | None = None
    form: str = ""
    curve: PerLevel | None = None
    inverse_curve: PerLevel | None = None
    members_curve: PerLevel | None = None
    screen_text: str | None = None
    effect_text: str

    @classmethod
    def of(cls, one: guild.GuildBonusListing, source: Source, **given: object) -> BonusShown:
        joined = screen_text(one.text, one.continued)
        return super().of(one, source, x1=one.scaling.x1, x2=one.scaling.x2, form=one.scaling.func,
                          curve=scaling_curve(one.scaling),
                          inverse_curve=inverse_curve(one.scaling, one.inverse_of),
                          members_curve=members_curve(one.members_from), screen_text=joined,
                          effect_text=joined or one.text)


#: The listing's fields only the screen's curves and text read.
SCREEN = ("scaling", "continued", "inverse_of", "members_from")


class Guilds(d.Subject):
    """The guild bonuses, tasks and Giftbox."""

    place = d.Place("Guild Bonuses")

    # Every guild bonus in the game's order. The effect is the text the screen
    # shows, its second line joined where it cuts the first; { is the bonus, }
    # the number the screen takes it from, ] the members it allows, each by level.
    summary = d.Table(
        guild.GuildBonusListingRepo, key="name", row=BonusShown, files={"icon_file": "{name}.png"},
        hidden=("text", "x1", "x2", "form", "needs_level", "gp_base_cost", "gp_increase", "screen_text", *SCREEN),
        names={"required_level": "needs_level", "max_level": "max_level", "effect_text": "effect_text",
               "inverse_curve": "inverse_curve", "members_curve": "members_curve"}, written=("curve", "inverse_curve", "members_curve", "required_level"))
    # A kind's tasks (kind=daily or weekly): the guild points each pays, and the
    # wiki's notes and rotation.
    tasks = d.Table(guild.GuildTaskListingRepo, key="name", filters=("kind",),
                    names={"quantity": "objective", "guild_points": "gp"})
    # What a Guild Giftbox rolls, in the code's order.
    giftbox = d.Table(guild.GuildGiftboxListingRepo, key="position", written=("low", "high", "type"),
                      names={"quantity_kind": "quantity_kind"})
    bonuses = d.Table(
        guild.GuildBonusListingRepo, key="name", row=BonusShown, notes=False, hidden=("required_level", "effect_text", *SCREEN),
        names={"gp_base_cost": "baseCost", "gp_increase": "costIncrease"})
