"""One task, as the task board describes it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric, Numeric


class TaskDescription(Model):
    """A task's name, its text and the thresholds it steps through.

    The row is fifteen columns: five described ones and then a run of numbers
    whose length is whatever is left. **One row of the 116 is fourteen wide** --
    `Achievement_Hunter`, in the first group -- because it is missing the third
    column that every other row carries. **Detected by width**, which says it
    directly where testing whether column 2 is numeric says it by proxy, and the
    repository reports it rather than shifting the row's remaining values one
    place to the left.
    """

    name: DisplayText = at(0)
    description: DisplayText = at(1)
    #: The word or phrase each tier names, `|`-separated and indexed by tier:
    #: the game fills the description's `}` with it (``broken_homes`` on
    #: Faceless Deathmachine's first tier), and matches a kill against it on a
    #: monster task (``TaskDescriptions[0][3][2].split("|")[tier]``).
    #: `Blank420q` where the task names nothing per tier.
    tier_words: DisplayText = at(2)
    #: The unlock points the first tier gives. Tier *k* (from 0) of a task in
    #: world *w* gives ``floor(first_tier_points + (w + 1) * k)``: the task
    #: board adds that to `Tasks[4][0]` when a tier is claimed.
    first_tier_points: Numeric = at(3)
    #: A second line of text, itself `|`-packed.
    second_line: DisplayText = at(4)
    #: The thresholds the task steps through, in order. A task with fewer steps
    #: than the row has room for pads the tail with the game's blank `_`, which
    #: becomes `None` -- a threshold that is not there, rather than one of zero.
    thresholds: list[MaybeNumeric] = []

    #: Which of the six groups the row sits in.
    group: Count = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
