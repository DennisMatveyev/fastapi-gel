#
# Automatically generated from Gel schema.
#
# Do not edit directly as re-generating this file will overwrite any changes.
#

# fmt: off
# ruff: noqa
# flake8: noqa
# pylint: skip-file

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from .default import Card, Deck, Timestamped

if TYPE_CHECKING:

    from typing import Any

    from . import cfg, default, ext, schema, std, sys


__gel_default_shape__ = "Default"


if not TYPE_CHECKING:
    def __getattr__(name: str,) -> Any:
        mods = frozenset(["default", "cfg", "ext", "schema", "std", "sys",])
        if name in mods:
            return importlib.import_module("." + name, __name__)
        e = f"module {__name__!r} has no attribute {name!r}"
        raise AttributeError(e)


__all__ = (
    'Card',
    'Deck',
    'Timestamped',
    'cfg',
    'default',
    'ext',
    'schema',
    'std',
    'sys',
)
