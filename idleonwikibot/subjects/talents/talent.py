"""``Module:Talent/data.json``: every talent, one row each, keyed by id."""

from __future__ import annotations

import math
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.bonuses.text_effect import ALL_CHARACTERS, mismatches
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.curves import scaling
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.effect_notes import kill_time_notes, mismatch_note
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.facts.talents.talent_enhancement_thresholds import BLOCK
from idleonwikibot.models.talents.talent_book_library.talent_book import (
    TalentBook,
    TalentBooks,
)
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.skills.skill_repo import SkillRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.talents.talent_bonus_rule_facts import TalentBonusRuleFacts
from idleonwikibot.repos.talents.talent_book_library.talent_book_repo import (
    TalentBookRepo,
)
from idleonwikibot.repos.talents.talent_cap_booster_facts import TalentCapBoosterFacts
from idleonwikibot.repos.talents.talent_cap_bubble_facts import TalentCapBubbleFacts
from idleonwikibot.repos.talents.talent_enhancement_threshold_facts import (
    TalentEnhancementThresholdFacts,
)
from idleonwikibot.repos.talents.talent_pick_facts import TalentPickFacts
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.talents.talent_total_bonus_facts import TalentTotalBonusFacts
from idleonwikibot.repos.world_4.breeding.kill_time_facts import KillTimeFacts
from idleonwikibot.subjects.world_2.island_expeditions.islands import island_title


def _talent_said(text: object) -> str:
    """One of the game's talent strings as a template call can carry it.

    Three substitutions, and each is forced rather than chosen. The underscore
    is the game's space. **The pipe is the game's line break and cannot survive
    a template call**, where it would start a new parameter and silently take
    the rest of the sentence with it. And ``{`` and ``}`` are left exactly
    alone: here they are the two value slots, which is the opposite of what
    they mean in a companion's text, where the number is already written and
    the brace stands for a plus.
    """
    return str(text).replace("_", " ").replace("|", "<br/>")


def pictures() -> dict[str, str]:
    """The wiki file of each talent whose picture is not ``<name>.png``, by talent name."""
    found = {}
    for entry in load("talent_pictures").get("picture", []):
        # An entry names the wiki's file, or the game's asset whose file the asset map finds.
        named = str(entry["file"]) if "file" in entry else asset_file(str(entry["asset"]))
        if named is not None:
            found[str(entry["talent"])] = named
    return found


#: The internal name a liquid has, before its number.
LIQUID = "Liquid"


def _book(one: TalentBook, item_name: Callable[[str], str] = str) -> dict[str, Any]:
    """One book as the card's Source line reads it: what it is and what it gives.

    Fields with no value are left out, so a quest row carries no chance and a
    drop no giver.
    """
    row: dict[str, Any] = {
        "kind": str(one.kind),
        "name": one.name,
        "giver": one.giver,
        "low": one.low,
        "high": one.high,
        "chance": one.chance,
        "cost": one.cost,
        "more": one.more,
        "monsters": one.monsters or None,
        "meritWorld": None if one.merit_shop is None else one.merit_shop + 1,
        "meritRow": None if one.merit_row is None else one.merit_row + 1,
        "perPurchase": one.per_purchase,
        "island": island_title(one.island) if one.island else None,
        "phrase": one.phrase.replace("_", " "),
        "dream": one.dream,
        # A liquid by its number, as the Alchemy data writes one (`Liquid1` is 1); another item by its name.
        "liquid": int(one.currency[len(LIQUID):]) if one.currency.startswith(LIQUID) else None,
        "currency": item_name(one.currency) if one.currency and not one.currency.startswith(LIQUID) else None,
    }
    return {key: value for key, value in row.items() if value not in (None, "")}


def _books(found: TalentBooks | None, item_name: Callable[[str], str] = str) -> dict[str, Any]:
    """A talent's books and the highest level they give, or nothing for no book."""
    if found is None:
        return {}
    out: dict[str, Any] = {"maxLevel": found.max_level, "books": [_book(one, item_name) for one in found.books]}
    # What adds to the highest level without a top (the Library's win bonus), as the game words it.
    more = next((one.more for one in found.books if one.more and one.high == found.max_level), "")
    if more:
        out["maxMore"] = more
    return out


