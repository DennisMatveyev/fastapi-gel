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

from typing_extensions import Self

from gel.models.pydantic import (
    AnnotatedExpr,
    CastOp,
    ExprCompatible,
    ParametricTypeName,
    SchemaPath
)

from .. import std as std_shapes


class Base64Alphabet(std_shapes.anyenum):
    standard = 'standard'
    urlsafe = 'urlsafe'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'enc', 'Base64Alphabet')
        type_name = SchemaPath.from_segments('std', 'enc', 'Base64Alphabet')





__all__ = ()
