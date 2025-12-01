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

from typing import NamedTuple

from gel.models.pydantic import GelTypeMetadata, ParametricTypeName, SchemaPath

from ..__shapes__ import std as std_shapes


#
# tuple type std::tuple
#
class _KindMessage_Tuple_9ed0572f1b(NamedTuple):
    kind: std_net_shapes.RequestFailureKind
    message: std_shapes.str


class KindMessage_Tuple_9ed0572f1b(
    _KindMessage_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'kind': SchemaPath.from_segments('std', 'net', 'RequestFailureKind'), 'message': SchemaPath.from_segments('std', 'str')})

    __slots__ = ()

#
# tuple type std::tuple
#
class _MajorMinor_Tuple_9ed0572f1b(NamedTuple):
    major: std_shapes.int16
    minor: std_shapes.int16


class MajorMinor_Tuple_9ed0572f1b(
    _MajorMinor_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int16'), 'minor': SchemaPath.from_segments('std', 'int16')})

    __slots__ = ()

#
# tuple type std::tuple
#
class _MajorMinorStageStage_noLocal_Tuple_9ed0572f1b(NamedTuple):
    major: std_shapes.int64
    minor: std_shapes.int64
    stage: std_shapes.str
    stage_no: std_shapes.int64
    local: std_shapes.array[std_shapes.str]


class MajorMinorStageStage_noLocal_Tuple_9ed0572f1b(
    _MajorMinorStageStage_noLocal_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int64'), 'minor': SchemaPath.from_segments('std', 'int64'), 'stage': SchemaPath.from_segments('std', 'str'), 'stage_no': SchemaPath.from_segments('std', 'int64'), 'local': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'str')])})

    __slots__ = ()

#
# tuple type std::tuple
#
class _MajorMinorStageStage_noLocal_Tuple_9ed0572f1b(NamedTuple):
    major: std_shapes.int64
    minor: std_shapes.int64
    stage: sys_shapes.VersionStage
    stage_no: std_shapes.int64
    local: std_shapes.array[std_shapes.str]


class MajorMinorStageStage_noLocal_Tuple_9ed0572f1b(
    _MajorMinorStageStage_noLocal_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int64'), 'minor': SchemaPath.from_segments('std', 'int64'), 'stage': SchemaPath.from_segments('sys', 'VersionStage'), 'stage_no': SchemaPath.from_segments('std', 'int64'), 'local': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'str')])})

    __slots__ = ()

#
# tuple type std::tuple
#
class _NameExpr_Tuple_9ed0572f1b(NamedTuple):
    name: std_shapes.str
    expr: std_shapes.str


class NameExpr_Tuple_9ed0572f1b(
    _NameExpr_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'name': SchemaPath.from_segments('std', 'str'), 'expr': SchemaPath.from_segments('std', 'str')})

    __slots__ = ()

#
# tuple type std::tuple
#
class _TextRefs_Tuple_9ed0572f1b(NamedTuple):
    text: std_shapes.str
    refs: std_shapes.array[std_shapes.uuid]


class TextRefs_Tuple_9ed0572f1b(
    _TextRefs_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'text': SchemaPath.from_segments('std', 'str'), 'refs': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'uuid')])})

    __slots__ = ()

#
# tuple type std::tuple
#
class _NameValue_Tuple_9ed0572f1b(NamedTuple):
    name: std_shapes.str
    value: std_shapes.str


class NameValue_Tuple_9ed0572f1b(
    _NameValue_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'name': SchemaPath.from_segments('std', 'str'), 'value': SchemaPath.from_segments('std', 'str')})

    __slots__ = ()

#
# tuple type std::tuple
#
class _ObjectScore_Tuple_9ed0572f1b(NamedTuple):
    object: std_shapes.anyobject
    score: std_shapes.float32


class ObjectScore_Tuple_9ed0572f1b(
    _ObjectScore_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'object': SchemaPath.from_segments('anyobject'), 'score': SchemaPath.from_segments('std', 'float32')})

    __slots__ = ()

#
# tuple type std::tuple
#
class _NameExpr_Tuple_9ed0572f1b(NamedTuple):
    name: std_shapes.str
    expr: TextRefs_Tuple_9ed0572f1b


class NameExpr_Tuple_9ed0572f1b(
    _NameExpr_Tuple_9ed0572f1b,
    std_shapes.anynamedtuple
):
    class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'tuple')
        type_name = ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'name': SchemaPath.from_segments('std', 'str'), 'expr': ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'text': SchemaPath.from_segments('std', 'str'), 'refs': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'uuid')])})})

    __slots__ = ()



from ..__shapes__ import sys as sys_shapes  # noqa: E402 F403
from ..__shapes__.std import net as std_net_shapes  # noqa: E402 F403


__all__ = ()
