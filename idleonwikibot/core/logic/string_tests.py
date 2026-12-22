"""Which of a function's parameters its body compares with a string, read from the text alone.

Every branch a parameter keys tests it against a string (``"Max" == e``), so a parameter never compared with
one keys no branch, and walking the whole body to find that out is what costs.
"""

from __future__ import annotations

import re
from collections.abc import Iterable


def compared_with_strings(params: Iterable[str], body: bytes) -> list[str]:
    """Those of ``params``, in order, that ``body`` compares with a string anywhere, either way round."""
    return [one for one in params if _compared(one, body)]


def _compared(param: str, body: bytes) -> bool:
    name = re.escape(param.encode())
    before = rb"""["']\s*\)*\s*===?\s*\(*\s*%b(?![\w$])""" % name
    after = rb"""(?<![\w$])%b\s*\)*\s*===?\s*\(*\s*["']""" % name
    return re.search(before + b"|" + after, body) is not None
