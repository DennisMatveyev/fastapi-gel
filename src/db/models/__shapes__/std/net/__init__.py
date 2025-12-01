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

from ... import std as std_shapes


class RequestFailureKind(std_shapes.anyenum):
    NetworkError = 'NetworkError'
    Timeout = 'Timeout'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'net', 'RequestFailureKind')
        type_name = SchemaPath.from_segments('std', 'net', 'RequestFailureKind')



class RequestState(std_shapes.anyenum):
    Pending = 'Pending'
    InProgress = 'InProgress'
    Completed = 'Completed'
    Failed = 'Failed'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'net', 'RequestState')
        type_name = SchemaPath.from_segments('std', 'net', 'RequestState')





__all__ = ()
