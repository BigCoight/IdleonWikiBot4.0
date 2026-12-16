"""Every repository at Events and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.events.birthday_card_drop import (
    BirthdayCardDrop as BirthdayCardDrop,
)
from idleonwikibot.models.events.birthday_gift_drop import (
    BirthdayGiftDrop as BirthdayGiftDrop,
)
from idleonwikibot.models.events.crossover_reward import (
    CrossoverReward as CrossoverReward,
)
from idleonwikibot.models.events.daily_dig_kind import DailyDigKind as DailyDigKind
from idleonwikibot.models.events.event_box_drop import EventBoxDrop as EventBoxDrop
from idleonwikibot.models.events.event_box_outcome import (
    EventBoxOutcome as EventBoxOutcome,
)
from idleonwikibot.models.events.event_box_table import EventBoxTable as EventBoxTable
from idleonwikibot.models.events.event_minigame_prize import (
    EventMinigamePrize as EventMinigamePrize,
)
from idleonwikibot.models.events.event_pet_era import EventPetEra as EventPetEra
from idleonwikibot.models.events.event_shop_history import (
    EventShopHistory as EventShopHistory,
)
from idleonwikibot.models.events.event_shop_lineup_slot import (
    EventShopLineupSlot as EventShopLineupSlot,
)
from idleonwikibot.models.events.running_event import RunningEvent as RunningEvent
from idleonwikibot.repos.events.birthday_card_repo import (
    BirthdayCardRepo as BirthdayCardRepo,
)
from idleonwikibot.repos.events.birthday_gift_drop_facts import (
    BirthdayGiftDropFacts as BirthdayGiftDropFacts,
)
from idleonwikibot.repos.events.crossover_reward_facts import (
    CrossoverRewardFacts as CrossoverRewardFacts,
)
from idleonwikibot.repos.events.daily_dig_facts import DailyDigFacts as DailyDigFacts
from idleonwikibot.repos.events.event_box_drop_repo import (
    EventBoxDropRepo as EventBoxDropRepo,
)
from idleonwikibot.repos.events.event_box_facts import EventBoxFacts as EventBoxFacts
from idleonwikibot.repos.events.event_box_idle_table_repo import (
    EventBoxIdleTableRepo as EventBoxIdleTableRepo,
)
from idleonwikibot.repos.events.event_box_table_repo import (
    EventBoxTableRepo as EventBoxTableRepo,
)
from idleonwikibot.repos.events.event_minigame_prize_facts import (
    EventMinigamePrizeFacts as EventMinigamePrizeFacts,
)
from idleonwikibot.repos.events.event_pet_history_repo import (
    EventPetHistoryRepo as EventPetHistoryRepo,
)
from idleonwikibot.repos.events.event_shop_history_repo import (
    EventShopHistoryRepo as EventShopHistoryRepo,
)
from idleonwikibot.repos.events.event_shop_lineup_repo import (
    EventShopLineupRepo as EventShopLineupRepo,
)
from idleonwikibot.repos.events.running_event_facts import (
    RunningEventFacts as RunningEventFacts,
)
