# Arcade pilot: before and after

Data pages byte-identical on 1.24: Arcade, Alchemy, Guilds, Bonuses, Breeding, Upgrade Vault, Divinity.

| Job | Before | After |
| --- | --- | --- |
| Rows | `dict[str, Any]` built by hand, keys typed per row | one model per table (`subjects/world_2/arcade/rows.py`, base `core/wiki/row.py`); a misspelt field is an error; the data page is written from the model |
| Currency join | in the subject: `load("arcade_currencies")`, `int(...)` casts, `raise FactMissing` | `ArcadeBeyondView` (`repos/world_2/arcade/arcade_beyond_view.py`): a View, never exported or diffed; a counter with no entry, or an item the build lacks, is a problem that holds the page |
| Override file | read raw, string keys | typed variants `ArcadeCurrencyItem` / `ArcadeCurrencyNamed` (`models/world_2/arcade/arcade_currency.py`), loaded once by `override_rows` |
| Evidence | substring of the item serialised to JSON, in the subject | `override_claims.evidence_claims` on every update, reading the field it names (`Quest120.specific.description`) |
| Curve | `_arcade_curve`, `scaling_curve`, the `intervalAdd` branch: three mappings | `fitted_curve(LevelCurve.of(...))`: one writer from the model's curve |
| Build order | `_label_key` regex in the subject | `core/store/labels.release_order` |
| Picture number | `int(reward[1:]) + 1` twice | `arcade_reward.picture_number` |
| Plumbing | `built_by` payload dict, `_found()`, five accessors | four table methods returning rows |

