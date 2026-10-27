"""How a Gaming upgrade's text is written and read at a level."""

from __future__ import annotations

import re

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.curves import curve_text, fitted_curve
from idleonwikibot.models.world_5.gaming.gaming_shop_upgrade import GamingShopUpgrade


def readable(formula: str) -> str:
    """A formula in the gadget's language as a reader follows it."""
    text = re.sub(r"pow\(([^(),]+), ([^(),]+)\)",
                  lambda found: (f"({found[1]})" if " " in found[1] else found[1]) + f"^{found[2]}", formula)
    text = text.replace(" * ", " × ").replace(" / ", " ÷ ").replace("jsround(", "round(")
    return re.sub(r"(?<![A-Za-z0-9_])L(?![A-Za-z0-9_])", "level", text)


def upgrade_text(one: GamingShopUpgrade) -> str:
    """The upgrade's words with its amount filled per level: ``{`` the amount,
    ``}`` one plus it in hundredths; a formula where it lies on no curve."""
    drawn = fitted_curve(one.bonus_curve)
    if drawn is not None:
        value, multi = curve_text(drawn), curve_text(drawn, "multi")
    else:
        value = "{" + readable(one.bonus_formula) + "}"
        multi = "{1 + (" + readable(one.bonus_formula) + ") ÷ 100}"
    text = one.text.replace("₣", " Bits").replace("{", "\0").replace("}", "\1")
    return gaming_text(text.replace("\0", value).replace("\1", multi))


def at_level(one: GamingShopUpgrade) -> tuple[str | None, str | None]:
    """The "At This Level" line's formula and unit, as the upgrade's words draw
    its amount: ``}`` is one plus it in hundredths, a multiplier (``x``); ``x{``
    a multiplier already; ``{%`` a percentage. No amount in the words, no line."""
    if not re.search(r"[{}]", one.text):
        return None, None
    if "}" in one.text:
        return check(f"1 + ({one.bonus_formula}) / 100"), "x"
    if "x{" in one.text:
        return check(one.bonus_formula), "x"
    return check(one.bonus_formula), "%" if "{%" in one.text else None


def gaming_text(text: str) -> str:
    """The game's text as the Gaming tables write it: its glyph for Bits written
    out, its ``@`` a line break, and each per-level fill (``{...}``) in bold."""
    out = re.sub(r"\s+", " ", re.sub(r"\s*@\s*", "<br>", text.replace("₣", " Bits"))).strip()
    return re.sub(r"(\{[^{}]*\})", r"'''\1'''", out)
