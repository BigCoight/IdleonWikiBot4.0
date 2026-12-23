from idleonwikibot.core.remembered import remembered


def test_a_result_is_kept_per_arguments_and_forgotten_on_clear() -> None:
    calls: list[tuple[int, int]] = []

    @remembered
    def added(left: int, right: int = 0) -> int:
        """Adds."""
        calls.append((left, right))
        return left + right

    assert (added(1), added(1), added(1, right=2), added(1, right=2)) == (1, 1, 3, 3)
    assert calls == [(1, 0), (1, 2)]
    assert added.__doc__ == "Adds."
    added.cache_clear()
    assert added(1) == 1
    assert len(calls) == 3