def _item_names(source: Source) -> Callable[[str], str]:
    """An item's name by its internal name (`ItemRepo`), the internal name where the item is unknown."""
    items = source.repo(ItemRepo)

    def name(internal: str) -> str:
        found = items.get(internal)
        return found.render().replace("_", " ") if found is not None else internal

    return name


#: The repository a talent's stat grants name (`StatBonusRepo`).
TALENTS = "TalentRepo"


def _enhanced_at(source: Source) -> dict[int, dict[str, Any]]:
    """Each enhanced talent: the talent whose first bonus turns the enhancement on, and the bonus it needs
    (`TalentEnhancementThresholdFacts`)."""
    names = {one.id: str(one.name) for _key, one in source.repo(TalentRepo).items()}
    return {one.talent: {"by": names.get(one.by, str(one.by)), "bonus": one.bonus}
            for one in source.repo(TalentEnhancementThresholdFacts).as_list}


#: The rule a stat reads an enhancement through, with the enhanced talent as its argument.
ENHANCEMENT_RULE = f"{BLOCK}.{BLOCK}"


def _enhancer_level(source: Source, enhancer: int, bonus: int) -> int:
    """The enhancer's level at which its first bonus reaches ``bonus``: its scaling inverted.

    Only ``add`` with no second figure (``x1`` a level) is inverted; any other
    scaling refuses the page rather than print a wrong level.
    """
    talent = needs(next((one for _key, one in source.repo(TalentRepo).items() if one.id == enhancer), None),
                   f"talent {enhancer}, which enhances others,")
    first = scaling(talent.detail.first)
    if first["form"] != "add" or first["x2"] or not first["x1"]:
        raise ValueError(f"talent {enhancer}'s first bonus is {first}; only `add` with x2 0 gives a level")
    return math.ceil(bonus / float(first["x1"]))


def _feeds(source: Source) -> dict[int, list[dict[str, Any]]]:
    """The stats each talent's bonuses add to, by the formulas that read them (`StatBonusRepo`): each
    named stat once per bonus (1 or 2), in name order.

    **A stat read through an enhancement** (``TalentEnh(t)``, the grant's
    ``via_argument`` naming talent ``t``) lists under the enhancer by tier --
    the enhancer's level that turns it on, and talent ``t`` -- and under ``t``
    as reached by its enhancement (``"enhancement": true``). The rule tests
    every enhancement, so its other talents' terms are not this stat's and are
    dropped.
    """
    thresholds = {one.talent: one for one in source.repo(TalentEnhancementThresholdFacts).as_list}
    names = {one.id: str(one.name) for _key, one in source.repo(TalentRepo).items()}
    # (stat, bonus 1 or 2, the enhanced talent it lists under by tier or -1); bonus 0 is "by its enhancement".
    found: dict[int, set[tuple[str, int, int]]] = {}
    for stat in source.repo(StatBonusRepo).as_list:
        if not stat.name:
            continue
        for grant in stat.grants:
            if grant.repository != TALENTS or not grant.key.isdigit():
                continue
            key, slot = int(grant.key), (grant.slot or 0) + 1
            if grant.via != ENHANCEMENT_RULE:
                found.setdefault(key, set()).add((stat.name, slot, -1))
                continue
            # The map's own build (`TalentEnh(-1)`) reads no one enhancement.
            through = int(grant.via_argument) if grant.via_argument.isdigit() else None
            if through in thresholds:
                found.setdefault(through, set()).add((stat.name, 0, -1))
                if key == thresholds[through].by:
                    found.setdefault(key, set()).add((stat.name, slot, through))
    out: dict[int, list[dict[str, Any]]] = {}
    for talent, entries in found.items():
        rows: list[tuple[int, str, int, dict[str, Any]]] = []
        for name, slot, through in entries:
            if slot == 0:
                rows.append((0, name, 0, {"stat": name, "enhancement": True}))
            elif through < 0:
                rows.append((0, name, slot, {"stat": name, "bonus": slot}))
            else:
                level = _enhancer_level(source, talent, thresholds[through].bonus)
                rows.append((level, name, slot, {"stat": name, "bonus": slot,
                                           "tier": {"talent": names.get(through, str(through)), "level": level}}))
        out[talent] = [row for *_order, row in sorted(rows, key=lambda one: one[:3])]
    return out


#: The marks the talent screen fills in an enhancement's text.
ENHANCEMENT_MARKS = "{}>"


