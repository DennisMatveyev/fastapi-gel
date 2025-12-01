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

if TYPE_CHECKING:

    from typing import Any

    from . import http


if not TYPE_CHECKING:
    def __getattr__(name: str,) -> Any:
        mods = frozenset(["http",])
        if name in mods:
            return importlib.import_module("." + name, __name__)
        e = f"module {__name__!r} has no attribute {name!r}"
        raise AttributeError(e)


from ...__shapes__.std import net as base_shapes  # noqa: E402 F403


RequestFailureKind = base_shapes.RequestFailureKind
RequestState = base_shapes.RequestState


__all__ = (
    'RequestFailureKind',
    'RequestState',
    'http',
)
