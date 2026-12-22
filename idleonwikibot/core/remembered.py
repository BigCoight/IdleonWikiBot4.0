"""A function's results kept per arguments, its signature kept: ``functools.cache`` typed.

``functools.cache`` types the function it wraps as ``Callable[..., T]``, so a module
refusing ``Any`` cannot decorate with it. :func:`remembered` keeps the parameters:

    @remembered
    def rows(label: str) -> list[str]: ...

    rows("1.25")       # read once
    rows.cache_clear()  # forgotten, as functools' wrappers are
"""

from __future__ import annotations

from collections.abc import Callable, Hashable


class Remembered[**P, R]:
    """``function`` with each result kept under the arguments that made it."""

    def __init__(self, function: Callable[P, R]) -> None:
        self.function = function
        self.held: dict[Hashable, R] = {}
        self.__doc__ = function.__doc__
        self.__name__ = function.__name__

    def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R:
        key = (args, tuple(kwargs.items()))
        if key not in self.held:
            self.held[key] = self.function(*args, **kwargs)
        return self.held[key]

    def cache_clear(self) -> None:
        """Forget every kept result."""
        self.held.clear()


def remembered[**P, R](function: Callable[P, R]) -> Remembered[P, R]:
    """``function``, its results kept per arguments (:class:`Remembered`)."""
    return Remembered(function)
