"""Every view at Bonus Index and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.views.plumbing.bonus_index.bonus_display import StatGroup as StatGroup
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    StatListed as StatListed,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    StatListing as StatListing,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_display import StatPlace as StatPlace
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing as BonusListing,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListingRow as BonusListingRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusName as BonusName
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows as BonusRows
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusVials as BonusVials
from idleonwikibot.views.plumbing.bonus_index.bonus_names import (
    VialPictures as VialPictures,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import (
    VialPicturesRow as VialPicturesRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_notes import BonusNote as BonusNote
from idleonwikibot.views.plumbing.bonus_index.bonus_notes import BonusNotes as BonusNotes
from idleonwikibot.views.plumbing.bonus_index.bonus_notes import LastOnly as LastOnly
from idleonwikibot.views.plumbing.bonus_index.bonus_wordings import (
    BonusWording as BonusWording,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_wordings import (
    BonusWordings as BonusWordings,
)
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import (
    CappedBonuses as CappedBonuses,
)
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import (
    CappedEntries as CappedEntries,
)
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import (
    CappedListing as CappedListing,
)
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import (
    CappedNames as CappedNames,
)
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import HeldCaps as HeldCaps
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import (
    HeldCapsOfRow as HeldCapsOfRow,
)
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import HiddenCap as HiddenCap
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import HiddenCaps as HiddenCaps
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import RowCaps as RowCaps
from idleonwikibot.views.plumbing.bonus_index.stat_feeds import StatFed as StatFed
from idleonwikibot.views.plumbing.bonus_index.stat_feeds import StatFeed as StatFeed
from idleonwikibot.views.plumbing.bonus_index.stat_feeds import StatFeeds as StatFeeds
