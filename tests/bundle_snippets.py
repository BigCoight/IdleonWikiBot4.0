"""Code written the way the minified bundle writes it, for the readers' tests."""

from __future__ import annotations


def behaviour(name: str, variable: str, methods: str) -> str:
    """A behaviour class declared the way the bundle declares one."""
    return (
        f'z["scripts.{name}"]={variable},{variable}.__name__="scripts.{name}",'
        f"{variable}.prototype=E(ta.prototype,{{{methods}}});"
    )
