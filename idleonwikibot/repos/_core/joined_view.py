"""A view joined as a combined repository is: a page's rows declared from repositories and views.

A :class:`JoinedView` names its ``primary`` and ``joins`` as a :class:`~idleonwikibot.repos._core.combined.Combined`
does, with the same :class:`~idleonwikibot.repos._core.combined.Join` and the same row checks, and is built
the same way. It is a :class:`~idleonwikibot.repos._core.view.View`: built for the build being sent, never
exported, stored or diffed, so a wiki override's names or a view's pictures never reach the changelog. Its
sources are repositories and views; a rule is a game read, joined in a repository's ``Combined``.
"""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.rule_joins import is_rule
from idleonwikibot.repos._core.view import View


class JoinedView[R: Model](View[R], Combined[R]):
    """A view whose rows are ``primary``'s joined with ``joins`` (repositories and views), each the ``R`` it names.

    Reads:
        Its ``primary`` repository or view and each `Join`'s source, repositories and views only.
    Gives:
        One ``R`` row per primary row, as a `Combined` gives them, built for the build being sent and never
        exported.
    Use when:
        A page needs a repository's rows joined with wiki-side data: told names, pictures, override words.
    Not when:
        Every source is game data (`Combined`, which the changelog sees), or one rule is joined (a repository's
        `Combined`).
    Example:
        ``class BonusListing(JoinedView[BonusListingRow]): primary = BonusEntryRepo; joins = (Join(BonusRows,
        rename={"name": "listed_name"}), ...)``.
    """

    sections = ()
    source = "derived"

    def __init_subclass__(cls, **kwargs: object) -> None:
        ruled = [str(one.source) for one in cls.joins if is_rule(one.source)]
        if ruled:
            raise TypeError(f"{cls.__name__}: a view joins rows, not rules ({', '.join(ruled)}): a repository's Combined runs them")
        super().__init_subclass__(**kwargs)
