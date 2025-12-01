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

from collections.abc import Collection
from decimal import Decimal
from typing import TYPE_CHECKING, TypeVar
from typing_extensions import overload

from gel.models.pydantic import (
    AnnotatedExpr,
    BaseAlias,
    ExprCompatible,
    FuncCall,
    SchemaPath,
    SetLiteral,
    Unspecified,
    dispatch_overload
)

from ..__shapes__ import std as std_shapes

if TYPE_CHECKING:

    from typing import Any


_T_anyreal = TypeVar("_T_anyreal", bound='std_shapes.anyreal')


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000110', name='std::bigint', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000110', name='std::bigint', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.bigint | type[std_shapes.bigint],
) -> type[std_shapes.bigint]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.bigint  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000103', name='std::int16', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'),), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000103', name='std::int16', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'),), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.int16 | type[std_shapes.int16],
) -> type[std_shapes.int16]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.int16  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.int32 | type[std_shapes.int32],
) -> type[std_shapes.int32]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.int32  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.int64 | type[std_shapes.int64],
) -> type[std_shapes.int64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.int64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.decimal | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.float32 | type[std_shapes.float32],
) -> type[std_shapes.float32]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float32  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)) -> ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None)
@overload
def abs(
    x: std_shapes.float64 | type[std_shapes.float64],
) -> type[std_shapes.float64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::abs(x: std::anyreal) -> std::anyreal
@overload
def abs(x: _T_anyreal | type[_T_anyreal],) -> type[_T_anyreal]:
    __std__anyreal__: type[std_shapes.anytype]
    __t__ = x.__gel_origin__ if isinstance(x, BaseAlias) else x
    __std__anyreal__ = __t__  # type: ignore [assignment, misc, unused-ignore]
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = __std__anyreal__  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::abs",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def abs(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::acos(x: std::float64) -> std::float64
def acos(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::acos",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::asin(x: std::float64) -> std::float64
def asin(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::asin",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::atan(x: std::float64) -> std::float64
def atan(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::atan",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::atan2(y: std::float64, x: std::float64) -> std::float64
def atan2(
    y: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match y:
        case float():
            y = std_shapes.float64(y)
        case int():
            y = std_shapes.int64(y)
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [y, x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::atan2",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::ceil(x: std::int64) -> std::int64
@overload
def ceil(
    x: std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.int64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.int64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ceil",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::ceil(x: std::decimal) -> std::decimal
@overload
def ceil(
    x: Decimal | std_shapes.decimal | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    match x:
        case Decimal():
            x = std_shapes.decimal(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ceil",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::ceil(x: std::bigint) -> std::bigint
@overload
def ceil(
    x: int | std_shapes.bigint | type[std_shapes.bigint],
) -> type[std_shapes.bigint]:
    match x:
        case int():
            x = std_shapes.bigint(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.bigint  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ceil",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::ceil(x: std::float64) -> std::float64
@overload
def ceil(
    x: float | float | std_shapes.float32 | std_shapes.float64 | type[std_shapes.float32] | type[std_shapes.float64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ceil",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def ceil(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::cos(x: std::float64) -> std::float64
def cos(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::cos",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::cot(x: std::float64) -> std::float64
def cot(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::cot",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::e() -> std::float64
def e() -> type[std_shapes.float64]:
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::e",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::exp(x: std::int64) -> std::float64
@overload
def exp(
    x: std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::exp",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::exp(x: std::decimal) -> std::decimal
@overload
def exp(
    x: Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    match x:
        case int():
            x = std_shapes.bigint(x)
        case Decimal():
            x = std_shapes.decimal(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::exp",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::exp(x: std::float64) -> std::float64
@overload
def exp(
    x: float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::exp",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def exp(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::floor(x: std::int64) -> std::int64
@overload
def floor(
    x: std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.int64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.int64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::floor",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::floor(x: std::decimal) -> std::decimal
@overload
def floor(
    x: Decimal | std_shapes.decimal | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    match x:
        case Decimal():
            x = std_shapes.decimal(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::floor",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::floor(x: std::bigint) -> std::bigint
@overload
def floor(
    x: int | std_shapes.bigint | type[std_shapes.bigint],
) -> type[std_shapes.bigint]:
    match x:
        case int():
            x = std_shapes.bigint(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.bigint  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::floor",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::floor(x: std::float64) -> std::float64
@overload
def floor(
    x: float | float | std_shapes.float32 | std_shapes.float64 | type[std_shapes.float32] | type[std_shapes.float64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::floor",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def floor(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::lg(x: std::int64) -> std::float64
@overload
def lg(
    x: std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::lg",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::lg(x: std::decimal) -> std::decimal
@overload
def lg(
    x: Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    match x:
        case int():
            x = std_shapes.bigint(x)
        case Decimal():
            x = std_shapes.decimal(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::lg",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::lg(x: std::float64) -> std::float64
@overload
def lg(
    x: float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::lg",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def lg(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::ln(x: std::int64) -> std::float64
@overload
def ln(
    x: std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ln",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::ln(x: std::decimal) -> std::decimal
@overload
def ln(
    x: Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    match x:
        case int():
            x = std_shapes.bigint(x)
        case Decimal():
            x = std_shapes.decimal(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ln",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::ln(x: std::float64) -> std::float64
@overload
def ln(
    x: float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::ln",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def ln(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::log(x: std::decimal, named only base: std::decimal) -> std::decimal
def log(
    x: Decimal | int | int | int | int | std_shapes.bigint | std_shapes.decimal | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.bigint] | type[std_shapes.decimal] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    *,
    base: Decimal | int | int | int | int | std_shapes.bigint | std_shapes.decimal | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.bigint] | type[std_shapes.decimal] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.decimal]:
    match x:
        case Decimal():
            x = std_shapes.decimal(x)
        case int():
            x = std_shapes.bigint(x)
    match base:
        case Decimal():
            base = std_shapes.decimal(base)
        case int():
            base = std_shapes.bigint(base)
    __args__: list[ExprCompatible] = [x,]
    __kwargs__: dict[str, ExprCompatible] = {"base": base,}
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::log",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::mean(vals: set of std::int64) -> std::float64
@overload
def mean(
    vals: Collection[std_shapes.int16] | Collection[std_shapes.int32] | Collection[std_shapes.int64] | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif not isinstance(vals, Collection):
        __vals__expr__ = vals
    else:
        __vals__expr__ = SetLiteral(items=(*vals,), type_=std_shapes.int64.__gel_reflection__.type_name)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::mean",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::mean(vals: set of std::decimal) -> std::decimal
@overload
def mean(
    vals: Collection[Decimal] | Collection[int] | Collection[std_shapes.bigint] | Collection[std_shapes.decimal] | Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (Decimal, int, std_shapes.bigint, std_shapes.decimal,)):
        match vals:
            case int():
                vals = std_shapes.bigint(vals)
            case Decimal():
                vals = std_shapes.decimal(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case int():
                    __vals__el__ = std_shapes.bigint(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.bigint.__gel_reflection__.type_name
                case Decimal():
                    __vals__el__ = std_shapes.decimal(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.decimal.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::mean",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::mean(vals: set of std::float64) -> std::float64
@overload
def mean(
    vals: Collection[float] | Collection[float] | Collection[std_shapes.float32] | Collection[std_shapes.float64] | Collection[std_shapes.int16] | Collection[std_shapes.int32] | float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (float, float, std_shapes.float32, std_shapes.float64, std_shapes.int16, std_shapes.int32,)):
        match vals:
            case float():
                vals = std_shapes.float64(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case float():
                    __vals__el__ = std_shapes.float64(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.float64.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::mean",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def mean(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::pi() -> std::float64
def pi() -> type[std_shapes.float64]:
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::pi",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::sin(x: std::float64) -> std::float64
def sin(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::sin",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::sqrt(x: std::int64) -> std::float64
@overload
def sqrt(
    x: std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::sqrt",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::sqrt(x: std::decimal) -> std::decimal
@overload
def sqrt(
    x: Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    match x:
        case int():
            x = std_shapes.bigint(x)
        case Decimal():
            x = std_shapes.decimal(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::sqrt",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::sqrt(x: std::float64) -> std::float64
@overload
def sqrt(
    x: float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::sqrt",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def sqrt(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::stddev(vals: set of std::int64) -> std::float64
@overload
def stddev(
    vals: Collection[std_shapes.int16] | Collection[std_shapes.int32] | Collection[std_shapes.int64] | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif not isinstance(vals, Collection):
        __vals__expr__ = vals
    else:
        __vals__expr__ = SetLiteral(items=(*vals,), type_=std_shapes.int64.__gel_reflection__.type_name)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::stddev",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::stddev(vals: set of std::decimal) -> std::decimal
@overload
def stddev(
    vals: Collection[Decimal] | Collection[int] | Collection[std_shapes.bigint] | Collection[std_shapes.decimal] | Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (Decimal, int, std_shapes.bigint, std_shapes.decimal,)):
        match vals:
            case int():
                vals = std_shapes.bigint(vals)
            case Decimal():
                vals = std_shapes.decimal(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case int():
                    __vals__el__ = std_shapes.bigint(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.bigint.__gel_reflection__.type_name
                case Decimal():
                    __vals__el__ = std_shapes.decimal(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.decimal.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::stddev",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::stddev(vals: set of std::float64) -> std::float64
@overload
def stddev(
    vals: Collection[float] | Collection[float] | Collection[std_shapes.float32] | Collection[std_shapes.float64] | Collection[std_shapes.int16] | Collection[std_shapes.int32] | float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (float, float, std_shapes.float32, std_shapes.float64, std_shapes.int16, std_shapes.int32,)):
        match vals:
            case float():
                vals = std_shapes.float64(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case float():
                    __vals__el__ = std_shapes.float64(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.float64.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::stddev",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def stddev(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::stddev_pop(vals: set of std::int64) -> std::float64
@overload
def stddev_pop(
    vals: Collection[std_shapes.int16] | Collection[std_shapes.int32] | Collection[std_shapes.int64] | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif not isinstance(vals, Collection):
        __vals__expr__ = vals
    else:
        __vals__expr__ = SetLiteral(items=(*vals,), type_=std_shapes.int64.__gel_reflection__.type_name)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::stddev_pop",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::stddev_pop(vals: set of std::decimal) -> std::decimal
@overload
def stddev_pop(
    vals: Collection[Decimal] | Collection[int] | Collection[std_shapes.bigint] | Collection[std_shapes.decimal] | Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (Decimal, int, std_shapes.bigint, std_shapes.decimal,)):
        match vals:
            case int():
                vals = std_shapes.bigint(vals)
            case Decimal():
                vals = std_shapes.decimal(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case int():
                    __vals__el__ = std_shapes.bigint(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.bigint.__gel_reflection__.type_name
                case Decimal():
                    __vals__el__ = std_shapes.decimal(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.decimal.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::stddev_pop",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::stddev_pop(vals: set of std::float64) -> std::float64
@overload
def stddev_pop(
    vals: Collection[float] | Collection[float] | Collection[std_shapes.float32] | Collection[std_shapes.float64] | Collection[std_shapes.int16] | Collection[std_shapes.int32] | float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64]:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (float, float, std_shapes.float32, std_shapes.float64, std_shapes.int16, std_shapes.int32,)):
        match vals:
            case float():
                vals = std_shapes.float64(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case float():
                    __vals__el__ = std_shapes.float64(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.float64.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::stddev_pop",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def stddev_pop(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::tan(x: std::float64) -> std::float64
def tan(
    x: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64]:
    match x:
        case float():
            x = std_shapes.float64(x)
        case int():
            x = std_shapes.int64(x)
    __args__: list[ExprCompatible] = [x,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::tan",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::var(vals: set of std::int64) -> optional std::float64
@overload
def var(
    vals: Collection[std_shapes.int16] | Collection[std_shapes.int32] | Collection[std_shapes.int64] | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64] | None:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif not isinstance(vals, Collection):
        __vals__expr__ = vals
    else:
        __vals__expr__ = SetLiteral(items=(*vals,), type_=std_shapes.int64.__gel_reflection__.type_name)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::var",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::var(vals: set of std::decimal) -> optional std::decimal
@overload
def var(
    vals: Collection[Decimal] | Collection[int] | Collection[std_shapes.bigint] | Collection[std_shapes.decimal] | Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal] | None:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (Decimal, int, std_shapes.bigint, std_shapes.decimal,)):
        match vals:
            case int():
                vals = std_shapes.bigint(vals)
            case Decimal():
                vals = std_shapes.decimal(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case int():
                    __vals__el__ = std_shapes.bigint(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.bigint.__gel_reflection__.type_name
                case Decimal():
                    __vals__el__ = std_shapes.decimal(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.decimal.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::var",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::var(vals: set of std::float64) -> optional std::float64
@overload
def var(
    vals: Collection[float] | Collection[float] | Collection[std_shapes.float32] | Collection[std_shapes.float64] | Collection[std_shapes.int16] | Collection[std_shapes.int32] | float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64] | None:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (float, float, std_shapes.float32, std_shapes.float64, std_shapes.int16, std_shapes.int32,)):
        match vals:
            case float():
                vals = std_shapes.float64(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case float():
                    __vals__el__ = std_shapes.float64(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.float64.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::var",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def var(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::math::var_pop(vals: set of std::int64) -> optional std::float64
@overload
def var_pop(
    vals: Collection[std_shapes.int16] | Collection[std_shapes.int32] | Collection[std_shapes.int64] | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[std_shapes.float64] | None:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif not isinstance(vals, Collection):
        __vals__expr__ = vals
    else:
        __vals__expr__ = SetLiteral(items=(*vals,), type_=std_shapes.int64.__gel_reflection__.type_name)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::var_pop",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::var_pop(vals: set of std::decimal) -> optional std::decimal
@overload
def var_pop(
    vals: Collection[Decimal] | Collection[int] | Collection[std_shapes.bigint] | Collection[std_shapes.decimal] | Decimal | int | std_shapes.bigint | std_shapes.decimal | type[std_shapes.bigint] | type[std_shapes.decimal],
) -> type[std_shapes.decimal] | None:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (Decimal, int, std_shapes.bigint, std_shapes.decimal,)):
        match vals:
            case int():
                vals = std_shapes.bigint(vals)
            case Decimal():
                vals = std_shapes.decimal(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case int():
                    __vals__el__ = std_shapes.bigint(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.bigint.__gel_reflection__.type_name
                case Decimal():
                    __vals__el__ = std_shapes.decimal(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.decimal.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.decimal  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::var_pop",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::math::var_pop(vals: set of std::float64) -> optional std::float64
@overload
def var_pop(
    vals: Collection[float] | Collection[float] | Collection[std_shapes.float32] | Collection[std_shapes.float64] | Collection[std_shapes.int16] | Collection[std_shapes.int32] | float | float | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32],
) -> type[std_shapes.float64] | None:
    __vals__expr__: ExprCompatible
    if isinstance(vals, (type, BaseAlias)):
        __vals__expr__ = vals
    elif isinstance(vals, (float, float, std_shapes.float32, std_shapes.float64, std_shapes.int16, std_shapes.int32,)):
        match vals:
            case float():
                vals = std_shapes.float64(vals)
        __vals__expr__ = vals
    else:
        __vals__t__: SchemaPath | None = None
        __vals__list__: list[ExprCompatible] = []
        for __vals__el__ in vals:
            match __vals__el__:
                case float():
                    __vals__el__ = std_shapes.float64(__vals__el__)
                    if __vals__t__ is None:
                        __vals__t__ = std_shapes.float64.__gel_reflection__.type_name
                case std_shapes.anytype():
                    if __vals__t__ is None:
                        __vals__t__ = __vals__el__.__gel_reflection__.type_name
            __vals__list__.append(__vals__el__)
        assert __vals__t__ is not None
        __vals__expr__ = SetLiteral(items=(*__vals__list__,), type_=__vals__t__)
    __args__: list[ExprCompatible] = [__vals__expr__,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::math::var_pop",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def var_pop(*args: Any, **kwargs: Any,) -> Any:
    pass



__all__ = (
    'abs',
    'acos',
    'asin',
    'atan',
    'atan2',
    'ceil',
    'cos',
    'cot',
    'e',
    'exp',
    'floor',
    'lg',
    'ln',
    'log',
    'mean',
    'pi',
    'sin',
    'sqrt',
    'stddev',
    'stddev_pop',
    'tan',
    'var',
    'var_pop',
)
