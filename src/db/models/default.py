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

from datetime import datetime

from gel.models.pydantic import OptionalMultiLink, OptionalProperty, Property

from . import std
from .__shapes__ import default as base_shapes


__gel_default_shape__ = "Default"




class Timestamped(base_shapes.Timestamped):
    """type default::Timestamped"""
    __gel_is_canonical__ = True

    created_at: Property[std.datetime, datetime]
    updated_at: Property[std.datetime, datetime]


class Card(base_shapes.Card, Timestamped):
    """type default::Card"""
    __gel_is_canonical__ = True

    back: Property[std.str, str]
    front: Property[std.str, str]
    order: Property[std.int64, int]


class Deck(base_shapes.Deck, Timestamped):
    """type default::Deck"""
    __gel_is_canonical__ = True

    cards: OptionalMultiLink[Card]
    description: OptionalProperty[std.str, str]
    name: Property[std.str, str]


__all__ = (
    'Card',
    'Deck',
    'Timestamped',
)