def _enhancement_marks() -> dict[str, dict[str, str]]:
    """Each talent whose enhancement holds a mark the screen fills from the player's own values, by name
    (`overrides/wiki/talent_enhancement_marks.toml`)."""
    return {str(one["talent"]): {"mark": str(one["mark"]), "note": str(one["note"])}
            for one in load("talent_enhancement_marks").get("mark", [])}


def _enhancement(name: str, text: str, marks: dict[str, dict[str, str]]) -> dict[str, str]:
    """A talent's enhancement text without the clause holding a mark, and the note said in its place.

    The clause is the text after the last ``, `` or ``. `` before the mark, and
    the mark ends the text. Refuses a mark the overrides do not name, and an
    entry whose talent's text no longer holds its mark.
    """
    held = [one for one in ENHANCEMENT_MARKS if one in text]
    entry = marks.get(name)
    if not held:
        if entry is not None and text:
            raise ValueError(f"{name}'s enhancement no longer holds {entry['mark']!r}: drop its marks entry")
        return {"enhancement": text}
    if entry is None or held != [entry["mark"]]:
        raise ValueError(f"{name}'s enhancement holds {held}: name it in talent_enhancement_marks.toml")
    at = text.index(entry["mark"])
    if any(one.isalpha() for one in text[at:]):
        raise ValueError(f"{name}'s enhancement goes on after its mark: {text!r}")
    head = text[:at]
    cut = max(head.rfind(", "), head.rfind(". ") + 1 if ". " in head else -1)
    kept = head[:cut].rstrip(" ,") if cut > 0 else ""
    if kept and not kept.endswith("."):
        kept += "."
    return {"enhancement": kept, "enhancementNote": entry["note"]}


def _with_note(enhancement: dict[str, str], note: str | None) -> dict[str, str]:
    """``enhancement`` with ``note`` after any note it holds."""
    if note is None:
        return enhancement
    held = enhancement.get("enhancementNote")
    return {**enhancement, "enhancementNote": f"{held} {note}" if held else note}


def _effect_notes(source: Source) -> dict[int, str]:
    """Each talent whose effect differs from its text, with the generated note: an enhancement
    reaching more than its text names, or a talent said to work on all characters that the code
    reads per character (:mod:`core.bonuses.text_effect`)."""
    fact = needs(source.repo(KillTimeFacts).row(), "the kill_time code fact")
    texts = {one.id: _talent_said(one.enhancement) for _key, one in source.repo(TalentRepo).items()}
    notes = kill_time_notes(fact, texts)
    for found in mismatches(source.repo(StatBonusRepo).as_list):
        if found.repository == TalentRepo.__name__ and found.kind == ALL_CHARACTERS:
            held = notes.get(int(found.key))
            notes[int(found.key)] = f"{held} {mismatch_note(found)}" if held else mismatch_note(found)
    return notes


def _raised_by(source: Source) -> dict[int, dict[str, Any]]:
    """Each talent whose highest level other talents raise: the level they raise it from and their names,
    each once (`TalentCapBoosterFacts`)."""
    names = {one.id: str(one.name) for _key, one in source.repo(TalentRepo).items()}
    out: dict[int, dict[str, Any]] = {}
    for one in source.repo(TalentCapBoosterFacts).as_list:
        out[one.talent] = {"capBase": int(one.base),
                           "capRaisedBy": list(dict.fromkeys(names[each] for each in one.boosters if each in names))}
    return out


def _cap_from(source: Source) -> dict[int, dict[str, Any]]:
    """Each talent whose highest level is a bubble's level plus a meal's bonus (`TalentCapBubbleFacts`)."""
    return {int(one.talent): {"least": int(one.least), "bubble": one.bubble, "meal": one.meal}
            for one in source.repo(TalentCapBubbleFacts).as_list}