Not changed in the pilot: `_bonus_text` (a regex over the game's effect text; no shared reader of the `{`/`}` marks exists yet).

## The diff (main `2c61af53` against `a1b3c188`)

```diff
diff --git a/idleonwikibot/core/wiki/curves.py b/idleonwikibot/core/wiki/curves.py
index f45f70f3..da0877c4 100644
--- a/idleonwikibot/core/wiki/curves.py
+++ b/idleonwikibot/core/wiki/curves.py
@@ -158,24 +158,6 @@ def _fitted(found: Any) -> dict[str, Any]:
     return curve("add", per=found.per, base=found.base)
 
 
-def scaling_curve(func: str, x1: float, x2: float) -> dict[str, Any] | None:
-    """A curve from one of the game's scalings (a function name and two numbers).
-
-    ``decay`` and ``decayMulti`` are kept; ``bigBase`` is ``x1`` plus ``x2`` a
-    level; ``add`` with ``x2`` of 0 and ``addDECAY`` are ``x1`` a level (the
-    latter only to level 50,000). None for a scaling with no notation here
-    (``add`` with an ``x2``, ``intervalAdd``, ``reduce``): its mark is left for
-    the page to say it cannot fill.
-    """
-    if func in ("decay", "decayMulti"):
-        return curve(func, x1=x1, x2=x2)
-    if func == "bigBase":
-        return curve("add", per=x2, base=x1)
-    if func == "addDECAY" or (func == "add" and not x2):
-        return curve("addDecay" if func == "addDECAY" else "add", per=x1)
-    return None
-
-
 #: The forms a fill takes from its curve: the value (the game's ``{``), the
 #: multiplier ``1 + value / 100`` (its ``}``), and the value rounded up. A
 #: curve the game floors writes its value rounded down.
diff --git a/idleonwikibot/core/wiki/override_claims.py b/idleonwikibot/core/wiki/override_claims.py
index 6b1ae350..cba33318 100644
--- a/idleonwikibot/core/wiki/override_claims.py
+++ b/idleonwikibot/core/wiki/override_claims.py
@@ -16,8 +16,11 @@ from typing import Any
 from idleonwikibot.core.store.archive import Archive
 from idleonwikibot.core.tools.checks.constants_scan import declared
 from idleonwikibot.core.wiki.source import Source
+from idleonwikibot.models.world_2.arcade.arcade_currency import ArcadeCurrency
+from idleonwikibot.overrides.constants import Check
 from idleonwikibot.paths import ARCHIVE_ROOT
 from idleonwikibot.repos._core.overrides import load, section_index_names, wiki_names
+from idleonwikibot.repos._core.overrides.rows import override_rows
 from idleonwikibot.repos._core.version import Version
 from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
 from idleonwikibot.repos.items.item_repo import ItemRepo
@@ -66,7 +69,7 @@ def _load(path: str) -> Any:
 
 def sentinel_claims(version: Version) -> list[str]:
     """Each repository field that holds a value at or beyond a typed threshold that is not one of
-    the sentinels recorded for it (``repo``, ``field`` and ``sentinels`` in ``constants.toml``).
+    the sentinels recorded for it (a ``game_claim`` checked by ``Check.SENTINEL``).
 
     The threshold is the constant itself: a "no limit" max level is any value from it up, and the
     claim is that the build writes only the recorded sentinels there. A real value that crosses
@@ -75,17 +78,17 @@ def sentinel_claims(version: Version) -> list[str]:
     out: list[str] = []
     source = Source.for_version(version)
     for key, entry in declared().items():
-        if "sentinels" not in entry:
+        if entry.check != Check.SENTINEL.name:
             continue
-        threshold: Any = _load(key)
-        allowed = {float(one) for one in entry["sentinels"]}
-        repo: Any = _load(str(entry["repo"]))
+        threshold = float(_load(key))
+        allowed = {float(one) for one in entry.sentinels}
+        repo: Any = _load(entry.repo)
         for row in source.repo(repo).as_list:
-            value = getattr(row, str(entry["field"]), None)
+            value = getattr(row, entry.field, None)
             if value is None:
                 continue
-            if float(value) >= float(threshold) and float(value) not in allowed:
-                out.append(f"{key}: {entry['repo']}.{entry['field']} holds {value}, "
+            if float(value) >= threshold and float(value) not in allowed:
+                out.append(f"{key}: {entry.repo}.{entry.field} holds {value}, "
                            f"not one of the recorded sentinels {sorted(allowed)}")
                 break
     return out
@@ -127,6 +130,27 @@ def table_claims(version: Version) -> list[str]:
     return out
 
 
+#: Override files whose rows carry :class:`Evidence`: the file, its table and its rows' shape.
+EVIDENCED: tuple[tuple[str, str, Any], ...] = (("arcade_currencies", "currency", ArcadeCurrency),)
+
+
+def evidence_claims(version: Version) -> list[str]:
+    """Each override row whose evidence item no longer says its text in the field it names."""
+    items = Source.for_version(version).repo(ItemRepo)
+    out: list[str] = []
+    for name, table, shape in EVIDENCED:
+        for row in override_rows(name, table, shape):
+            evidence = getattr(row, "evidence", None)
+            if evidence is None:
+                continue
+            said: Any = items.get(evidence.item)
+            for part in evidence.field.split("."):
+                said = getattr(said, part, None)
+            if said is None or evidence.text not in str(said):
+                out.append(f"{name}: {evidence.item}.{evidence.field} no longer says {evidence.text!r}")
+    return out
+
+
 def rename_claims(version: Version) -> list[str]:
     """Each ``[wiki_names]`` rename that parenthesises a name the build no longer gives two things."""
     names = Source.for_version(version).repo(DisplayNameRepo)
@@ -139,4 +163,5 @@ def rename_claims(version: Version) -> list[str]:
 
 def claims(version: Version) -> list[str]:
     """Every claim a build contradicts, each with where it is recorded."""
-    return index_claims(version) + sentinel_claims(version) + table_claims(version) + rename_claims(version)
+    return (index_claims(version) + sentinel_claims(version) + table_claims(version) + evidence_claims(version)
+            + rename_claims(version))
diff --git a/idleonwikibot/core/wiki/row.py b/idleonwikibot/core/wiki/row.py
new file mode 100644
index 00000000..378f94e1
--- /dev/null
+++ b/idleonwikibot/core/wiki/row.py
@@ -0,0 +1,24 @@
+"""One row of a published table, typed: its fields are the data page's keys, in order.
+
+A subject fills a row model and the data page is written from it: a misspelt field is a type
+error, not a key no module reads. A field's name is the Python spelling of its key
+(``max_bonus`` publishes ``maxBonus``). **A field left unset is left out** of the row, as a key a
+dict never got; one set to None is written as null.
+"""
+
+from __future__ import annotations
+
+from typing import Any
+
+from pydantic import BaseModel, ConfigDict
+from pydantic.alias_generators import to_camel
+
+
+class Row(BaseModel):
+    """A row of a table a subject publishes."""
+
+    model_config = ConfigDict(frozen=True, extra="forbid", alias_generator=to_camel, populate_by_name=True)
+
+    def published(self) -> dict[str, Any]:
+        """The row as the data page carries it: its set fields by their keys, in field order."""
+        return self.model_dump(by_alias=True, exclude_unset=True)
diff --git a/idleonwikibot/models/_core/override_row.py b/idleonwikibot/models/_core/override_row.py
new file mode 100644
index 00000000..d6b77568
--- /dev/null
+++ b/idleonwikibot/models/_core/override_row.py
@@ -0,0 +1,22 @@
+"""One row of a hand-kept override file, typed: what a person wrote, checked for its shape on load."""
+
+from __future__ import annotations
+
+from pydantic import BaseModel, ConfigDict
+
+
+class OverrideRow(BaseModel):
+    """A row of an override file. One shape per file; a file whose rows take two shapes declares
+    two variants and loads their union. Loading checks the shape only and needs no build; a
+    check against a build is an override claim (``core/wiki/override_claims.py``)."""
+
+    model_config = ConfigDict(frozen=True, extra="forbid")
+
+
+class Evidence(OverrideRow):
+    """A name the build holds in no field of its own, kept with the text that shows it: the
+    item ``item`` must still say ``text`` in its ``field`` (a dotted path on the item)."""
+
+    item: str
+    field: str
+    text: str
diff --git a/idleonwikibot/models/world_2/arcade/arcade_beyond_step.py b/idleonwikibot/models/world_2/arcade/arcade_beyond_step.py
new file mode 100644
index 00000000..f236bdd8
--- /dev/null
+++ b/idleonwikibot/models/world_2/arcade/arcade_beyond_step.py
@@ -0,0 +1,26 @@
+"""A level past the Arcade Shop's gold balls, with the currency its price is paid in."""
+
+from __future__ import annotations
+
+from idleonwikibot.models._core.base import Model
+from idleonwikibot.models._core.types import Count, Numeric
+
+
+class ArcadeBeyondStep(Model):
+    """One level every bonus reaches past its gold ball levels: its price, the currency the
+    price is taken from (an item, or a name the game writes where no item holds it) and what the
+    bonus is multiplied by there."""
+
+    level: Count
+    price: Numeric
+    multiplier: Numeric
+    #: The item the currency counter counts, where one does.
+    item: str | None = None
+    #: The currency's name where no item holds it.
+    name: str | None = None
+
+    class Meta:
+        match_on = "level"
+
+    def render(self) -> str:
+        return f"{self.level}: {self.price:g} of {self.item or self.name}, x{self.multiplier:g}"
diff --git a/idleonwikibot/models/world_2/arcade/arcade_currency.py b/idleonwikibot/models/world_2/arcade/arcade_currency.py
new file mode 100644
index 00000000..f4d13971
--- /dev/null
+++ b/idleonwikibot/models/world_2/arcade/arcade_currency.py
@@ -0,0 +1,26 @@
+"""The Arcade Shop's currencies past its gold balls, as ``overrides/names/arcade_currencies.toml`` keeps them."""
+
+from __future__ import annotations
+
+from idleonwikibot.models._core.override_row import Evidence, OverrideRow
+
+
+class ArcadeCurrencyItem(OverrideRow):
+    """A counter that counts an item: its name is the item's."""
+
+    #: The ``OptionsListAccount`` index, as the ``arcade_level_currencies`` code fact names it.
+    counter: int
+    #: The item's id.
+    item: str
+
+
+class ArcadeCurrencyNamed(OverrideRow):
+    """A counter no item holds: its name as the game's text writes it, with the text that shows it."""
+
+    counter: int
+    name: str
+    evidence: Evidence
+
+
+#: A row of the file: one of its two shapes.
+ArcadeCurrency = ArcadeCurrencyItem | ArcadeCurrencyNamed
diff --git a/idleonwikibot/overrides/names/arcade_currencies.toml b/idleonwikibot/overrides/names/arcade_currencies.toml
index e878a8cb..e2fa2121 100644
--- a/idleonwikibot/overrides/names/arcade_currencies.toml
+++ b/idleonwikibot/overrides/names/arcade_currencies.toml
@@ -1,4 +1,4 @@
-# CHECKED BY: `subjects.arcade` on every run: each counter is one the `arcade_level_currencies` fact reads, its item is in the build, and the evidence item still says the quoted text.
+# CHECKED BY: `ArcadeBeyondView` on every run (each counter the `arcade_level_currencies` fact reads has an entry, and its item is in the build) and `override_claims.evidence_claims` on every update (the evidence item's field still says the quoted text).
 #
 # The Arcade Shop's currencies past its gold balls, by `OptionsListAccount` counter.
 #
@@ -14,17 +14,16 @@
 #   item           the item the counter counts, where the game holds one: its
 #                  name is read from the item, and the item must exist.
 #   name           where no item holds it: the name as the game's text writes it.
-#   evidence_item  with `name`: an item whose record (as `ItemRepo` reads it,
-#                  spaces for underscores) must hold `evidence_text`;
-#   evidence_text  the page is refused when the build stops saying it.
+#   evidence       with `name`: `item`, an item whose `field` (a dotted path on
+#                  the item as `ItemRepo` reads it, spaces for underscores) must
+#                  hold `text`; a build that stops saying it is listed on update.
 #
 # A counter the code fact names with no entry here refuses the Arcade page.
 
 [[currency]]
 counter = 324
 name = "Cosmic Ball"
-evidence_item = "Quest120"
-evidence_text = "Cosmic Balls"
+evidence = { item = "Quest120", field = "specific.description", text = "Cosmic Balls" }
 
 [[currency]]
 counter = 625
diff --git a/idleonwikibot/repos/_core/overrides/rows.py b/idleonwikibot/repos/_core/overrides/rows.py
new file mode 100644
index 00000000..9c589b6c
--- /dev/null
+++ b/idleonwikibot/repos/_core/overrides/rows.py
@@ -0,0 +1,23 @@
+"""An override file's rows loaded into their typed shape, once."""
+
+from __future__ import annotations
+
+from functools import cache
+from typing import Any
+
+from pydantic import TypeAdapter
+
+from idleonwikibot.repos._core.overrides.loader import load
+
+
+@cache
+def override_rows(name: str, table: str, shape: Any) -> tuple[Any, ...]:
+    """The ``[[table]]`` rows of override file ``name``, each validated as ``shape`` (a model, or a
+    union of a file's variants).
+
+    Raises:
+        pydantic.ValidationError: A row has no shape ``shape`` allows: a field missing, misspelt
+            or of the wrong type. Raised on load, before any page is built from it.
+    """
+    adapter: TypeAdapter[Any] = TypeAdapter(shape)
+    return tuple(adapter.validate_python(one) for one in load(name).get(table, []))
diff --git a/idleonwikibot/repos/_core/view.py b/idleonwikibot/repos/_core/view.py
new file mode 100644
index 00000000..d49efee7
--- /dev/null
+++ b/idleonwikibot/repos/_core/view.py
@@ -0,0 +1,17 @@
+"""A join a page needs: game rows joined with an override or another repository, for one build.
+
+A View is built only for the build being sent, through ``Source.repo`` as any repository is.
+**It is never exported, stored or diffed**: the registry leaves it out, so an override edit
+never reads as a game change in the changelog, and an old build is never re-read through
+today's overrides. A join of game data that belongs together, seen by the changelog and
+History, is a ``Combined`` instead.
+"""
+
+from __future__ import annotations
+
+from idleonwikibot.models._core.base import Model
+from idleonwikibot.repos._core.base import Repository
+
+
+class View[M: Model](Repository[M]):
+    """A page's join, built for the build being sent and never exported."""
diff --git a/idleonwikibot/repos/world_2/arcade/arcade_beyond_view.py b/idleonwikibot/repos/world_2/arcade/arcade_beyond_view.py
new file mode 100644
index 00000000..2e38c06e
--- /dev/null
+++ b/idleonwikibot/repos/world_2/arcade/arcade_beyond_view.py
@@ -0,0 +1,46 @@
+"""The levels past the Arcade Shop's gold balls, each with the currency the page names."""
+
+from __future__ import annotations
+
+from idleonwikibot.models.world_2.arcade.arcade_beyond_step import ArcadeBeyondStep
+from idleonwikibot.models.world_2.arcade.arcade_currency import (
+    ArcadeCurrency,
+    ArcadeCurrencyItem,
+)
+from idleonwikibot.repos._core.overrides.rows import override_rows
+from idleonwikibot.repos._core.places import Place
+from idleonwikibot.repos._core.view import View
+from idleonwikibot.repos.items.item_repo import ItemRepo
+from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
+
+
+def arcade_currencies() -> tuple[ArcadeCurrency, ...]:
+    """``overrides/names/arcade_currencies.toml``, typed."""
+    return override_rows("arcade_currencies", "currency", ArcadeCurrency)
+
+
+class ArcadeBeyondView(View[ArcadeBeyondStep]):
+    """`ArcadeLevelStepRepo`'s levels joined with ``arcade_currencies.toml``: each counter's item,
+    or its name where no item holds it. **A counter the file does not name, or names an item the
+    build lacks, is a problem**, which holds the page."""
+
+    place = Place("Arcade")
+
+    steps: ArcadeLevelStepRepo
+    item_list: ItemRepo
+
+    def build(self) -> None:
+        named = {one.counter: one for one in arcade_currencies()}
+        for step in self.steps.as_list:
+            entry = named.get(step.currency)
+            if entry is None:
+                self.version.problem(f"arcade_currencies names no counter {step.currency}")
+                return
+            if isinstance(entry, ArcadeCurrencyItem) and self.item_list.get(entry.item) is None:
+                self.version.problem(f"arcade_currencies: counter {step.currency} names {entry.item}, not in this build")
+                return
+            self.add(str(step.level), ArcadeBeyondStep(
+                level=step.level, price=step.price, multiplier=step.multiplier,
+                item=entry.item if isinstance(entry, ArcadeCurrencyItem) else None,
+                name=None if isinstance(entry, ArcadeCurrencyItem) else entry.name,
+            ))
diff --git a/idleonwikibot/subjects/_core/bonus_curves.py b/idleonwikibot/subjects/_core/bonus_curves.py
index 5cbed623..3a91d4f2 100644
--- a/idleonwikibot/subjects/_core/bonus_curves.py
+++ b/idleonwikibot/subjects/_core/bonus_curves.py
@@ -6,7 +6,7 @@ from collections.abc import Callable
 from dataclasses import dataclass
 from typing import Any
 
-from idleonwikibot.core.wiki.curves import curve, fitted_curve, scaling_curve
+from idleonwikibot.core.wiki.curves import curve, fitted_curve
 from idleonwikibot.core.wiki.row_patterns import field_at as _field
 from idleonwikibot.core.wiki.source import Source
 from idleonwikibot.models._core.common.level_curve import LevelCurve
@@ -100,11 +100,7 @@ def row_curve(system: System, row: dict[str, Any], slot: int | None,
         made: dict[str, Any] | None = curve("add", per=float(found), base=base)
     elif isinstance(found, dict) and found.get("x1") is not None:
         func, x1, x2 = str(found.get("func", "")), float(found["x1"]), float(found.get("x2") or 0)
-        made = scaling_curve(func, x1, x2)
-        # The game's `intervalAdd` is x1 + floor(level / x2) (ArbitraryCode5Inputs),
-        # which Module:PerLevel draws though the shared reading leaves it out.
-        if made is None and func == "intervalAdd" and x2:
-            made = curve("intervalAdd", x1=x1, x2=x2)
+        made = fitted_curve(LevelCurve.of_scaling(func, x1, x2))
     else:
         return None
     if made is not None and _counter(system, row, slot) != "level":
diff --git a/idleonwikibot/subjects/world_2/arcade/arcade.py b/idleonwikibot/subjects/world_2/arcade/arcade.py
index ed438c19..c0b7c2f3 100644
--- a/idleonwikibot/subjects/world_2/arcade/arcade.py
+++ b/idleonwikibot/subjects/world_2/arcade/arcade.py
@@ -18,17 +18,23 @@ from __future__ import annotations
 import re
 from typing import Any
 
-from idleonwikibot.core.wiki.curves import whole
-from idleonwikibot.core.wiki.data_page import NOTICE
+from idleonwikibot.core.store.labels import release_order
+from idleonwikibot.core.wiki.curves import fitted_curve
 from idleonwikibot.core.wiki.effect_notes import panel_note
+from idleonwikibot.core.wiki.row import Row
 from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
 from idleonwikibot.core.wiki.source import Source
-from idleonwikibot.core.wiki.subject import FactMissing, Subject, Table, needs
+from idleonwikibot.core.wiki.subject import Subject, Table, needs
 from idleonwikibot.facts.world7.table_rules import ARCADE_BONUS, ARCADE_COST
+from idleonwikibot.models.world_2.arcade.arcade_bonus import (
+    ArcadeBonus as ArcadeBonusModel,
+)
+from idleonwikibot.models.world_2.arcade.arcade_level_step import ArcadeLevelStep
+from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
 from idleonwikibot.repos._core.overrides import load
 from idleonwikibot.repos._core.places import Place
-from idleonwikibot.repos.items.item_repo import ItemRepo
 from idleonwikibot.repos.plumbing.rules.cost_rule_repo import CostRuleRepo
+from idleonwikibot.repos.world_2.arcade.arcade_beyond_view import ArcadeBeyondView
 from idleonwikibot.repos.world_2.arcade.arcade_bonus import ArcadeBonus
 from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import (
     FULL_STAMP,
@@ -44,6 +50,17 @@ from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFac
 from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
 from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo
 from idleonwikibot.repos.world_2.arcade.arcade_reward import ArcadeReward
+from idleonwikibot.subjects.world_2.arcade.rows import (
+    VERSIONED,
+    ArcadeBeyondRow,
+    ArcadeBonusRow,
+    ArcadeBonusVersion,
+    ArcadeBucketRow,
+    ArcadeGrantItemRow,
+    ArcadeOddsItemRow,
+    ArcadeOddsRow,
+    ArcadeRewardRow,
+)
 
 #: ``ArcadeCost``, read with a bonus's level as ``L``.
 ARCADE_COST_READ = CostRead(ARCADE_COST, RULE, LEVEL)
@@ -75,21 +92,6 @@ def _gold_levels(cost: RuleCost) -> int:
     return needs(cost.first_step, "a level ArcadeCost prices on its own")
 
 
-def _arcade_curve(func: str, x1: object, x2: object) -> dict[str, Any] | None:
-    """The bonus at a level as a per-level curve, the shape ``Module:PerLevel`` fills from.
-
-    The game's ``add`` with no ``x2`` is ``x1`` a level, ``decay`` is
-    ``x1 × level ÷ (x2 + level)`` and ``intervalAdd`` is ``x1 + ⌊level ÷ x2⌋``;
-    every shop bonus is one of the three. Any other kind has no curve, and its
-    bonus is drawn as the game's text alone.
-    """
-    if func == "add" and not x2:
-        return {"kind": "add", "per": x1}
-    if func in ("decay", "intervalAdd"):
-        return {"kind": func, "x1": x1, "x2": x2}
-    return None
-
-
 #: A bonus's text: the mark the running game fills with the bonus's value, then
 #: its unit, then what it does. ``+{`` is a plain amount, ``+{%`` a percentage and
 #: ``}x`` a multiplier (``1 + value / 100``), which the shop shows since 1.23.
@@ -110,20 +112,8 @@ def _bonus_text(effect: str) -> tuple[str, str]:
     return found["name"].strip(), "multiplier" if unit == "x" else "percent" if unit == "%" else "flat"
 
 
-def _label_key(label: str) -> tuple[int, int, str]:
-    """A build's label in release order: ``1.20b`` after ``1.20a`` after ``1.20``."""
-    found = re.fullmatch(r"(\d+)\.(\d+)([a-z]*)", label)
-    if found is None:
-        raise ValueError(f"build label {label!r} is not a version")
-    return int(found[1]), int(found[2]), found[3]
-
-
-#: The fields of a bonus a build can change, and so the fields history keeps.
-_VERSIONED = ("bonus", "effect", "unit", "isPercent", "maxBonus", "func", "x1", "x2", "curve")
-
-
-def _history(source: Source, rows: list[dict[str, Any]]) -> None:
-    """Give each bonus a ``history``: its earlier versions and the last rotation each showed.
+def _history(source: Source, rows: list[ArcadeBonusRow]) -> list[ArcadeBonusRow]:
+    """Each bonus with its ``history``: its earlier versions and the last rotation each showed.
 
     ``overrides/wiki/arcade_rotations.toml`` names the first rotation each
     build shows. For every such build the current build has reached, the
@@ -135,23 +125,49 @@ def _history(source: Source, rows: list[dict[str, Any]]) -> None:
         ValueError: An entry has no evidence, names no build before it, or
             names builds the sections do not hold.
     """
-    entries = sorted(load("arcade_rotations").get("build", []), key=lambda one: _label_key(str(one["build"])))
-    here = _label_key(source.version.version)
+    entries = sorted(load("arcade_rotations").get("build", []), key=lambda one: release_order(str(one["build"])))
+    here = release_order(source.version.version)
+    kept: dict[int, list[ArcadeBonusVersion]] = {}
     for entry in entries:
         if not str(entry.get("why", "")).strip():
             raise ValueError(f"arcade_rotations: {entry['build']}: no evidence for its first rotation")
-        if _label_key(str(entry["build"])) > here:
+        if release_order(str(entry["build"])) > here:
             continue
-        after = arcade_shop_rows(Source.for_version(source.version.sibling(str(entry["build"]))), history=False)
-        before = arcade_shop_rows(Source.for_version(source.version.sibling(str(entry["before"]))), history=False)
+        after = shop_rows(Source.for_version(source.version.sibling(str(entry["build"]))))
+        before = shop_rows(Source.for_version(source.version.sibling(str(entry["before"]))))
         through = int(entry["first_rotation"]) - 1
         for old, new in zip(before, after, strict=False):
-            if any(old[field] != new[field] for field in _VERSIONED):
-                kept = {field: old[field] for field in _VERSIONED if old[field] != new[field]}
-                rows[int(old["order"]) - 1].setdefault("history", []).append({"through": through, **kept})
+            changed = {name: getattr(old, name) for name in VERSIONED if getattr(old, name) != getattr(new, name)}
+            if changed:
+                kept.setdefault(old.order, []).append(ArcadeBonusVersion(through=through, **changed))
+    return [row.model_copy(update={"history": kept[row.order]}) if row.order in kept else row for row in rows]
+
+
+def _shop_row(source: Source, at: int, one: ArcadeBonusModel, top: ArcadeLevelStep | None) -> ArcadeBonusRow:
+    """Bonus ``at`` of the shop, without its history."""
+    effect = str(one.effect)
+    said, unit = _bonus_text(effect)
+    curve = one.scaling
+    cost = _arcade_cost(source, at, _NO_STAMP)
+    gold = _gold_levels(cost)
+    at_gold = curve.at(gold) if curve else None
+    return ArcadeBonusRow(
+        order=at + 1, bonus=said, effect=effect, unit=unit, is_percent=1 if unit == "percent" else 0,
+        max_bonus=at_gold, max_level=gold, top_level=top.level if top else gold,
+        top_bonus=None if at_gold is None else at_gold * top.with_companions if top else at_gold,
+        cost_to_max=int(cost.total(0, gold)), cost_formula=cost.formula,
+        func=str(curve.func) if curve else "", x1=curve.x1 if curve else None, x2=curve.x2 if curve else None,
+        curve=fitted_curve(one.own_curve()),
+    )
+
+
+def shop_rows(source: Source) -> list[ArcadeBonusRow]:
+    steps = source.repo(ArcadeLevelStepRepo).as_list
+    top = steps[-1] if steps else None
+    return [_shop_row(source, at, one, top) for at, one in enumerate(source.repo(ArcadeBonus).as_list)]
 
 
-def arcade_shop_rows(source: Source, history: bool = True) -> list[dict[str, Any]]:
+def arcadeshop_rows(source: Source) -> list[ArcadeBonusRow]:
     """Every bonus the arcade's gold ball shop sells.
 
     ``order`` counts from 1, which is what the wiki numbers its pictures by:
@@ -182,174 +198,89 @@ def arcade_shop_rows(source: Source, history: bool = True) -> list[dict[str, Any
     produces, so a page wanting the bonus at some other level has what it
     needs and cannot disagree with this one.
     """
-    rows: list[dict[str, Any]] = []
-    if history:
-        # An earlier build read for history may predate the fact; the published one may not.
-        needs(source.repo(CostRuleRepo).rule(ARCADE_BONUS, "ArcadeBonus"), "the arcade_bonus_rule code fact")
-    steps = source.repo(ArcadeLevelStepRepo).as_list
-    top = steps[-1] if steps else None
-    for at, one in enumerate(source.repo(ArcadeBonus).as_list):
-        effect = str(one.effect).replace("_", " ").strip()
-        said, unit = _bonus_text(effect)
-        curve = one.scaling
-        cost = _arcade_cost(source, at, _NO_STAMP)
-        gold = _gold_levels(cost)
-        rows.append(
-            {
-                "order": at + 1,
-                "bonus": said,
-                "effect": effect,
-                "unit": unit,
-                "isPercent": 1 if unit == "percent" else 0,
-                "maxBonus": whole(curve.at(gold)) if curve else None,
-                "maxLevel": gold,
-                "topLevel": int(top.level) if top else gold,
-                "topBonus": (whole(curve.at(gold) * float(top.with_companions)) if top else whole(curve.at(gold)))
-                if curve else None,
-                "costToMax": int(cost.total(0, gold)),
-                "costFormula": cost.formula,
-                "func": str(curve.func) if curve else "",
-                "x1": whole(curve.x1) if curve else None,
-                "x2": whole(curve.x2) if curve else None,
-                "curve": _arcade_curve(str(curve.func), whole(curve.x1), whole(curve.x2)) if curve else None,
-            }
-        )
-    if history:
-        _history(source, rows)
-    return rows
+    needs(source.repo(CostRuleRepo).rule(ARCADE_BONUS, "ArcadeBonus"), "the arcade_bonus_rule code fact")
+    return _history(source, shop_rows(source))
 
 
 def _grant(source: Source, reward_id: str, chance: float) -> dict[str, Any]:
+    """What reward ``reward_id`` hands out, as the fields of its row it fills."""
     grant = source.repo(ArcadeGrantFacts).by_key.get(reward_id)
     if grant is None:
         return {}
-    found: dict[str, Any] = {}
-    if grant.items:
-        found["items"] = [
-            {"item": source.item_name(one.item), "count": one.qty, "share": share}
-            for one, share in zip(grant.items, grant.shares(chance), strict=True)
-        ]
-    for kind in ("slots", "currencies", "gems", "money", "placed", "portal"):
-        value = getattr(grant, kind)
-        if value:
-            found[kind] = list(value) if isinstance(value, list) else value
-    return found
-
-
-def arcade_buckets(source: Source) -> list[dict[str, Any]]:
+    items = [ArcadeGrantItemRow(item=source.item_name(one.item), count=one.qty, share=share)
+             for one, share in zip(grant.items, grant.shares(chance), strict=True)]
+    given = grant.model_dump(include={"slots", "currencies", "gems", "money", "placed", "portal"})
+    return ({"items": items} if items else {}) | {kind: value for kind, value in given.items() if value}
+
+
+def arcade_buckets(source: Source) -> list[ArcadeBucketRow]:
     """Each bucket's rewards, in the order its code draws them."""
-    tiers: dict[int, list[dict[str, Any]]] = {}
+    tiers: dict[int, list[ArcadeRewardRow]] = {}
     names: dict[int, str | None] = {}
     for one in source.repo(ArcadeReward).as_list:
-        chance = float(one.chance)
         listed = None if one.listed is None else float(one.listed)
-        row: dict[str, Any] = {
-            "id": one.reward, "picture": int(one.reward[1:]) + 1,
-            "amount": one.amount, "chance": chance, **_grant(source, one.reward, chance),
-        }
-        if listed is None or not panel_rounds_to(chance, listed, f"{listed * 100:g}"):
-            row["panelNote"] = panel_note(chance, listed)
-        tiers.setdefault(int(one.tier), []).append(row)
-        names[int(one.tier)] = one.bucket
-    return [{"tier": tier, "name": names[tier], "rewards": rewards} for tier, rewards in sorted(tiers.items())]
-
-
-def arcade_odds(source: Source) -> list[dict[str, Any]]:
+        filled = _grant(source, one.reward, one.chance)
+        if listed is None or not panel_rounds_to(one.chance, listed, f"{listed * 100:g}"):
+            filled["panel_note"] = panel_note(one.chance, listed)
+        tiers.setdefault(one.tier, []).append(ArcadeRewardRow(
+            id=one.reward, picture=picture_number(one.reward), amount=one.amount, chance=one.chance, **filled))
+        names[one.tier] = one.bucket
+    return [ArcadeBucketRow(tier=tier, name=names[tier], rewards=rewards) for tier, rewards in sorted(tiers.items())]
+
+
+def arcade_odds(source: Source) -> list[ArcadeOddsRow]:
     """Each reward's expected count per ball launched, the likeliest first."""
-    rewards: dict[str, dict[str, Any]] = {}
+    totals: dict[str, float] = {}
+    items: dict[str, list[ArcadeOddsItemRow]] = {}
     for one in source.repo(ArcadeOddsRepo).as_list:
-        row = rewards.setdefault(one.reward, {"id": one.reward, "picture": int(one.reward[1:]) + 1, "perLaunch": 0.0})
-        row["perLaunch"] += float(one.per_launch)
+        totals[one.reward] = totals.get(one.reward, 0.0) + one.per_launch
         if one.item:
-            row.setdefault("items", []).append({"item": source.item_name(one.item), "perLaunch": float(one.per_launch)})
-    return sorted(rewards.values(), key=lambda row: -row["perLaunch"])
+            items.setdefault(one.reward, []).append(
+                ArcadeOddsItemRow(item=source.item_name(one.item), per_launch=one.per_launch))
+    rows = [ArcadeOddsRow(id=reward, picture=picture_number(reward), per_launch=total,
+                          **({"items": items[reward]} if reward in items else {}))
+            for reward, total in totals.items()]
+    return sorted(rows, key=lambda row: -row.per_launch)
 
 
-def arcade_beyond(source: Source) -> list[dict[str, Any]]:
+def arcade_beyond(source: Source) -> list[ArcadeBeyondRow]:
     """The levels past the gold balls, the same for every bonus: each level reached,
-    its price and currency, and what the bonus is multiplied by there.
-
-    The currency's name is read from the item its counter counts, or from
-    ``overrides/names/arcade_currencies.toml`` where no item holds it, checked
-    against the game's own text.
-
-    Raises:
-        FactMissing: A counter with no entry, an item the build lacks, or
-            evidence text the build no longer holds.
-    """
-    names = {int(one["counter"]): one for one in load("arcade_currencies").get("currency", [])}
-    items = source.repo(ItemRepo).by_key
-    rows: list[dict[str, Any]] = []
-    for step in source.repo(ArcadeLevelStepRepo).as_list:
-        entry = names.get(int(step.currency))
-        if entry is None:
-            raise FactMissing(f"arcade_currencies names no counter {step.currency}")
-        if "item" in entry:
-            if entry["item"] not in items:
-                raise FactMissing(f"arcade_currencies: counter {step.currency} names {entry['item']}, not in this build")
-            name = source.item_name(str(entry["item"]))
-        else:
-            held = items.get(str(entry["evidence_item"]))
-            if held is None or str(entry["evidence_text"]) not in held.model_dump_json():
-                raise FactMissing(f"arcade_currencies: {entry['evidence_item']} no longer says {entry['evidence_text']!r}")
-            name = str(entry["name"])
-        rows.append({"level": int(step.level), "price": whole(float(step.price)), "currency": name,
-                     "multiplier": whole(float(step.multiplier))})
-    return rows
-
-
-def _payload(source: Source, version: str) -> dict[str, Any]:
-    """The gold ball shop and the buckets."""
-    bonuses = arcade_shop_rows(source)
-    return {
-        "_generated": {
-            "by": "IdleonWikiBot",
-            "from": version,
-            "notice": NOTICE,
-            "bonuses": len(bonuses),
-        },
-        "bonuses": bonuses,
-        "buckets": arcade_buckets(source),
-        "odds": arcade_odds(source),
-        "beyond": arcade_beyond(source),
-        # Each bonus's cost to max with the Gold Ball Stamp's most reduction, in the bonuses' order.
-        "reducedCosts": [int(cost.total(0, _gold_levels(cost)))
-                         for cost in (_arcade_cost(source, at, _FULL_STAMP) for at in range(len(bonuses)))],
-    }
+    its price and currency, and what the bonus is multiplied by there
+    (`ArcadeBeyondView`): the currency's item's name, or the name the game writes."""
+    return [ArcadeBeyondRow(level=step.level, price=step.price, multiplier=step.multiplier,
+                            currency=source.item_name(step.item) if step.item else str(step.name))
+            for step in source.repo(ArcadeBeyondView).as_list]
 
 
 class Arcade(Subject):
-    """``Module:Arcade/data.json``'s rows as data-only tables, and its other keys as
+    """``Module:Arcade/data.json``'s rows as data-only tables, and the Gold Ball Stamp's costs as
     the values of ``values``: ``Module:Arcade`` draws them itself."""
 
     place = Place("Arcade")
 
-    bonuses = Table("_bonuses_rows", key="order", notes=False)
-    buckets = Table("_buckets_rows", key="tier", notes=False)
-    odds = Table("_odds_rows", key="id", notes=False)
-    beyond = Table("_beyond_rows", key="level", notes=False)
+    bonuses = Table("bonus_rows", key="order", notes=False)
+    buckets = Table("bucket_rows", key="tier", notes=False)
+    odds = Table("odds_rows", key="id", notes=False)
+    beyond = Table("beyond_rows", key="level", notes=False)
     values = Table("_no_rows", key="key", notes=False, values="_page_values")
 
-    built_by = _payload
-
-    def _found(self) -> dict[str, Any]:
-        return self._built
-
-    def _bonuses_rows(self) -> list[dict[str, Any]]:
-        return list(self._found()["bonuses"])
+    def bonus_rows(self) -> list[ArcadeBonusRow]:
+        return arcadeshop_rows(self.source)
 
-    def _buckets_rows(self) -> list[dict[str, Any]]:
-        return list(self._found()["buckets"])
+    def bucket_rows(self) -> list[ArcadeBucketRow]:
+        return arcade_buckets(self.source)
 
-    def _odds_rows(self) -> list[dict[str, Any]]:
-        return list(self._found()["odds"])
+    def odds_rows(self) -> list[ArcadeOddsRow]:
+        return arcade_odds(self.source)
 
-    def _beyond_rows(self) -> list[dict[str, Any]]:
-        return list(self._found()["beyond"])
+    def beyond_rows(self) -> list[ArcadeBeyondRow]:
+        return arcade_beyond(self.source)
 
-    def _no_rows(self) -> list[dict[str, Any]]:
+    def _no_rows(self) -> list[Row]:
         return []
 
-    def _page_values(self) -> dict[str, Any]:
-        found = self._found()
-        return {name: found[name] for name in ("reducedCosts",)}
+    def _page_values(self) -> dict[str, list[int]]:
+        """Each bonus's cost to max with the Gold Ball Stamp's most reduction, in the bonuses' order."""
+        bonuses = len(self.source.repo(ArcadeBonus).as_list)
+        costs = (_arcade_cost(self.source, at, _FULL_STAMP) for at in range(bonuses))
+        return {"reducedCosts": [int(cost.total(0, _gold_levels(cost))) for cost in costs]}
diff --git a/idleonwikibot/subjects/world_2/arcade/rows.py b/idleonwikibot/subjects/world_2/arcade/rows.py
new file mode 100644
index 00000000..dc1f46f1
--- /dev/null
+++ b/idleonwikibot/subjects/world_2/arcade/rows.py
@@ -0,0 +1,108 @@
+"""The rows of ``Module:Arcade/data.json``, one model per table."""
+
+from __future__ import annotations
+
+from typing import Any
+
+from idleonwikibot.core.wiki.row import Row
+
+
+class ArcadeBonusVersion(Row):
+    """A bonus as an earlier build showed it, through the last rotation that showed it: the
+    fields that differ from today's."""
+
+    through: int
+    bonus: str | None = None
+    effect: str | None = None
+    unit: str | None = None
+    is_percent: int | None = None
+    max_bonus: float | None = None
+    func: str | None = None
+    x1: float | None = None
+    x2: float | None = None
+    curve: dict[str, Any] | None = None
+
+
+#: The fields of a bonus a build can change, and so the fields its history keeps.
+VERSIONED = tuple(name for name in ArcadeBonusVersion.model_fields if name != "through")
+
+
+class ArcadeBonusRow(Row):
+    """A bonus the gold ball shop sells (``arcade_shop_rows`` says what each field is)."""
+
+    order: int
+    bonus: str
+    effect: str
+    unit: str
+    is_percent: int
+    max_bonus: float | None
+    max_level: int
+    top_level: int
+    top_bonus: float | None
+    cost_to_max: int
+    cost_formula: str
+    func: str
+    x1: float | None
+    x2: float | None
+    curve: dict[str, Any] | None
+    history: list[ArcadeBonusVersion] = []
+
+
+class ArcadeGrantItemRow(Row):
+    """An item a reward hands out, with its share of the reward where it is one of several."""
+
+    item: str
+    count: int
+    share: float
+
+
+class ArcadeRewardRow(Row):
+    """A reward a bucket draws, and what it hands out."""
+
+    id: str
+    picture: int
+    #: How much one payout gives: a number on most rows, ``50xLV`` where it scales with a level.
+    amount: str | None
+    chance: float
+    items: list[ArcadeGrantItemRow] = []
+    slots: list[int] = []
+    currencies: list[str] = []
+    gems: bool = False
+    money: bool = False
+    placed: str | None = None
+    portal: str | None = None
+    #: Where the bucket's panel shows another chance, or none.
+    panel_note: str | None = None
+
+
+class ArcadeBucketRow(Row):
+    """A bucket's rewards, in the order its code draws them."""
+
+    tier: int
+    name: str | None
+    rewards: list[ArcadeRewardRow]
+
+
+class ArcadeOddsItemRow(Row):
+    """One item of a reward that hands out one of several, at its own expected count."""
+
+    item: str
+    per_launch: float
+
+
+class ArcadeOddsRow(Row):
+    """A reward's expected count per ball launched."""
+
+    id: str
+    picture: int
+    per_launch: float
+    items: list[ArcadeOddsItemRow] = []
+
+
+class ArcadeBeyondRow(Row):
+    """A level past the gold balls: its price, its currency and the bonus's multiplier there."""
+
+    level: int
+    price: float
+    currency: str
+    multiplier: float
```
