"""One branch of a game rule that prices a level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class CostRule(Model):
    """A cost rule's branch, as its rules fact holds it."""

    #: ``<fact>:<branch>``.
    key: str
    fact: str
    branch: str
    inputs: list[str]
    expression: str

    class Meta:
        match_on = "key"
        hide = ("key",)

    def render(self) -> str:
        return f"{self.key}({', '.join(self.inputs)})"