def _rules(source: Source) -> dict[int, dict[str, Any]]:
    """Each talent's bounds, buff time and the attacks its cast picks, names for ids (`TalentBonusRuleFacts`),
    how the talent screen totals its bonus (`TalentTotalBonusFacts`), and the skills Crystal Countdown
    picks from and the modulo Polytheism's god is picked by (`TalentPickFacts`)."""
    names = {one.id: str(one.name) for _key, one in source.repo(TalentRepo).items()}
    out: dict[int, dict[str, Any]] = {}
    for one in source.repo(TalentBonusRuleFacts).as_list:
        row: dict[str, Any] = {}
        if one.bounds:
            row["bounds"] = [{key: value for key, value in bound.model_dump().items() if value is not None}
                             for bound in one.bounds]
        if one.buff is not None:
            buff = one.buff
            row["buff"] = {key: value for key, value in {
                "seconds": buff.seconds, "bonus": buff.bonus,
                "raisedBy": names.get(int(buff.raised_by)) if buff.raised_by is not None else None,
                "raisedBonus": buff.raised_bonus}.items() if value is not None}
        if one.casts:
            row["casts"] = [{"talent": names.get(int(cast.talent), str(cast.talent)), "chance": cast.chance}
                            for cast in one.casts]
        out[int(one.talent)] = row
    picks = source.repo(TalentPickFacts).row()
    if picks is not None:
        skills = [str(one.name).replace("_", " ") for one in source.repo(SkillRepo).as_list]
        # The pick indexes `Lv0`, whose slot 0 is the class level: skill n is `SkillNames[n - 1]`.
        out.setdefault(picks.skill_talent, {})["skills"] = skills[picks.first_skill - 1:picks.last_skill]
        out.setdefault(picks.god_talent, {})["godByLevelModulo"] = picks.digits
    for total in source.repo(TalentTotalBonusFacts).as_list:
        out.setdefault(int(total.talent), {})["screenTotal"] = {
            key: value for key, value in {"scale": total.scale, "per": total.per}.items() if value is not None}
    return out


def talent_rows(source: Source) -> list[dict[str, Any]]:
    """Every talent the game defines, by the id it indexes them with.

    **Keyed by id and not by name.** 680 rows carry 390 distinct names, and the
    same talent appears on as many as four class tabs; a table keyed by name
    would lose rows and join the wrong ones together.

    Each row names its picture -- the wiki's file, `<name>.png` unless
    `overrides/wiki/talent_pictures.toml` says the wiki holds it under another
    name -- and a talent the game hands a book out for carries its books and
    ``maxLevel``, the highest level any of them gives (`TalentBookRepo`). A
    talent with no book has neither field: its maximum is not the game's to say.
    """
    rows: list[dict[str, Any]] = []
    shelf = source.repo(TalentBookRepo)
    files = pictures()
    raised = _raised_by(source)
    cap_from = _cap_from(source)
    rules = _rules(source)
    feeds = _feeds(source)
    enhanced = _enhanced_at(source)
    marks = _enhancement_marks()
    effects = _effect_notes(source)
    item_name = _item_names(source)
    for _key, one in source.repo(TalentRepo).items():
        first = scaling(one.detail.first)
        second = scaling(one.detail.second)
        active = one.active
        rows.append(
            {
                "id": one.id,
                "name": str(one.name),
                "nameKey": name_key(str(one.name)),
                "description": _talent_said(one.detail.description),
                "bonus": _talent_said(one.detail.bonus),
                "form1": first["form"],
                "x1": first["x1"],
                "x2": first["x2"],
                "form2": second["form"],
                "y1": second["x1"],
                "y2": second["x2"],
                "cooldown": active.cooldown if active else None,
                "actionTime": active.cast_time if active else None,
                "manaCost": active.mana_cost if active else None,
                **_with_note(_enhancement(str(one.name), _talent_said(one.enhancement), marks), effects.get(one.id)),
                "picture": files.get(str(one.name), f"{one.name}.png"),
                **_books(shelf.get(str(one.id)), item_name),
                **raised.get(one.id, {}),
                **({"capFrom": cap_from[one.id]} if one.id in cap_from else {}),
                **rules.get(one.id, {}),
                **({"feeds": feeds[one.id]} if one.id in feeds else {}),
                **({"enhancedAt": enhanced[one.id]} if one.id in enhanced else {}),
            }
        )
    rows.sort(key=lambda row: row["id"])
    return rows


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The talents themselves, one row each.

    **The arrangement is a separate page.** A talent and the tabs that show it
    are two tables and two things a reader asks about; keeping them apart means
    a build that only moves a talent between tabs leaves this page untouched.
    """
    rows = talent_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "talents": len(rows),
        },
        "talents": rows,
    }


class Talent(Subject):
    """``Module:Talent/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Talent`` draws them itself."""

    place = Place("Talents")

    talents = Table("_talents_rows", key="id", notes=False, caps=(TalentRepo, "id"))

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _talents_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["talents"])
