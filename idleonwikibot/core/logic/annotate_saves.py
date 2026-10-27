"""Names on a rule's save reads: each slot and each span named from the save-index table, a proposal marked as one and counted apart."""

from __future__ import annotations

import re

from idleonwikibot.repos._core.overrides import (
    PROPOSED,
    SaveIndex,
    save_indexes,
    save_spans,
)

#: A read of the player's save at one or more literal slots, however deep. The
#: chain stops at the first bracket holding anything but a number, so
#: ``save.Holes[11][floor(t)]`` still has its row named and its computed slot
#: left alone.
_SAVE_READ = re.compile(r"\bsave\.(\w+)((?:\[\d+\])+)")

#: A span, as `logic.spans` writes it onto a loop header:
#: ``# walks save.TowerInfo[9..17]``. Separate from :data:`_SAVE_READ`, which
#: matches whole brackets of digits and cannot see a range.
_SAVE_SPAN = re.compile(r"\bsave\.(\w+)\[(\d+)\.\.(\d+)\]")

_INDEX = re.compile(r"\[(\d+)\]")


class _SaveNames:
    """Annotates a rule's save reads with the names their slots and spans hold."""

    with_proposals: bool
    _save_indexes: dict[tuple[str, tuple[int, ...]], SaveIndex] | None
    _save_spans: dict[tuple[str, int, int], SaveIndex] | None
    confirmed_save_names: int
    proposed_save_names: int
    confirmed_span_names: int
    proposed_span_names: int

    def save_indexes(self) -> dict[tuple[str, tuple[int, ...]], SaveIndex]:
        """What each numbered save slot holds, confirmed and proposed alike.

        The other half of what :meth:`annotate_indexes` deliberately refuses.
        That method skips ``save.`` reads because a shipped table of the same
        name would put its own row's meaning on a slot of the player's file,
        which is wrong 13 times in 14. This one does not consult a table at all:
        it reads names worked out from what the game *writes* into the slot,
        which is the only thing that knows.
        """
        if self._save_indexes is None:
            try:
                self._save_indexes = save_indexes()
            except FileNotFoundError:
                self._save_indexes = {}
        return self._save_indexes

    def annotate_save_indexes(self, text: str) -> str:
        """Rewrite ``save.OptionsListAccount[369]``.

        A confirmed slot reads ``[369 = Emperor kills]``, the same shape
        :meth:`annotate_indexes` uses for a shipped table. A proposed one is
        never printed unless ``with_proposals`` was asked for, and even then it
        is marked ``[369 ?Emperor kills]`` rather than ``=``: a person has not
        agreed to it, and a good-looking wrong name is worse than an admitted
        guess. The mark is plain text so it survives a
        copy-paste; styling alone would not.
        """
        known = self.save_indexes()
        if not known:
            return text

        def replace(match: re.Match[str]) -> str:
            container = match.group(1)
            path = tuple(int(step) for step in _INDEX.findall(match.group(2)))
            brackets = [
                self._slot_name(container, path[: depth + 1], index)
                for depth, index in enumerate(path)
            ]
            return f"save.{container}" + "".join(brackets)

        return _SAVE_READ.sub(replace, text)

    def _slot_name(self, container: str, path: tuple[int, ...], index: int) -> str:
        """One bracket of a save read, named if anything names it.

        Every depth is looked up, so a row name and a slot name can appear on
        one read -- ``save.Holes[1 ?Villager levels][3]``. That is the honest
        rendering of a two-dimensional container: the row means one thing and
        the slot inside it means another, and until this was a path the row's
        name was the only one that could be written and it landed on the
        outermost bracket whatever the read went on to do.
        """
        entry = self.save_indexes().get((container, path))
        if entry is None:
            return f"[{index}]"
        if entry.is_confirmed:
            self.confirmed_save_names += 1
            return f"[{index} = {entry.name}]"
        # Only a live proposal is offered behind the flag. A name a person has
        # turned down keeps its `rejected` entry so nothing proposes it again,
        # and a `?` on a page is exactly the queue growing back.
        if entry.verdict != PROPOSED or not self.with_proposals:
            return f"[{index}]"
        self.proposed_save_names += 1
        return f"[{index} ?{entry.name}]"

    def save_spans(self) -> dict[tuple[str, int, int], SaveIndex]:
        """What each named run of save slots is, confirmed and proposed alike.

        Kept apart from :meth:`save_indexes` because the two answer different
        questions. A span's name belongs to the group; a slot's belongs to the
        slot. Merging them would print "Exotic Market levels" on
        ``save.FarmUpg[20]``.
        """
        if self._save_spans is None:
            try:
                self._save_spans = save_spans()
            except FileNotFoundError:
                self._save_spans = {}
        return self._save_spans

    def annotate_save_spans(self, text: str) -> str:
        """Rewrite the span the rewriter noted on a loop header.

        ``# walks save.FarmUpg[20..99]`` becomes
        ``# walks save.FarmUpg[20..99 = Exotic Market levels]``, the same shape
        a named slot takes, so a reader learns one spelling rather than two. A
        proposed name is marked ``?`` and appears only behind
        ``--with-proposals``, exactly as a proposed slot name does.
        """
        known = self.save_spans()
        if not known:
            return text

        def replace(match: re.Match[str]) -> str:
            container, first, last = match.group(1), match.group(2), match.group(3)
            entry = known.get((container, int(first), int(last)))
            bare = f"save.{container}[{first}..{last}]"
            if entry is None:
                return bare
            if entry.is_confirmed:
                self.confirmed_span_names += 1
                return f"save.{container}[{first}..{last} = {entry.name}]"
            if entry.verdict != PROPOSED or not self.with_proposals:
                return bare
            self.proposed_span_names += 1
            return f"save.{container}[{first}..{last} ?{entry.name}]"

        return _SAVE_SPAN.sub(replace, text)
