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

import builtins
import datetime as datetime_
from collections.abc import Callable
from datetime import date, time, timedelta
from decimal import Decimal
from pydantic import Field
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from typing_extensions import (
    Self,
    TypeAliasType,
    TypeVarTuple,
    Unpack,
    overload
)
from uuid import UUID

from gel import ConfigMemory, DateDuration, RelativeDuration
from gel.models.pydantic import (
    OPERAND_IS_ALIAS,
    AnnotatedExpr,
    AnyEnum,
    AnyEnumMeta,
    AnyNamedTuple,
    AnyNamedTupleMeta,
    AnyTuple,
    Array,
    ArrayMeta,
    BaseAlias,
    BoolLiteral,
    BytesLiteral,
    Cardinality,
    CastOp,
    ComputedMultiLink,
    DateTimeImpl,
    DateTimeLike,
    DecimalLiteral,
    DeferredImport,
    Direction,
    EmptyDirection,
    ExprCompatible,
    FloatLiteral,
    FuncCall,
    GelModelMeta,
    GelObjectBacklinksModel,
    GelObjectBacklinksModelDescriptor,
    GelObjectModel,
    GelObjectTypeMetadata,
    GelPointerReflection,
    GelType,
    GelTypeMeta,
    GelTypeMetadata,
    IndexOp,
    InfixOp,
    IntLiteral,
    JSONImpl,
    LazyClassProperty,
    LinkClassNamespace,
    MultiRange,
    MultiRangeMeta,
    OptionalProperty,
    ParametricTypeName,
    PathAlias,
    PointerKind,
    PyConstType,
    PyTypeScalar,
    Range,
    RangeMeta,
    SchemaPath,
    StringLiteral,
    TimeDeltaImpl,
    Tuple,
    TupleMeta,
    UUIDImpl,
    UnaryOp,
    Unspecified,
    UnspecifiedType,
    computed_field,
    dispatch_overload,
    empty_set_if_none
)

if TYPE_CHECKING:

    from typing import ClassVar, _ProtocolMeta

    from ... import schema

    class cfg_shapes:
        from ..cfg import memory as memory
    class std:
        from ...std import BaseObject as BaseObject
    class std_cal_shapes:
        from .cal import (
            date_duration as date_duration,
            local_date as local_date,
            local_datetime as local_datetime,
            local_time as local_time,
            relative_duration as relative_duration
        )

else:

    std_cal_shapes = DeferredImport(".", attr="cal", alias="std_cal_shapes", package=__package__)
    cfg_shapes = DeferredImport("..", attr="cfg", alias="cfg_shapes", package=__package__)
    std = DeferredImport("...", attr="std", alias="std", package=__package__)


_T_anytype = TypeVar("_T_anytype", bound='anytype')
_T_anypoint = TypeVar("_T_anypoint", bound='anypoint')
_T_anytuple = TypeVar("_T_anytuple", bound='anytuple')
_T_anyscalar = TypeVar("_T_anyscalar", bound='anyscalar')
_T_anyenum = TypeVar("_T_anyenum", bound='anyenum')


# Re-export top-level query-builder functions
from gel._internal._qbmodel._abstract._syntax import *
_Tt = TypeVarTuple("_Tt")
class __anytype_meta__(GelTypeMeta):
    # operator std::=(l: anytype, r: anytype) -> std::bool
    def __eq__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytype],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytype],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: anytype, r: anytype) -> std::bool
    def __ge__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytype],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytype],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: anytype, r: anytype) -> std::bool
    def __gt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytype],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytype],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: anytype, r: anytype) -> std::bool
    def __le__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytype],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytype],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: anytype, r: anytype) -> std::bool
    def __lt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytype],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytype],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: anytype, r: anytype) -> std::bool
    def __ne__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytype],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytype],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    __hash__ = type.__hash__
if TYPE_CHECKING:
    class anytype(GelType, metaclass=__anytype_meta__):
        class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
            name = SchemaPath.from_segments('anytype')
            type_name = SchemaPath.from_segments('anytype')

if not TYPE_CHECKING:
    class anytype(GelType):
        __gel_type_class__: ClassVar[type] = __anytype_meta__

        class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
            name = SchemaPath.from_segments('anytype')
            type_name = SchemaPath.from_segments('anytype')
class __anyobject_meta__(__anytype_meta__, GelModelMeta):
    __hash__ = type.__hash__
if TYPE_CHECKING:
    class anyobject(GelObjectModel, anytype, metaclass=__anyobject_meta__):
        class __gel_reflection__(
            anytype.__gel_reflection__,
            GelObjectTypeMetadata.__gel_reflection__
        ):
            name = SchemaPath.from_segments('anyobject')
            type_name = SchemaPath.from_segments('anyobject')

if not TYPE_CHECKING:
    class anyobject(GelObjectModel, anytype):
        __gel_type_class__: ClassVar[type] = __anyobject_meta__

        class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
            name = SchemaPath.from_segments('anyobject')
            type_name = SchemaPath.from_segments('anyobject')
class __anytuple_meta__(__anytype_meta__):
    # operator std::=(l: anytuple, r: anytuple) -> std::bool
    def __eq__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytuple],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytuple],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: anytuple, r: anytuple) -> std::bool
    def __ge__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytuple],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytuple],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: anytuple, r: anytuple) -> std::bool
    def __gt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytuple],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytuple],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: anytuple, r: anytuple) -> std::bool
    def __le__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytuple],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytuple],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: anytuple, r: anytuple) -> std::bool
    def __lt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytuple],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytuple],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: anytuple, r: anytuple) -> std::bool
    def __ne__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anytuple],  # type: ignore [misc, unused-ignore]
        r: type[_T_anytuple],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    __hash__ = type.__hash__
if TYPE_CHECKING:
    class anytuple(AnyTuple, anytype, metaclass=__anytuple_meta__):
        class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
            name = SchemaPath.from_segments('anytuple')
            type_name = SchemaPath.from_segments('anytuple')

if not TYPE_CHECKING:
    class anytuple(AnyTuple, anytype):
        __gel_type_class__: ClassVar[type] = __anytuple_meta__

        class __gel_reflection__(GelTypeMetadata.__gel_reflection__):
            name = SchemaPath.from_segments('anytuple')
            type_name = SchemaPath.from_segments('anytuple')
class __anynamedtuple_meta__(__anytuple_meta__, AnyNamedTupleMeta):
    pass
class anynamedtuple(AnyNamedTuple, anytuple, metaclass=__anynamedtuple_meta__):
    pass


class __tuple_meta__(__anytuple_meta__, TupleMeta):
    pass
class tuple(Tuple[Unpack[_Tt]], anytuple, metaclass=__tuple_meta__):  # type: ignore [misc, unused-ignore]
    pass


class __array_meta__(__anytype_meta__, ArrayMeta):
    pass
class array(Array[_T_anytype], anytype, metaclass=__array_meta__):  # type: ignore [misc, unused-ignore]
    pass


class __range_meta__(__anytype_meta__, RangeMeta):
    pass
class range(Range[_T_anypoint], anytype, metaclass=__range_meta__):
    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='38b58945-dfd2-572c-bf7e-8cadf204a2ec', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: int32 | type[int32] | None | UnspecifiedType = Unspecified,
        upper: int32 | type[int32] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[int32]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, int32),
                    empty_set_if_none(upper, int32),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[int32]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='356c02b7-20fa-5d27-90fc-aa628dd37c5e', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: int64 | type[int64] | None | UnspecifiedType = Unspecified,
        upper: int64 | type[int64] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[int64]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, int64),
                    empty_set_if_none(upper, int64),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[int64]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-00000000010c', name='std::cal::local_date', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'),), ancestors=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-00000000010c', name='std::cal::local_date', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'),), ancestors=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='c38cc584-72e2-5b3d-a9cc-e8e256c2dd0d', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010c', name='std::cal::local_date', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'),), ancestors=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: std_cal_shapes.local_date | type[std_cal_shapes.local_date] | None | UnspecifiedType = Unspecified,
        upper: std_cal_shapes.local_date | type[std_cal_shapes.local_date] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[std_cal_shapes.local_date]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, std_cal_shapes.local_date),
                    empty_set_if_none(upper, std_cal_shapes.local_date),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[std_cal_shapes.local_date]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-00000000010b', name='std::cal::local_datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-00000000010b', name='std::cal::local_datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='44825479-8abf-55f6-93bf-572798ec8f12', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010b', name='std::cal::local_datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: std_cal_shapes.local_datetime | type[std_cal_shapes.local_datetime] | None | UnspecifiedType = Unspecified,
        upper: std_cal_shapes.local_datetime | type[std_cal_shapes.local_datetime] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[std_cal_shapes.local_datetime]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, std_cal_shapes.local_datetime),
                    empty_set_if_none(upper, std_cal_shapes.local_datetime),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[std_cal_shapes.local_datetime]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-00000000010a', name='std::datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-00000000010a', name='std::datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='10674aaf-8d88-5593-abe9-f7d82be5162b', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010a', name='std::datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: datetime | type[datetime] | None | UnspecifiedType = Unspecified,
        upper: datetime | type[datetime] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[datetime]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, datetime),
                    empty_set_if_none(upper, datetime),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[datetime]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='c61dd200-697a-5b70-9ff0-6c623a700c14', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: decimal | type[decimal] | None | UnspecifiedType = Unspecified,
        upper: decimal | type[decimal] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[decimal]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, decimal),
                    empty_set_if_none(upper, decimal),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[decimal]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-00000000010e', name='std::duration', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-00000000010e', name='std::duration', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='40a03910-3cab-54ac-970e-e19ca8363b40', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010e', name='std::duration', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: duration | type[duration] | None | UnspecifiedType = Unspecified,
        upper: duration | type[duration] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[duration]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, duration),
                    empty_set_if_none(upper, duration),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[duration]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='ef0fdfe1-43f9-5954-b804-56e9b7015ffc', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: float32 | type[float32] | None | UnspecifiedType = Unspecified,
        upper: float32 | type[float32] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[float32]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, float32),
                    empty_set_if_none(upper, float32),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[float32]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, upper: optional ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None) = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> RangeType(id='b2f8ab6d-ebca-517d-9f16-086423c5bb9c', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: float64 | type[float64] | None | UnspecifiedType = Unspecified,
        upper: float64 | type[float64] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[float64]]:
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, float64),
                    empty_set_if_none(upper, float64),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[float64]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::range(lower: optional std::anypoint = {}, upper: optional std::anypoint = {}, named only inc_lower: std::bool = true, named only inc_upper: std::bool = false, named only empty: std::bool = false) -> range<std::anypoint>
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        lower: _T_anypoint | type[_T_anypoint] | None | UnspecifiedType = Unspecified,
        upper: _T_anypoint | type[_T_anypoint] | None | UnspecifiedType = Unspecified,
        *,
        inc_lower: bool | type[bool] | UnspecifiedType = Unspecified,
        inc_upper: bool | type[bool] | UnspecifiedType = Unspecified,
        empty: bool | type[bool] | UnspecifiedType = Unspecified,
    ) -> type[range[_T_anypoint]]:
        __std__anypoint__: type[anytype]
        if lower is not None and lower is not Unspecified:
            __t__ = lower.__gel_origin__ if isinstance(lower, BaseAlias) else lower
            __std__anypoint__ = __t__  # type: ignore [assignment, misc, unused-ignore]
        elif upper is not None and upper is not Unspecified:
            __t__ = upper.__gel_origin__ if isinstance(upper, BaseAlias) else upper
            __std__anypoint__ = __t__  # type: ignore [assignment, misc, unused-ignore]
        else:
            try:
                __std__anypoint__ = cls.__element_type__
            except AttributeError:
                raise TypeError('empty `range` must be explicitly parametrized, for example: `range[std.int64]`') from None
        __args__: list[ExprCompatible] = [
            *(
                __v__
                for __v__ in (
                    empty_set_if_none(lower, __std__anypoint__),
                    empty_set_if_none(upper, __std__anypoint__),
                )
                if not isinstance(__v__, UnspecifiedType)
            ),
        ]
        __kwargs__: dict[builtins.str, ExprCompatible] = {
            __k__: __v__
            for __k__, __v__ in {
                "inc_lower": inc_lower,
                "inc_upper": inc_upper,
                "empty": empty,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        }
        __rtype__ = range[__std__anypoint__]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::range",
                args=__args__,
                kwargs=__kwargs__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    @dispatch_overload
    def __new__(cls, *args: Any, **kwargs: Any,) -> Any:
        pass



class __multirange_meta__(__anytype_meta__, MultiRangeMeta):
    pass
class multirange(
    MultiRange[_T_anypoint],
    anytype,
    metaclass=__multirange_meta__
):
    # function std::multirange(ranges: ArrayType(id='c3252dd2-7be4-5ac4-a8e8-57ea78850f86', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='38b58945-dfd2-572c-bf7e-8cadf204a2ec', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='a36a494d-f2c1-5886-8e17-b0c8ba9337ff', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000104', name='std::int32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[int32]] | type[array[range[int32]]],
    ) -> type[multirange[range[int32]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[int32]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='45a5d2a8-8dee-53ba-8927-a72584288cc4', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='356c02b7-20fa-5d27-90fc-aa628dd37c5e', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='da3c9da3-1b79-53d0-ae36-82026533939b', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000105', name='std::int64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete')), ancestors=(TypeRef(id='15315dad-c4ad-5335-97d6-4612e66ffb71', name='std::anyint'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[int64]] | type[array[range[int64]]],
    ) -> type[multirange[range[int64]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[int64]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='5cc9b309-e2b8-5738-8b8c-0ccc6e5b016e', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='c38cc584-72e2-5b3d-a9cc-e8e256c2dd0d', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010c', name='std::cal::local_date', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'),), ancestors=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='74568c88-a8c3-5a02-9acd-64616d07ab8b', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010c', name='std::cal::local_date', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'),), ancestors=(TypeRef(id='c11411fe-17a4-525e-a945-3cb0f04560d2', name='std::anydiscrete'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[std_cal_shapes.local_date]] | type[array[range[std_cal_shapes.local_date]]],
    ) -> type[multirange[range[std_cal_shapes.local_date]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[std_cal_shapes.local_date]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='4d5d01eb-8c69-54dd-b6d8-445498243694', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='44825479-8abf-55f6-93bf-572798ec8f12', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010b', name='std::cal::local_datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='37c39ed3-114c-5835-b662-80d80db0199d', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010b', name='std::cal::local_datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[std_cal_shapes.local_datetime]] | type[array[range[std_cal_shapes.local_datetime]]],
    ) -> type[multirange[range[std_cal_shapes.local_datetime]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[std_cal_shapes.local_datetime]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='0c04effd-204d-5927-b7e4-7a4192dfd157', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='10674aaf-8d88-5593-abe9-f7d82be5162b', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010a', name='std::datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='58da8bd4-709a-50bc-b0b4-a1918b7dc2ba', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010a', name='std::datetime', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[datetime]] | type[array[range[datetime]]],
    ) -> type[multirange[range[datetime]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[datetime]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='2c38521b-c85f-513e-85d3-7c89842b02ca', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='c61dd200-697a-5b70-9ff0-6c623a700c14', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='80da35c5-4ed6-5799-8eea-1c5923a3f8d3', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000108', name='std::decimal', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous')), ancestors=(TypeRef(id='35bd1852-71d7-5f59-8c6c-76f6c0687532', name='std::anynumeric'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[decimal]] | type[array[range[decimal]]],
    ) -> type[multirange[range[decimal]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[decimal]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='502ae4d2-f400-5c31-878a-e10c94592ce9', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='40a03910-3cab-54ac-970e-e19ca8363b40', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010e', name='std::duration', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='59a516d1-dd94-5475-a10f-8e482d896205', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-00000000010e', name='std::duration', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'),), ancestors=(TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[duration]] | type[array[range[duration]]],
    ) -> type[multirange[range[duration]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[duration]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='d477c06b-a533-5ea9-9ca4-db0bdd0ede34', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='ef0fdfe1-43f9-5954-b804-56e9b7015ffc', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='18b39277-efe3-582c-8bdc-b18f4ed46e09', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000106', name='std::float32', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[float32]] | type[array[range[float32]]],
    ) -> type[multirange[range[float32]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[float32]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: ArrayType(id='d276246f-805d-5525-9f53-aaf85298be3d', name='std::array', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=True, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, element_type=RangeType(id='b2f8ab6d-ebca-517d-9f16-086423c5bb9c', name='std::range', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=True, is_multi_range=False, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), range_element_id='581b0325-a044-58d4-aa37-3a85ea671313'), array_element_id='49748e47-8d91-5269-9a34-2e8ca194e0f2')) -> MultiRangeType(id='75f5b5c7-f201-56a8-9fd0-bd139e69fdbe', name='std::multirange', description=None, builtin=True, internal=False, is_object=False, is_scalar=False, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=True, is_pseudo=False, element_type=ScalarType(id='00000000-0000-0000-0000-000000000107', name='std::float64', description=None, builtin=True, internal=False, is_object=False, is_scalar=True, is_array=False, is_named_tuple=False, is_tuple=False, is_range=False, is_multi_range=False, is_pseudo=False, abstract=False, final=False, bases=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'),), ancestors=(TypeRef(id='7076fd20-e25d-5be1-b3c8-4ffc5880a569', name='std::anyfloat'), TypeRef(id='04976545-1176-5536-8673-c9f7d18d581b', name='std::anyreal'), TypeRef(id='1e91671c-8df3-5a76-b695-ccbbb042699a', name='std::anycontiguous'), TypeRef(id='581b0325-a044-58d4-aa37-3a85ea671313', name='std::anypoint'), TypeRef(id='a64cb492-91a2-5ee0-890a-6caeb3e32aa5', name='std::anyscalar')), is_seq=False, enum_values=None, material_id=None, cast_type=None), multirange_element_id='581b0325-a044-58d4-aa37-3a85ea671313')
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[float64]] | type[array[range[float64]]],
    ) -> type[multirange[range[float64]]]:
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[float64]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    # function std::multirange(ranges: array<range<std::anypoint>>) -> multirange<std::anypoint>
    @overload  # type: ignore [misc, unused-ignore]
    def __new__(  # type: ignore [misc]
        cls,
        ranges: array[range[_T_anypoint]] | type[array[range[_T_anypoint]]],
    ) -> type[multirange[range[_T_anypoint]]]:
        __std__anypoint__: type[anytype]
        __t__ = ranges.__gel_origin__ if isinstance(ranges, BaseAlias) else ranges
        __std__anypoint__ = __t__.__element_type__.__element_type__  # type: ignore [assignment, misc, unused-ignore]
        __args__: list[ExprCompatible] = [ranges,]
        __rtype__ = multirange[range[__std__anypoint__]]  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            FuncCall(
                fname="std::multirange",
                args=__args__,
                type_=__rtype__.__gel_reflection__.type_name,
            )
        )


    @dispatch_overload
    def __new__(cls, *args: Any, **kwargs: Any,) -> Any:
        pass




class __anyscalar_meta__(__anytype_meta__):
    # operator std::=(l: std::anyscalar, r: std::anyscalar) -> std::bool
    def __eq__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyscalar],  # type: ignore [misc, unused-ignore]
        r: _T_anyscalar | type[_T_anyscalar],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (self, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::anyscalar, r: std::anyscalar) -> std::bool
    def __ge__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyscalar],  # type: ignore [misc, unused-ignore]
        r: _T_anyscalar | type[_T_anyscalar],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::anyscalar, r: std::anyscalar) -> std::bool
    def __gt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyscalar],  # type: ignore [misc, unused-ignore]
        r: _T_anyscalar | type[_T_anyscalar],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::anyscalar, r: std::anyscalar) -> std::bool
    def __le__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyscalar],  # type: ignore [misc, unused-ignore]
        r: _T_anyscalar | type[_T_anyscalar],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::anyscalar, r: std::anyscalar) -> std::bool
    def __lt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyscalar],  # type: ignore [misc, unused-ignore]
        r: _T_anyscalar | type[_T_anyscalar],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::anyscalar, r: std::anyscalar) -> std::bool
    def __ne__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyscalar],  # type: ignore [misc, unused-ignore]
        r: _T_anyscalar | type[_T_anyscalar],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (self, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class anyscalar(anytype, metaclass=__anyscalar_meta__):
        class __gel_reflection__:
            name = SchemaPath.from_segments('std', 'anyscalar')
            type_name = SchemaPath.from_segments('std', 'anyscalar')

if not TYPE_CHECKING:
    class anyscalar(anytype):
        __gel_type_class__: ClassVar[type] = __anyscalar_meta__

        class __gel_reflection__:
            name = SchemaPath.from_segments('std', 'anyscalar')
            type_name = SchemaPath.from_segments('std', 'anyscalar')




if TYPE_CHECKING:
    __anyenum_meta_base__ = AnyEnumMeta
if not TYPE_CHECKING:
    __anyenum_meta_base__ = type
class __anyenum_meta__(__anyscalar_meta__, __anyenum_meta_base__):  # type: ignore [misc, unused-ignore]
    # operator std::=(l: std::anyenum, r: std::anyenum) -> std::bool
    def __eq__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyenum],  # type: ignore [misc, unused-ignore]
        r: _T_anyenum | type[_T_anyenum],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (self, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::anyenum, r: std::anyenum) -> std::bool
    def __ge__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyenum],  # type: ignore [misc, unused-ignore]
        r: _T_anyenum | type[_T_anyenum],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::anyenum, r: std::anyenum) -> std::bool
    def __gt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyenum],  # type: ignore [misc, unused-ignore]
        r: _T_anyenum | type[_T_anyenum],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::anyenum, r: std::anyenum) -> std::bool
    def __le__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyenum],  # type: ignore [misc, unused-ignore]
        r: _T_anyenum | type[_T_anyenum],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::anyenum, r: std::anyenum) -> std::bool
    def __lt__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyenum],  # type: ignore [misc, unused-ignore]
        r: _T_anyenum | type[_T_anyenum],
    ) -> type[bool]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::anyenum, r: std::anyenum) -> std::bool
    def __ne__(  # type: ignore [misc, override, unused-ignore]
        self: type[_T_anyenum],  # type: ignore [misc, unused-ignore]
        r: _T_anyenum | type[_T_anyenum],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (self, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class anyenum(anyscalar, AnyEnum, metaclass=__anyenum_meta__):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anyenum')
            type_name = SchemaPath.from_segments('std', 'anyenum')
        @classmethod
        def cast(cls, expr: ExprCompatible | builtins.str,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class anyenum(anyscalar, AnyEnum):
        __gel_type_class__: ClassVar[type] = __anyenum_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anyenum')
            type_name = SchemaPath.from_segments('std', 'anyenum')

        @classmethod
        def cast(cls, expr: ExprCompatible | builtins.str,) -> type[Self]:
            match expr:
                case builtins.str():
                    expr = str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __anypoint_meta__(__anyscalar_meta__):
    pass
if TYPE_CHECKING:
    class anypoint(anyscalar, metaclass=__anypoint_meta__):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anypoint')
            type_name = SchemaPath.from_segments('std', 'anypoint')

if not TYPE_CHECKING:
    class anypoint(anyscalar):
        __gel_type_class__: ClassVar[type] = __anypoint_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anypoint')
            type_name = SchemaPath.from_segments('std', 'anypoint')




class __anyreal_meta__(__anyscalar_meta__):
    pass
if TYPE_CHECKING:
    class anyreal(anyscalar, metaclass=__anyreal_meta__):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anyreal')
            type_name = SchemaPath.from_segments('std', 'anyreal')

if not TYPE_CHECKING:
    class anyreal(anyscalar):
        __gel_type_class__: ClassVar[type] = __anyreal_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anyreal')
            type_name = SchemaPath.from_segments('std', 'anyreal')




class __bool_meta__(__anyscalar_meta__):
    # operator std::=(l: std::bool, r: std::bool) -> std::bool
    def __eq__(self, r: bool | builtins.bool | type[bool],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (bool, builtins.bool, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.bool():
                r = bool(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::bool, r: std::bool) -> std::bool
    def __ge__(self, r: bool | builtins.bool | type[bool],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bool():
                r = bool(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::bool, r: std::bool) -> std::bool
    def __gt__(self, r: bool | builtins.bool | type[bool],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bool():
                r = bool(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::bool, r: std::bool) -> std::bool
    def __le__(self, r: bool | builtins.bool | type[bool],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bool():
                r = bool(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::bool, r: std::bool) -> std::bool
    def __lt__(self, r: bool | builtins.bool | type[bool],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bool():
                r = bool(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::bool, r: std::bool) -> std::bool
    def __ne__(self, r: bool | builtins.bool | type[bool],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (bool, builtins.bool, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.bool():
                r = bool(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class bool(
        int,
        PyTypeScalar[builtins.bool],
        anyscalar,
        metaclass=__bool_meta__
    ):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'bool')
            type_name = SchemaPath.from_segments('std', 'bool')
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.bool | builtins.str,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class bool(int, PyTypeScalar[builtins.bool], anyscalar):
        __gel_type_class__: ClassVar[type] = __bool_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'bool')
            type_name = SchemaPath.from_segments('std', 'bool')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.bool | builtins.str,
        ) -> type[Self]:
            match expr:
                case builtins.bool():
                    expr = BoolLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



if TYPE_CHECKING:
    __bytes_meta_base__ = _ProtocolMeta
if not TYPE_CHECKING:
    __bytes_meta_base__ = type
class __bytes_meta__(__anyscalar_meta__, __bytes_meta_base__):
    # operator std::++(l: std::bytes, r: std::bytes) -> std::bytes
    def __add__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bytes]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bytes  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="++",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::bytes, r: std::bytes) -> std::bool
    def __eq__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (builtins.bytes, bytes, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::bytes, r: std::bytes) -> std::bool
    def __ge__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::bytes, r: tuple<std::int64, std::int64>) -> std::bytes
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(  # type: ignore [override, unused-ignore]
        self,
        r: tuple[int64, int64] | type[tuple[int64, int64]],
    ) -> type[bytes]:
        __args__: list[ExprCompatible] = [cast('ExprCompatible', r),]
        __rtype__ = bytes  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::bytes, r: std::int64) -> std::bytes
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[bytes]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bytes  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __getitem__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::bytes, r: std::bytes) -> std::bool
    def __gt__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::bytes, r: std::bytes) -> std::bool
    def __le__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::bytes, r: std::bytes) -> std::bool
    def __lt__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::bytes, r: std::bytes) -> std::bool
    def __ne__(self, r: builtins.bytes | bytes | type[bytes],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (builtins.bytes, bytes, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.bytes():
                r = bytes(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::++(l: std::bytes, r: std::bytes) -> std::bytes
    def __radd__(  # type: ignore [override, unused-ignore]
        self,
        l: builtins.bytes | bytes | type[bytes],
    ) -> type[bytes]:
        match l:
            case builtins.bytes():
                l = bytes(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = bytes  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="++",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


if TYPE_CHECKING:
    class bytes(
        builtins.bytes,
        PyTypeScalar[builtins.bytes],
        anyscalar,
        metaclass=__bytes_meta__
    ):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'bytes')
            type_name = SchemaPath.from_segments('std', 'bytes')
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.bytes | builtins.str,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class bytes(builtins.bytes, PyTypeScalar[builtins.bytes], anyscalar):
        __gel_type_class__: ClassVar[type] = __bytes_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'bytes')
            type_name = SchemaPath.from_segments('std', 'bytes')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.bytes | builtins.str,
        ) -> type[Self]:
            match expr:
                case builtins.bytes():
                    expr = BytesLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = json(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __json_meta__(__anyscalar_meta__):
    # operator std::++(l: std::json, r: std::json) -> std::json
    def __add__(self, r: builtins.str | json | type[json],) -> type[json]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = json  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="++",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::json, r: std::json) -> std::bool
    def __eq__(self, r: builtins.str | json | type[json],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (builtins.str, json, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::json, r: std::json) -> std::bool
    def __ge__(self, r: builtins.str | json | type[json],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::json, r: std::int64) -> std::json
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[json]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = json  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::json, r: tuple<std::int64, std::int64>) -> std::json
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(  # type: ignore [override, unused-ignore]
        self,
        r: tuple[int64, int64] | type[tuple[int64, int64]],
    ) -> type[json]:
        __args__: list[ExprCompatible] = [cast('ExprCompatible', r),]
        __rtype__ = json  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::json, r: std::str) -> std::json
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(self, r: builtins.str | str | type[str],) -> type[json]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = json  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __getitem__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::json, r: std::json) -> std::bool
    def __gt__(self, r: builtins.str | json | type[json],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::json, r: std::json) -> std::bool
    def __le__(self, r: builtins.str | json | type[json],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::json, r: std::json) -> std::bool
    def __lt__(self, r: builtins.str | json | type[json],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::json, r: std::json) -> std::bool
    def __ne__(self, r: builtins.str | json | type[json],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (builtins.str, json, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.str():
                r = json(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::++(l: std::json, r: std::json) -> std::json
    def __radd__(self, l: builtins.str | json | type[json],) -> type[json]:  # type: ignore [override, unused-ignore]
        match l:
            case builtins.str():
                l = json(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = json  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="++",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


if TYPE_CHECKING:
    class json(PyTypeScalar[builtins.str], anyscalar, metaclass=__json_meta__):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'json')
            type_name = SchemaPath.from_segments('std', 'json')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> builtins.str:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> builtins.str | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.str | DateDuration | RelativeDuration | time | date | datetime_.datetime | ConfigMemory | Decimal | float | int | timedelta | UUID | builtins.bytes | builtins.bool,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class json(JSONImpl, PyTypeScalar[builtins.str], anyscalar):
        __gel_type_class__: ClassVar[type] = __json_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'json')
            type_name = SchemaPath.from_segments('std', 'json')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.str | DateDuration | RelativeDuration | time | date | datetime_.datetime | ConfigMemory | Decimal | float | int | timedelta | UUID | builtins.bytes | builtins.bool,
        ) -> type[Self]:
            match expr:
                case builtins.str():
                    expr = StringLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case DateDuration():
                    expr = std_cal_shapes.date_duration(expr)
                case RelativeDuration():
                    expr = std_cal_shapes.relative_duration(expr)
                case time():
                    expr = std_cal_shapes.local_time(expr)
                case date():
                    expr = std_cal_shapes.local_date(expr)
                case datetime_.datetime():
                    expr = datetime(expr)
                case ConfigMemory():
                    expr = cfg_shapes.memory(expr)
                case Decimal():
                    expr = decimal(expr)
                case float():
                    expr = float64(expr)
                case int():
                    expr = int64(expr)
                case timedelta():
                    expr = duration(expr)
                case UUID():
                    expr = uuid(expr)
                case builtins.bytes():
                    expr = bytes(expr)
                case builtins.bool():
                    expr = bool(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __str_meta__(__anyscalar_meta__):
    # operator std::++(l: std::str, r: std::str) -> std::str
    def __add__(self, r: builtins.str | str | type[str],) -> type[str]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = str  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="++",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::str, r: std::str) -> std::bool
    def __eq__(self, r: builtins.str | str | type[str],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (builtins.str, str, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::str, r: std::str) -> std::bool
    def __ge__(self, r: builtins.str | str | type[str],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::str, r: tuple<std::int64, std::int64>) -> std::str
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(  # type: ignore [override, unused-ignore]
        self,
        r: tuple[int64, int64] | type[tuple[int64, int64]],
    ) -> type[str]:
        __args__: list[ExprCompatible] = [cast('ExprCompatible', r),]
        __rtype__ = str  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::[](l: std::str, r: std::int64) -> std::str
    @overload  # type: ignore [override, unused-ignore]
    def __getitem__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[str]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = str  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            IndexOp(
                op="[]",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __getitem__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::str, r: std::str) -> std::bool
    def __gt__(self, r: builtins.str | str | type[str],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::str, r: std::str) -> std::bool
    def __le__(self, r: builtins.str | str | type[str],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::str, r: std::str) -> std::bool
    def __lt__(self, r: builtins.str | str | type[str],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::str, r: std::str) -> std::bool
    def __ne__(self, r: builtins.str | str | type[str],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (builtins.str, str, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case builtins.str():
                r = str(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::++(l: std::str, r: std::str) -> std::str
    def __radd__(self, l: builtins.str | str | type[str],) -> type[str]:  # type: ignore [override, unused-ignore]
        match l:
            case builtins.str():
                l = str(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = str  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="++",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


if TYPE_CHECKING:
    class str(PyTypeScalar[builtins.str], anyscalar, metaclass=__str_meta__):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'str')
            type_name = SchemaPath.from_segments('std', 'str')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> builtins.str:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> builtins.str | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.str | DateDuration | RelativeDuration | time | date | datetime_.datetime | ConfigMemory | UUID | timedelta | Decimal | float | int | builtins.bool,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class str(builtins.str, PyTypeScalar[builtins.str], anyscalar):
        __gel_type_class__: ClassVar[type] = __str_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'str')
            type_name = SchemaPath.from_segments('std', 'str')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | builtins.str | DateDuration | RelativeDuration | time | date | datetime_.datetime | ConfigMemory | UUID | timedelta | Decimal | float | int | builtins.bool,
        ) -> type[Self]:
            match expr:
                case builtins.str():
                    expr = StringLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case DateDuration():
                    expr = std_cal_shapes.date_duration(expr)
                case RelativeDuration():
                    expr = std_cal_shapes.relative_duration(expr)
                case time():
                    expr = std_cal_shapes.local_time(expr)
                case date():
                    expr = std_cal_shapes.local_date(expr)
                case datetime_.datetime():
                    expr = datetime(expr)
                case ConfigMemory():
                    expr = cfg_shapes.memory(expr)
                case UUID():
                    expr = uuid(expr)
                case timedelta():
                    expr = duration(expr)
                case Decimal():
                    expr = decimal(expr)
                case float():
                    expr = float64(expr)
                case int():
                    expr = int64(expr)
                case builtins.bool():
                    expr = bool(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __uuid_meta__(__anyscalar_meta__):
    # operator std::=(l: std::uuid, r: std::uuid) -> std::bool
    def __eq__(self, r: UUID | type[uuid] | uuid,) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (UUID, uuid, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case UUID():
                r = uuid(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::uuid, r: std::uuid) -> std::bool
    def __ge__(self, r: UUID | type[uuid] | uuid,) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case UUID():
                r = uuid(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::uuid, r: std::uuid) -> std::bool
    def __gt__(self, r: UUID | type[uuid] | uuid,) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case UUID():
                r = uuid(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::uuid, r: std::uuid) -> std::bool
    def __le__(self, r: UUID | type[uuid] | uuid,) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case UUID():
                r = uuid(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::uuid, r: std::uuid) -> std::bool
    def __lt__(self, r: UUID | type[uuid] | uuid,) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case UUID():
                r = uuid(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::uuid, r: std::uuid) -> std::bool
    def __ne__(self, r: UUID | type[uuid] | uuid,) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (UUID, uuid, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case UUID():
                r = uuid(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class uuid(
        UUIDImpl,
        PyTypeScalar[UUID],
        anyscalar,
        metaclass=__uuid_meta__
    ):
        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'uuid')
            type_name = SchemaPath.from_segments('std', 'uuid')
        @classmethod
        def cast(cls, expr: ExprCompatible | builtins.str,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class uuid(UUIDImpl, PyTypeScalar[UUID], anyscalar):
        __gel_type_class__: ClassVar[type] = __uuid_meta__

        class __gel_reflection__(anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'uuid')
            type_name = SchemaPath.from_segments('std', 'uuid')

        @classmethod
        def cast(cls, expr: ExprCompatible | builtins.str,) -> type[Self]:
            match expr:
                case builtins.str():
                    expr = str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )


class Endian(anyenum):
    Little = 'Little'
    Big = 'Big'

    class __gel_reflection__(anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'Endian')
        type_name = SchemaPath.from_segments('std', 'Endian')



class JsonEmpty(anyenum):
    ReturnEmpty = 'ReturnEmpty'
    ReturnTarget = 'ReturnTarget'
    Error = 'Error'
    UseNull = 'UseNull'
    DeleteKey = 'DeleteKey'

    class __gel_reflection__(anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'JsonEmpty')
        type_name = SchemaPath.from_segments('std', 'JsonEmpty')




class __anycontiguous_meta__(__anypoint_meta__):
    pass
if TYPE_CHECKING:
    class anycontiguous(anypoint, metaclass=__anycontiguous_meta__):
        class __gel_reflection__(anypoint.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anycontiguous')
            type_name = SchemaPath.from_segments('std', 'anycontiguous')

if not TYPE_CHECKING:
    class anycontiguous(anypoint):
        __gel_type_class__: ClassVar[type] = __anycontiguous_meta__

        class __gel_reflection__(anypoint.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anycontiguous')
            type_name = SchemaPath.from_segments('std', 'anycontiguous')




class __anydiscrete_meta__(__anypoint_meta__):
    pass
if TYPE_CHECKING:
    class anydiscrete(anypoint, metaclass=__anydiscrete_meta__):
        class __gel_reflection__(anypoint.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anydiscrete')
            type_name = SchemaPath.from_segments('std', 'anydiscrete')

if not TYPE_CHECKING:
    class anydiscrete(anypoint):
        __gel_type_class__: ClassVar[type] = __anydiscrete_meta__

        class __gel_reflection__(anypoint.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anydiscrete')
            type_name = SchemaPath.from_segments('std', 'anydiscrete')




class __anyint_meta__(__anyreal_meta__):
    # operator std::=(l: std::anyint, r: std::decimal) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (Decimal, bigint, decimal, int, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::anyint, r: std::decimal) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::anyint, r: std::decimal) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::anyint, r: std::decimal) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::anyint, r: std::decimal) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::anyint, r: std::decimal) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (Decimal, bigint, decimal, int, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class anyint(anyreal, metaclass=__anyint_meta__):
        class __gel_reflection__(anyreal.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anyint')
            type_name = SchemaPath.from_segments('std', 'anyint')

if not TYPE_CHECKING:
    class anyint(anyreal):
        __gel_type_class__: ClassVar[type] = __anyint_meta__

        class __gel_reflection__(anyreal.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anyint')
            type_name = SchemaPath.from_segments('std', 'anyint')




class __anynumeric_meta__(__anyreal_meta__):
    pass
if TYPE_CHECKING:
    class anynumeric(anyreal, metaclass=__anynumeric_meta__):
        class __gel_reflection__(anyreal.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anynumeric')
            type_name = SchemaPath.from_segments('std', 'anynumeric')

if not TYPE_CHECKING:
    class anynumeric(anyreal):
        __gel_type_class__: ClassVar[type] = __anynumeric_meta__

        class __gel_reflection__(anyreal.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'anynumeric')
            type_name = SchemaPath.from_segments('std', 'anynumeric')




class __anyfloat_meta__(__anyreal_meta__, __anycontiguous_meta__):
    pass
if TYPE_CHECKING:
    class anyfloat(anyreal, anycontiguous, metaclass=__anyfloat_meta__):
        class __gel_reflection__(
            anyreal.__gel_reflection__,
            anycontiguous.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'anyfloat')
            type_name = SchemaPath.from_segments('std', 'anyfloat')

if not TYPE_CHECKING:
    class anyfloat(anyreal, anycontiguous):
        __gel_type_class__: ClassVar[type] = __anyfloat_meta__

        class __gel_reflection__(
            anyreal.__gel_reflection__,
            anycontiguous.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'anyfloat')
            type_name = SchemaPath.from_segments('std', 'anyfloat')




class __datetime_meta__(__anycontiguous_meta__):
    # operator std::+(l: std::datetime, r: std::duration) -> std::datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: duration | timedelta | type[duration],
    ) -> type[datetime]:
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::datetime, r: std::cal::relative_duration) -> std::datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | std_cal_shapes.date_duration | std_cal_shapes.relative_duration | type[std_cal_shapes.date_duration] | type[std_cal_shapes.relative_duration],
    ) -> type[datetime]:
        match r:
            case RelativeDuration():
                r = std_cal_shapes.relative_duration(r)
            case DateDuration():
                r = std_cal_shapes.date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __add__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::=(l: std::datetime, r: std::datetime) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (DateTimeLike, datetime, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::datetime, r: std::datetime) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[bool]:
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::datetime, r: std::datetime) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[bool]:
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::datetime, r: std::datetime) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[bool]:
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::datetime, r: std::datetime) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[bool]:
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::datetime, r: std::datetime) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (DateTimeLike, datetime, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::datetime, r: std::datetime) -> std::duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: DateTimeLike | datetime | type[datetime],
    ) -> type[duration]:
        match l:
            case DateTimeLike():
                l = datetime(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::datetime, r: std::duration) -> std::datetime
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: duration | timedelta | type[duration],
    ) -> type[datetime]:
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::datetime, r: std::datetime) -> std::duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[duration]:
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::datetime, r: std::cal::relative_duration) -> std::datetime
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | std_cal_shapes.date_duration | std_cal_shapes.relative_duration | type[std_cal_shapes.date_duration] | type[std_cal_shapes.relative_duration],
    ) -> type[datetime]:
        match r:
            case RelativeDuration():
                r = std_cal_shapes.relative_duration(r)
            case DateDuration():
                r = std_cal_shapes.date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __sub__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

if TYPE_CHECKING:
    class datetime(
        PyTypeScalar[datetime_.datetime],
        anycontiguous,
        metaclass=__datetime_meta__
    ):
        class __gel_reflection__(anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'datetime')
            type_name = SchemaPath.from_segments('std', 'datetime')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> datetime_.datetime:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> datetime_.datetime | type[Self]:
            ...
        @classmethod
        def cast(cls, expr: ExprCompatible | builtins.str,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class datetime(
        DateTimeImpl,
        PyTypeScalar[datetime_.datetime],
        anycontiguous
    ):
        __gel_type_class__: ClassVar[type] = __datetime_meta__

        class __gel_reflection__(anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'datetime')
            type_name = SchemaPath.from_segments('std', 'datetime')

        @classmethod
        def cast(cls, expr: ExprCompatible | builtins.str,) -> type[Self]:
            match expr:
                case builtins.str():
                    expr = str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __duration_meta__(__anycontiguous_meta__):
    # operator std::-(v: std::duration) -> std::duration
    def __neg__(self,) -> type[duration]:  # type: ignore [override, unused-ignore]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::duration, r: std::duration) -> std::duration
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: duration | timedelta | type[duration],
    ) -> type[duration]:
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::duration, r: std::datetime) -> std::datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | datetime | type[datetime],
    ) -> type[datetime]:
        match r:
            case DateTimeLike():
                r = datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::duration, r: std::cal::local_datetime) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: std_cal_shapes.local_datetime | type[std_cal_shapes.local_datetime],
    ) -> type[std_cal_shapes.local_datetime]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_cal_shapes.local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::duration, r: std::cal::local_date) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: date | std_cal_shapes.local_date | type[std_cal_shapes.local_date],
    ) -> type[std_cal_shapes.local_datetime]:
        match r:
            case date():
                r = std_cal_shapes.local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_cal_shapes.local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::duration, r: std::cal::relative_duration) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | std_cal_shapes.date_duration | std_cal_shapes.relative_duration | type[std_cal_shapes.date_duration] | type[std_cal_shapes.relative_duration],
    ) -> type[std_cal_shapes.relative_duration]:
        match r:
            case RelativeDuration():
                r = std_cal_shapes.relative_duration(r)
            case DateDuration():
                r = std_cal_shapes.date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_cal_shapes.relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::duration, r: std::cal::local_time) -> std::cal::local_time
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: std_cal_shapes.local_time | time | type[std_cal_shapes.local_time],
    ) -> type[std_cal_shapes.local_time]:
        match r:
            case time():
                r = std_cal_shapes.local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_cal_shapes.local_time  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __add__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::=(l: std::duration, r: std::duration) -> std::bool
    def __eq__(self, r: duration | timedelta | type[duration],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (duration, timedelta, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::duration, r: std::duration) -> std::bool
    def __ge__(self, r: duration | timedelta | type[duration],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::duration, r: std::duration) -> std::bool
    def __gt__(self, r: duration | timedelta | type[duration],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::duration, r: std::duration) -> std::bool
    def __le__(self, r: duration | timedelta | type[duration],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::duration, r: std::duration) -> std::bool
    def __lt__(self, r: duration | timedelta | type[duration],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::duration, r: std::duration) -> std::bool
    def __ne__(self, r: duration | timedelta | type[duration],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (duration, timedelta, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::duration, r: std::duration) -> std::duration
    def __radd__(  # type: ignore [override, unused-ignore]
        self,
        l: duration | timedelta | type[duration],
    ) -> type[duration]:
        match l:
            case timedelta():
                l = duration(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::duration, r: std::duration) -> std::duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: duration | timedelta | type[duration],
    ) -> type[duration]:
        match l:
            case timedelta():
                l = duration(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::duration, r: std::duration) -> std::duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: duration | timedelta | type[duration],
    ) -> type[duration]:
        match r:
            case timedelta():
                r = duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::duration, r: std::cal::relative_duration) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | std_cal_shapes.date_duration | std_cal_shapes.relative_duration | type[std_cal_shapes.date_duration] | type[std_cal_shapes.relative_duration],
    ) -> type[std_cal_shapes.relative_duration]:
        match r:
            case RelativeDuration():
                r = std_cal_shapes.relative_duration(r)
            case DateDuration():
                r = std_cal_shapes.date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_cal_shapes.relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __sub__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

if TYPE_CHECKING:
    class duration(
        TimeDeltaImpl,
        PyTypeScalar[timedelta],
        anycontiguous,
        metaclass=__duration_meta__
    ):
        class __gel_reflection__(anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'duration')
            type_name = SchemaPath.from_segments('std', 'duration')
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | RelativeDuration | builtins.str,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class duration(TimeDeltaImpl, PyTypeScalar[timedelta], anycontiguous):
        __gel_type_class__: ClassVar[type] = __duration_meta__

        class __gel_reflection__(anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'duration')
            type_name = SchemaPath.from_segments('std', 'duration')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | RelativeDuration | builtins.str,
        ) -> type[Self]:
            match expr:
                case RelativeDuration():
                    expr = std_cal_shapes.relative_duration(expr)
                case builtins.str():
                    expr = str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __int16_meta__(__anyint_meta__):
    # operator std::-(l: std::int16) -> std::int16
    def __neg__(self,) -> type[int16]:  # type: ignore [override, unused-ignore]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::int16) -> std::int16
    def __pos__(self,) -> type[int16]:  # type: ignore [override, unused-ignore]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::int16, r: std::int16) -> std::int16
    def __add__(self, r: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int16, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int16, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int32, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int16, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int16, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __eq__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std:://(n: std::int16, d: std::int16) -> std::int16
    def __floordiv__(self, d: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match d:
            case int():
                d = int16(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int16, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int16, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int16, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ge__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::int16, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int16, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int16, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __gt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<=(l: std::int16, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int16, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int16, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __le__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<(l: std::int16, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int16, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int16, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __lt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::%(n: std::int16, d: std::int16) -> std::int16
    def __mod__(self, d: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match d:
            case int():
                d = int16(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::int16, r: std::int16) -> std::int16
    def __mul__(self, r: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int16, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int16, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int32, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int16, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int16, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ne__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::+(l: std::int16, r: std::int16) -> std::int16
    def __radd__(self, l: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int16(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::int16, d: std::int16) -> std::int16
    def __rfloordiv__(self, n: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = int16(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::int16, d: std::int16) -> std::int16
    def __rmod__(self, n: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = int16(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::int16, r: std::int16) -> std::int16
    def __rmul__(self, l: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int16(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::int16, r: std::int16) -> std::int16
    def __rsub__(self, l: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int16(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::int16, r: std::int16) -> std::int16
    def __sub__(self, r: int | int16 | type[int16],) -> type[int16]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int16  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class int16(PyTypeScalar[int], anyint, metaclass=__int16_meta__):
        class __gel_reflection__(anyint.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'int16')
            type_name = SchemaPath.from_segments('std', 'int16')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | builtins.str | float | Decimal,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class int16(int, PyTypeScalar[int], anyint):
        __gel_type_class__: ClassVar[type] = __int16_meta__

        class __gel_reflection__(anyint.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'int16')
            type_name = SchemaPath.from_segments('std', 'int16')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | builtins.str | float | Decimal,
        ) -> type[Self]:
            match expr:
                case int():
                    expr = IntLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)
                case float():
                    expr = float64(expr)
                case Decimal():
                    expr = decimal(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __int32_meta__(__anyint_meta__, __anydiscrete_meta__):
    # operator std::-(l: std::int32) -> std::int32
    def __neg__(self,) -> type[int32]:  # type: ignore [override, unused-ignore]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::int32) -> std::int32
    def __pos__(self,) -> type[int32]:  # type: ignore [override, unused-ignore]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::int32, r: std::int32) -> std::int32
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[int32]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int32, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int32, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int32, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int16, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __eq__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std:://(n: std::int32, d: std::int32) -> std::int32
    def __floordiv__(  # type: ignore [override, unused-ignore]
        self,
        d: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[int32]:
        match d:
            case int():
                d = int32(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int32, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int32, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: float | float32 | type[float32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ge__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::int32, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int32, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: float | float32 | type[float32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __gt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<=(l: std::int32, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int32, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: float | float32 | type[float32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __le__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<(l: std::int32, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int32, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: float | float32 | type[float32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __lt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::%(n: std::int32, d: std::int32) -> std::int32
    def __mod__(  # type: ignore [override, unused-ignore]
        self,
        d: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[int32]:
        match d:
            case int():
                d = int32(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::int32, r: std::int32) -> std::int32
    def __mul__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[int32]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int32, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int32, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int32, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int16, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ne__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::+(l: std::int32, r: std::int32) -> std::int32
    def __radd__(self, l: int | int32 | type[int32],) -> type[int32]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::int32, d: std::int32) -> std::int32
    def __rfloordiv__(self, n: int | int32 | type[int32],) -> type[int32]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = int32(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::int32, d: std::int32) -> std::int32
    def __rmod__(self, n: int | int32 | type[int32],) -> type[int32]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = int32(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::int32, r: std::int32) -> std::int32
    def __rmul__(self, l: int | int32 | type[int32],) -> type[int32]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::int32, r: std::int32) -> std::int32
    def __rsub__(self, l: int | int32 | type[int32],) -> type[int32]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::int32, r: std::int32) -> std::int32
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[int32]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class int32(
        PyTypeScalar[int],
        anyint,
        anydiscrete,
        metaclass=__int32_meta__
    ):
        class __gel_reflection__(
            anyint.__gel_reflection__,
            anydiscrete.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'int32')
            type_name = SchemaPath.from_segments('std', 'int32')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | builtins.str | float | Decimal,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class int32(int, PyTypeScalar[int], anyint, anydiscrete):
        __gel_type_class__: ClassVar[type] = __int32_meta__

        class __gel_reflection__(
            anyint.__gel_reflection__,
            anydiscrete.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'int32')
            type_name = SchemaPath.from_segments('std', 'int32')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | builtins.str | float | Decimal,
        ) -> type[Self]:
            match expr:
                case int():
                    expr = IntLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)
                case float():
                    expr = float64(expr)
                case Decimal():
                    expr = decimal(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __int64_meta__(__anyint_meta__, __anydiscrete_meta__):
    # operator std::-(l: std::int64) -> std::int64
    def __neg__(self,) -> type[int64]:  # type: ignore [override, unused-ignore]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::int64) -> std::int64
    def __pos__(self,) -> type[int64]:  # type: ignore [override, unused-ignore]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::int64, r: std::int64) -> std::int64
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[int64]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int64, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int32, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::int64, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int16, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __eq__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std:://(n: std::int64, d: std::int64) -> std::int64
    def __floordiv__(  # type: ignore [override, unused-ignore]
        self,
        d: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[int64]:
        match d:
            case int():
                d = int64(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int64, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int64, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::int64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | type[float32] | type[float64],
    ) -> type[bool]:
        match r:
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ge__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::int64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int64, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int64, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::int64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | type[float32] | type[float64],
    ) -> type[bool]:
        match r:
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __gt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<=(l: std::int64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int64, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int64, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::int64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | type[float32] | type[float64],
    ) -> type[bool]:
        match r:
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __le__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<(l: std::int64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int64, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int64, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::int64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | type[float32] | type[float64],
    ) -> type[bool]:
        match r:
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __lt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::%(n: std::int64, d: std::int64) -> std::int64
    def __mod__(  # type: ignore [override, unused-ignore]
        self,
        d: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[int64]:
        match d:
            case int():
                d = int64(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::int64, r: std::int64) -> std::int64
    def __mul__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[int64]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int64 | type[int64],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int64, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int32 | type[int32],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int32, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::int64, r: std::int16) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: int | int16 | type[int16],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (int, int16, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ne__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::^(n: std::int64, p: std::int64) -> std::float64
    def __pow__(  # type: ignore [override, unused-ignore]
        self,
        p: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match p:
            case int():
                p = int64(p)
        __args__: list[ExprCompatible] = [p,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::int64, r: std::int64) -> std::int64
    def __radd__(self, l: int | int64 | type[int64],) -> type[int64]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::int64, d: std::int64) -> std::int64
    def __rfloordiv__(self, n: int | int64 | type[int64],) -> type[int64]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = int64(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::int64, d: std::int64) -> std::int64
    def __rmod__(self, n: int | int64 | type[int64],) -> type[int64]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = int64(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::int64, r: std::int64) -> std::int64
    def __rmul__(self, l: int | int64 | type[int64],) -> type[int64]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::^(n: std::int64, p: std::int64) -> std::float64
    def __rpow__(  # type: ignore [override, unused-ignore]
        self,
        n: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match n:
            case int():
                n = int64(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::int64, r: std::int64) -> std::int64
    def __rsub__(self, l: int | int64 | type[int64],) -> type[int64]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = int64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::/(l: std::int64, r: std::int64) -> std::float64
    def __rtruediv__(  # type: ignore [override, unused-ignore]
        self,
        l: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match l:
            case int():
                l = int64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::int64, r: std::int64) -> std::int64
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[int64]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = int64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::/(l: std::int64, r: std::int64) -> std::float64
    def __truediv__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class int64(
        PyTypeScalar[int],
        anyint,
        anydiscrete,
        metaclass=__int64_meta__
    ):
        class __gel_reflection__(
            anyint.__gel_reflection__,
            anydiscrete.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'int64')
            type_name = SchemaPath.from_segments('std', 'int64')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | ConfigMemory | builtins.str | float | Decimal,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class int64(int, PyTypeScalar[int], anyint, anydiscrete):
        __gel_type_class__: ClassVar[type] = __int64_meta__

        class __gel_reflection__(
            anyint.__gel_reflection__,
            anydiscrete.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'int64')
            type_name = SchemaPath.from_segments('std', 'int64')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | ConfigMemory | builtins.str | float | Decimal,
        ) -> type[Self]:
            match expr:
                case int():
                    expr = IntLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case ConfigMemory():
                    expr = cfg_shapes.memory(expr)
                case builtins.str():
                    expr = str(expr)
                case float():
                    expr = float64(expr)
                case Decimal():
                    expr = decimal(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __bigint_meta__(__anynumeric_meta__, __anyint_meta__):
    # operator std::-(l: std::bigint) -> std::bigint
    def __neg__(self,) -> type[bigint]:  # type: ignore [override, unused-ignore]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::bigint) -> std::bigint
    def __pos__(self,) -> type[bigint]:  # type: ignore [override, unused-ignore]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::bigint, r: std::bigint) -> std::bigint
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bigint]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::bigint, r: std::bigint) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (bigint, int, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std:://(n: std::bigint, d: std::bigint) -> std::bigint
    def __floordiv__(  # type: ignore [override, unused-ignore]
        self,
        d: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bigint]:
        match d:
            case int():
                d = bigint(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::bigint, r: std::bigint) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::bigint, r: std::bigint) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::bigint, r: std::bigint) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::bigint, r: std::bigint) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::%(n: std::bigint, d: std::bigint) -> std::bigint
    def __mod__(  # type: ignore [override, unused-ignore]
        self,
        d: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bigint]:
        match d:
            case int():
                d = bigint(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::bigint, r: std::bigint) -> std::bigint
    def __mul__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bigint]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::bigint, r: std::bigint) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (bigint, int, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::^(n: std::bigint, p: std::bigint) -> std::decimal
    def __pow__(  # type: ignore [override, unused-ignore]
        self,
        p: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match p:
            case int():
                p = bigint(p)
        __args__: list[ExprCompatible] = [p,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::bigint, r: std::bigint) -> std::bigint
    def __radd__(self, l: bigint | int | type[bigint],) -> type[bigint]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = bigint(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::bigint, d: std::bigint) -> std::bigint
    def __rfloordiv__(self, n: bigint | int | type[bigint],) -> type[bigint]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = bigint(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::bigint, d: std::bigint) -> std::bigint
    def __rmod__(self, n: bigint | int | type[bigint],) -> type[bigint]:  # type: ignore [override, unused-ignore]
        match n:
            case int():
                n = bigint(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::bigint, r: std::bigint) -> std::bigint
    def __rmul__(self, l: bigint | int | type[bigint],) -> type[bigint]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = bigint(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::^(n: std::bigint, p: std::bigint) -> std::decimal
    def __rpow__(  # type: ignore [override, unused-ignore]
        self,
        n: bigint | int | int | int | int16 | int32 | type[bigint] | type[int16] | type[int32],
    ) -> type[decimal]:
        match n:
            case int():
                n = bigint(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::bigint, r: std::bigint) -> std::bigint
    def __rsub__(self, l: bigint | int | type[bigint],) -> type[bigint]:  # type: ignore [override, unused-ignore]
        match l:
            case int():
                l = bigint(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::bigint, r: std::bigint) -> std::bigint
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: bigint | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[int16] | type[int32] | type[int64],
    ) -> type[bigint]:
        match r:
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bigint  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class bigint(
        PyTypeScalar[int],
        anynumeric,
        anyint,
        metaclass=__bigint_meta__
    ):
        class __gel_reflection__(
            anynumeric.__gel_reflection__,
            anyint.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'bigint')
            type_name = SchemaPath.from_segments('std', 'bigint')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> int | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | builtins.str | float | Decimal,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class bigint(int, PyTypeScalar[int], anynumeric, anyint):
        __gel_type_class__: ClassVar[type] = __bigint_meta__

        class __gel_reflection__(
            anynumeric.__gel_reflection__,
            anyint.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'bigint')
            type_name = SchemaPath.from_segments('std', 'bigint')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | int | builtins.str | float | Decimal,
        ) -> type[Self]:
            match expr:
                case int():
                    expr = IntLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)
                case float():
                    expr = float64(expr)
                case Decimal():
                    expr = decimal(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __decimal_meta__(__anynumeric_meta__, __anycontiguous_meta__):
    # operator std::-(l: std::decimal) -> std::decimal
    def __neg__(self,) -> type[decimal]:  # type: ignore [override, unused-ignore]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::decimal) -> std::decimal
    def __pos__(self,) -> type[decimal]:  # type: ignore [override, unused-ignore]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::decimal, r: std::decimal) -> std::decimal
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::decimal, r: std::decimal) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (Decimal, bigint, decimal, int, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::decimal, r: std::anyint) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(self, r: anyint | type[anyint],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (anyint, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __eq__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std:://(n: std::decimal, d: std::decimal) -> std::decimal
    def __floordiv__(  # type: ignore [override, unused-ignore]
        self,
        d: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match d:
            case Decimal():
                d = decimal(d)
            case int():
                d = bigint(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::decimal, r: std::decimal) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::decimal, r: std::anyint) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(self, r: anyint | type[anyint],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ge__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::decimal, r: std::decimal) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::decimal, r: std::anyint) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(self, r: anyint | type[anyint],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __gt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<=(l: std::decimal, r: std::decimal) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::decimal, r: std::anyint) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(self, r: anyint | type[anyint],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __le__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<(l: std::decimal, r: std::decimal) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::decimal, r: std::anyint) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(self, r: anyint | type[anyint],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __lt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::%(n: std::decimal, d: std::decimal) -> std::decimal
    def __mod__(  # type: ignore [override, unused-ignore]
        self,
        d: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match d:
            case Decimal():
                d = decimal(d)
            case int():
                d = bigint(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::decimal, r: std::decimal) -> std::decimal
    def __mul__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::decimal, r: std::decimal) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (Decimal, bigint, decimal, int, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::decimal, r: std::anyint) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(self, r: anyint | type[anyint],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (anyint, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ne__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::^(n: std::decimal, p: std::decimal) -> std::decimal
    def __pow__(  # type: ignore [override, unused-ignore]
        self,
        p: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match p:
            case Decimal():
                p = decimal(p)
            case int():
                p = bigint(p)
        __args__: list[ExprCompatible] = [p,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::decimal, r: std::decimal) -> std::decimal
    def __radd__(self, l: Decimal | decimal | type[decimal],) -> type[decimal]:  # type: ignore [override, unused-ignore]
        match l:
            case Decimal():
                l = decimal(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::decimal, d: std::decimal) -> std::decimal
    def __rfloordiv__(  # type: ignore [override, unused-ignore]
        self,
        n: Decimal | decimal | type[decimal],
    ) -> type[decimal]:
        match n:
            case Decimal():
                n = decimal(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::decimal, d: std::decimal) -> std::decimal
    def __rmod__(self, n: Decimal | decimal | type[decimal],) -> type[decimal]:  # type: ignore [override, unused-ignore]
        match n:
            case Decimal():
                n = decimal(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::decimal, r: std::decimal) -> std::decimal
    def __rmul__(self, l: Decimal | decimal | type[decimal],) -> type[decimal]:  # type: ignore [override, unused-ignore]
        match l:
            case Decimal():
                l = decimal(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::^(n: std::decimal, p: std::decimal) -> std::decimal
    def __rpow__(  # type: ignore [override, unused-ignore]
        self,
        n: Decimal | decimal | int | int | int16 | int32 | type[decimal] | type[int16] | type[int32],
    ) -> type[decimal]:
        match n:
            case Decimal():
                n = decimal(n)
            case int():
                n = int32(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::decimal, r: std::decimal) -> std::decimal
    def __rsub__(self, l: Decimal | decimal | type[decimal],) -> type[decimal]:  # type: ignore [override, unused-ignore]
        match l:
            case Decimal():
                l = decimal(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::/(l: std::decimal, r: std::decimal) -> std::decimal
    def __rtruediv__(  # type: ignore [override, unused-ignore]
        self,
        l: Decimal | bigint | decimal | int | int | int | int16 | int32 | type[bigint] | type[decimal] | type[int16] | type[int32],
    ) -> type[decimal]:
        match l:
            case Decimal():
                l = decimal(l)
            case int():
                l = bigint(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::decimal, r: std::decimal) -> std::decimal
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::/(l: std::decimal, r: std::decimal) -> std::decimal
    def __truediv__(  # type: ignore [override, unused-ignore]
        self,
        r: Decimal | bigint | decimal | int | int | int | int | int16 | int32 | int64 | type[bigint] | type[decimal] | type[int16] | type[int32] | type[int64],
    ) -> type[decimal]:
        match r:
            case Decimal():
                r = decimal(r)
            case int():
                r = bigint(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = decimal  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class decimal(
        Decimal,
        PyTypeScalar[Decimal],
        anynumeric,
        anycontiguous,
        metaclass=__decimal_meta__
    ):
        class __gel_reflection__(
            anynumeric.__gel_reflection__,
            anycontiguous.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'decimal')
            type_name = SchemaPath.from_segments('std', 'decimal')
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | Decimal | builtins.str | float | int,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class decimal(Decimal, PyTypeScalar[Decimal], anynumeric, anycontiguous):
        __gel_type_class__: ClassVar[type] = __decimal_meta__

        class __gel_reflection__(
            anynumeric.__gel_reflection__,
            anycontiguous.__gel_reflection__
        ):
            name = SchemaPath.from_segments('std', 'decimal')
            type_name = SchemaPath.from_segments('std', 'decimal')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | Decimal | builtins.str | float | int,
        ) -> type[Self]:
            match expr:
                case Decimal():
                    expr = DecimalLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)
                case float():
                    expr = float64(expr)
                case int():
                    expr = bigint(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __float32_meta__(__anyfloat_meta__):
    # operator std::-(l: std::float32) -> std::float32
    def __neg__(self,) -> type[float32]:  # type: ignore [override, unused-ignore]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::float32) -> std::float32
    def __pos__(self,) -> type[float32]:  # type: ignore [override, unused-ignore]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::float32, r: std::float32) -> std::float32
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::float32, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int | int16 | int32 | int64 | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float64, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::float32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float32, int, int16, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __eq__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std:://(n: std::float32, d: std::float32) -> std::float32
    def __floordiv__(  # type: ignore [override, unused-ignore]
        self,
        d: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match d:
            case float():
                d = float32(d)
            case int():
                d = int16(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::float32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::float32, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int64 | type[float64] | type[int16] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::float32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ge__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::float32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::float32, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int64 | type[float64] | type[int16] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::float32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __gt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<=(l: std::float32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::float32, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int64 | type[float64] | type[int16] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::float32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __le__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<(l: std::float32, r: std::int32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int16 | int32 | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::float32, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int64 | type[float64] | type[int16] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::float32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __lt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::%(n: std::float32, d: std::float32) -> std::float32
    def __mod__(  # type: ignore [override, unused-ignore]
        self,
        d: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match d:
            case float():
                d = float32(d)
            case int():
                d = int16(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::float32, r: std::float32) -> std::float32
    def __mul__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::float32, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int | int16 | int32 | int64 | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float64, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::float32, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float32, int, int16, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ne__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::^(n: std::float32, p: std::float32) -> std::float32
    def __pow__(  # type: ignore [override, unused-ignore]
        self,
        p: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match p:
            case float():
                p = float32(p)
            case int():
                p = int16(p)
        __args__: list[ExprCompatible] = [p,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::float32, r: std::float32) -> std::float32
    def __radd__(self, l: float | float32 | type[float32],) -> type[float32]:  # type: ignore [override, unused-ignore]
        match l:
            case float():
                l = float32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::float32, d: std::float32) -> std::float32
    def __rfloordiv__(  # type: ignore [override, unused-ignore]
        self,
        n: float | float32 | type[float32],
    ) -> type[float32]:
        match n:
            case float():
                n = float32(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::float32, d: std::float32) -> std::float32
    def __rmod__(self, n: float | float32 | type[float32],) -> type[float32]:  # type: ignore [override, unused-ignore]
        match n:
            case float():
                n = float32(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::float32, r: std::float32) -> std::float32
    def __rmul__(self, l: float | float32 | type[float32],) -> type[float32]:  # type: ignore [override, unused-ignore]
        match l:
            case float():
                l = float32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::^(n: std::float32, p: std::float32) -> std::float32
    def __rpow__(  # type: ignore [override, unused-ignore]
        self,
        n: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match n:
            case float():
                n = float32(n)
            case int():
                n = int16(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::float32, r: std::float32) -> std::float32
    def __rsub__(self, l: float | float32 | type[float32],) -> type[float32]:  # type: ignore [override, unused-ignore]
        match l:
            case float():
                l = float32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::/(l: std::float32, r: std::float32) -> std::float32
    def __rtruediv__(  # type: ignore [override, unused-ignore]
        self,
        l: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match l:
            case float():
                l = float32(l)
            case int():
                l = int16(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::float32, r: std::float32) -> std::float32
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::/(l: std::float32, r: std::float32) -> std::float32
    def __truediv__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[float32]:
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float32  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class float32(PyTypeScalar[float], anyfloat, metaclass=__float32_meta__):
        class __gel_reflection__(anyfloat.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'float32')
            type_name = SchemaPath.from_segments('std', 'float32')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> float:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> float | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | float | builtins.str | Decimal | int,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class float32(float, PyTypeScalar[float], anyfloat):
        __gel_type_class__: ClassVar[type] = __float32_meta__

        class __gel_reflection__(anyfloat.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'float32')
            type_name = SchemaPath.from_segments('std', 'float32')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | float | builtins.str | Decimal | int,
        ) -> type[Self]:
            match expr:
                case float():
                    expr = FloatLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)
                case Decimal():
                    expr = decimal(expr)
                case int():
                    expr = int64(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __float64_meta__(__anyfloat_meta__):
    # operator std::-(l: std::float64) -> std::float64
    def __neg__(self,) -> type[float64]:  # type: ignore [override, unused-ignore]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::float64) -> std::float64
    def __pos__(self,) -> type[float64]:  # type: ignore [override, unused-ignore]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::float64, r: std::float64) -> std::float64
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::float64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int | int16 | int32 | int64 | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float64, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::=(l: std::float64, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float32, int, int16, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __eq__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std:://(n: std::float64, d: std::float64) -> std::float64
    def __floordiv__(  # type: ignore [override, unused-ignore]
        self,
        d: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match d:
            case float():
                d = float64(d)
            case int():
                d = int64(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::float64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::float64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int32 | type[float64] | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::float64, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ge__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::>(l: std::float64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::float64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int32 | type[float64] | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::float64, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __gt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<=(l: std::float64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::float64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int32 | type[float64] | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::float64, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __le__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::<(l: std::float64, r: std::int64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: int | int | int | int16 | int32 | int64 | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        match r:
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::float64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int16 | int32 | type[float64] | type[int16] | type[int32],
    ) -> type[bool]:
        match r:
            case int():
                r = int32(r)
            case float():
                r = float64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::float64, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        match r:
            case int():
                r = int16(r)
            case float():
                r = float32(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __lt__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::%(n: std::float64, d: std::float64) -> std::float64
    def __mod__(  # type: ignore [override, unused-ignore]
        self,
        d: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match d:
            case float():
                d = float64(d)
            case int():
                d = int64(d)
        __args__: list[ExprCompatible] = [d,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::*(l: std::float64, r: std::float64) -> std::float64
    def __mul__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::float64, r: std::float64) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float64 | int | int | int | int16 | int32 | int64 | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float64, int, int, int, int16, int32, int64, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::float64, r: std::float32) -> std::bool
    @overload  # type: ignore [override, unused-ignore]
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float32 | int | int16 | type[float32] | type[int16],
    ) -> type[bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (float, float32, int, int16, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case float():
                r = float32(r)
            case int():
                r = int16(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    @dispatch_overload
    def __ne__(self, *args: Any, **kwargs: Any,) -> Any:
        pass

    # operator std::^(n: std::float64, p: std::float64) -> std::float64
    def __pow__(  # type: ignore [override, unused-ignore]
        self,
        p: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match p:
            case float():
                p = float64(p)
            case int():
                p = int64(p)
        __args__: list[ExprCompatible] = [p,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::float64, r: std::float64) -> std::float64
    def __radd__(self, l: float | float64 | type[float64],) -> type[float64]:  # type: ignore [override, unused-ignore]
        match l:
            case float():
                l = float64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std:://(n: std::float64, d: std::float64) -> std::float64
    def __rfloordiv__(  # type: ignore [override, unused-ignore]
        self,
        n: float | float64 | type[float64],
    ) -> type[float64]:
        match n:
            case float():
                n = float64(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="//",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::%(n: std::float64, d: std::float64) -> std::float64
    def __rmod__(self, n: float | float64 | type[float64],) -> type[float64]:  # type: ignore [override, unused-ignore]
        match n:
            case float():
                n = float64(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="%",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::*(l: std::float64, r: std::float64) -> std::float64
    def __rmul__(self, l: float | float64 | type[float64],) -> type[float64]:  # type: ignore [override, unused-ignore]
        match l:
            case float():
                l = float64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="*",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::^(n: std::float64, p: std::float64) -> std::float64
    def __rpow__(  # type: ignore [override, unused-ignore]
        self,
        n: float | float64 | int | int | int16 | int32 | type[float64] | type[int16] | type[int32],
    ) -> type[float64]:
        match n:
            case float():
                n = float64(n)
            case int():
                n = int32(n)
        __args__: list[ExprCompatible] = [n,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="^",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::float64, r: std::float64) -> std::float64
    def __rsub__(self, l: float | float64 | type[float64],) -> type[float64]:  # type: ignore [override, unused-ignore]
        match l:
            case float():
                l = float64(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::/(l: std::float64, r: std::float64) -> std::float64
    def __rtruediv__(  # type: ignore [override, unused-ignore]
        self,
        l: float | float64 | int | int | int16 | int32 | type[float64] | type[int16] | type[int32],
    ) -> type[float64]:
        match l:
            case float():
                l = float64(l)
            case int():
                l = int32(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::float64, r: std::float64) -> std::float64
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::/(l: std::float64, r: std::float64) -> std::float64
    def __truediv__(  # type: ignore [override, unused-ignore]
        self,
        r: float | float | float32 | float64 | int | int | int | int16 | int32 | int64 | type[float32] | type[float64] | type[int16] | type[int32] | type[int64],
    ) -> type[float64]:
        match r:
            case float():
                r = float64(r)
            case int():
                r = int64(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = float64  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="/",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    class float64(PyTypeScalar[float], anyfloat, metaclass=__float64_meta__):
        class __gel_reflection__(anyfloat.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'float64')
            type_name = SchemaPath.from_segments('std', 'float64')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> float:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> float | type[Self]:
            ...
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | float | builtins.str | Decimal | int,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class float64(float, PyTypeScalar[float], anyfloat):
        __gel_type_class__: ClassVar[type] = __float64_meta__

        class __gel_reflection__(anyfloat.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'float64')
            type_name = SchemaPath.from_segments('std', 'float64')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | float | builtins.str | Decimal | int,
        ) -> type[Self]:
            match expr:
                case float():
                    expr = FloatLiteral(val=expr,type_=cls.__gel_reflection__.type_name,)
                case builtins.str():
                    expr = str(expr)
                case Decimal():
                    expr = decimal(expr)
                case int():
                    expr = int64(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __sequence_meta__(__int64_meta__):
    pass
if TYPE_CHECKING:
    class sequence(int64, metaclass=__sequence_meta__):
        class __gel_reflection__(int64.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'sequence')
            type_name = SchemaPath.from_segments('std', 'sequence')

if not TYPE_CHECKING:
    class sequence(int64):
        __gel_type_class__: ClassVar[type] = __sequence_meta__

        class __gel_reflection__(int64.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'sequence')
            type_name = SchemaPath.from_segments('std', 'sequence')





#
# type std::BaseObject
#
class __BaseObject_base_shape__(GelObjectTypeMetadata):
    class __gel_reflection__(anyobject.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'BaseObject')
        type_name = SchemaPath.from_segments('std', 'BaseObject')
        abstract = True
        @LazyClassProperty["dict[builtins.str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[builtins.str, GelPointerReflection]:
            my_ptrs: dict[builtins.str, GelPointerReflection] = {
                '__type__': GelPointerReflection(
                    name='__type__',
                    type=SchemaPath.from_segments('schema', 'ObjectType'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=True,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'id': GelPointerReflection(
                    name='id',
                    type=SchemaPath.from_segments('std', 'uuid'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=True,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return my_ptrs

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='std::BaseObject',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __BaseObject_default_shape__(__BaseObject_base_shape__):
    class __defs__:
        __type__ = TypeAliasType('__type__', 'schema_shapes.ObjectType')
        id = TypeAliasType('id', 'uuid')


class __BaseObject_backlinks__(GelObjectBacklinksModel):
    class __gel_reflection__(GelObjectBacklinksModel.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'BaseObject')
        type_name = SchemaPath.from_segments('std', 'BaseObject')
        @LazyClassProperty["dict[builtins.str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[builtins.str, GelPointerReflection]:
            my_ptrs: dict[builtins.str, GelPointerReflection] = {}
            return my_ptrs


class __BaseObject_ops__(__anyobject_meta__):
    # operator std::=(l: std::BaseObject, r: std::BaseObject) -> std::bool
    def __eq__(self, r: type[std.BaseObject],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::BaseObject, r: std::BaseObject) -> std::bool
    def __ge__(self, r: type[std.BaseObject],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::BaseObject, r: std::BaseObject) -> std::bool
    def __gt__(self, r: type[std.BaseObject],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::BaseObject, r: std::BaseObject) -> std::bool
    def __le__(self, r: type[std.BaseObject],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::BaseObject, r: std::BaseObject) -> std::bool
    def __lt__(self, r: type[std.BaseObject],) -> type[bool]:  # type: ignore [override, unused-ignore]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::BaseObject, r: std::BaseObject) -> std::bool
    def __ne__(self, r: type[std.BaseObject],) -> type[bool]:  # type: ignore [override, unused-ignore]
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


if TYPE_CHECKING:
    __BaseObject_meta__ = __BaseObject_ops__
if not TYPE_CHECKING:
    __BaseObject_meta__ = __anyobject_meta__
class BaseObject(
    __BaseObject_default_shape__,
    anyobject,
    metaclass=__BaseObject_meta__,
    __gel_shape__="RequiredId"
):
    if not TYPE_CHECKING:
        __gel_type_class__ = __BaseObject_ops__
    id: uuid
    __backlinks__: GelObjectBacklinksModelDescriptor[__BaseObject_backlinks__] = GelObjectBacklinksModelDescriptor[__BaseObject_backlinks__]()

    __gel_is_canonical__ = True
    tname__: Literal["std::BaseObject"] = Field("std::BaseObject", alias="__tname__")

    if TYPE_CHECKING:
        def __init__(self, /,) -> None:
            """Create a new std::BaseObject object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update std::BaseObject instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: builtins.bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[uuid] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch std::BaseObject instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[bool]],
            id: UUID | type[uuid] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch std::BaseObject instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str, EmptyDirection | builtins.str],
            id: Direction | builtins.str | builtins.str | builtins.bool | builtins.tuple[Direction | builtins.str, EmptyDirection | builtins.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...

        @classmethod
        def limit(cls, value: type[int64] | int,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Limit selection to a set number of entries."""
            ...

        @classmethod
        def offset(cls, value: type[int64] | int,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Start selection from a specific offset."""
            ...


    class __links__(LinkClassNamespace):
        pass

    class __shapes__:
        class Base(
            __BaseObject_default_shape__,
            GelObjectModel,
            metaclass=__BaseObject_meta__,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                def __init__(self, /,) -> None:
                    """Create a new std::BaseObject object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update std::BaseObject instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: builtins.bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[uuid] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch std::BaseObject instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[bool]],
                    id: UUID | type[uuid] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch std::BaseObject instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str, EmptyDirection | builtins.str],
                    id: Direction | builtins.str | builtins.str | builtins.bool | builtins.tuple[Direction | builtins.str, EmptyDirection | builtins.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

                @classmethod
                def limit(cls, value: type[int64] | int,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Limit selection to a set number of entries."""
                    ...

                @classmethod
                def offset(cls, value: type[int64] | int,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Start selection from a specific offset."""
                    ...

        class NoId(Base, metaclass=__BaseObject_meta__, __gel_shape__="NoId"):
            @computed_field  # type: ignore [prop-decorator, unused-ignore]
            @property
            def id(self,) -> uuid:
                try:
                    return self.__dict__["id"]  # type: ignore [no-any-return]
                except KeyError:
                    raise AttributeError("id") from None
        class OptionalId(
            Base,
            metaclass=__BaseObject_meta__,
            __gel_shape__="OptionalId"
        ):
            id: OptionalProperty[uuid, UUID]
        class RequiredId(
            Base,
            metaclass=__BaseObject_meta__,
            __gel_shape__="RequiredId"
        ):
            id: uuid
        class RequiredProps(Base, __gel_shape__="RequiredProps"):
            pass

        class PropsAsDeclared(Base, __gel_shape__="PropsAsDeclared"):
            pass

        class PropsAsOptional(Base, __gel_shape__="PropsAsOptional"):
            pass

        class RequiredLinks(Base, __gel_shape__="RequiredLinks"):
            pass

        class LinksAsDeclared(Base, __gel_shape__="LinksAsDeclared"):
            pass

        class LinksAsOptional(Base, __gel_shape__="LinksAsOptional"):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            metaclass=__BaseObject_meta__,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            metaclass=__BaseObject_meta__,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            metaclass=__BaseObject_meta__,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    BaseObject.__shapes__.RequiredId = BaseObject



#
# type std::FreeObject
#
class __FreeObject_base_shape__(GelObjectTypeMetadata):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(anyobject.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'FreeObject')
        type_name = SchemaPath.from_segments('std', 'FreeObject')
        abstract = False
        @LazyClassProperty["dict[builtins.str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[builtins.str, GelPointerReflection]:
            my_ptrs: dict[builtins.str, GelPointerReflection] = {}
            return my_ptrs

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='std::FreeObject',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __FreeObject_default_shape__(__FreeObject_base_shape__):
    class __defs__:
        pass


class __FreeObject_ops__(__anyobject_meta__):
    pass
if TYPE_CHECKING:
    __FreeObject_meta__ = __FreeObject_ops__
if not TYPE_CHECKING:
    __FreeObject_meta__ = __anyobject_meta__
class FreeObject(
    __FreeObject_default_shape__,
    anyobject,
    metaclass=__FreeObject_meta__,
    __gel_shape__="RequiredId"
):
    if not TYPE_CHECKING:
        __gel_type_class__ = __FreeObject_ops__
    __gel_is_canonical__ = True
    tname__: Literal["std::FreeObject"] = Field("std::FreeObject", alias="__tname__")

    if TYPE_CHECKING:
        def __init__(self,) -> None:
            """Create a new std::FreeObject object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update std::FreeObject instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch std::FreeObject instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[bool]],
        ) -> type[Self]:
            """Fetch std::FreeObject instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str, EmptyDirection | builtins.str],
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(LinkClassNamespace):
        pass

    class __shapes__:
        class Base(
            __FreeObject_default_shape__,
            GelObjectModel,
            metaclass=__FreeObject_meta__,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                def __init__(self,) -> None:
                    """Create a new std::FreeObject object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update std::FreeObject instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch std::FreeObject instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[bool]],
                ) -> type[Self]:
                    """Fetch std::FreeObject instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str, EmptyDirection | builtins.str],
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, metaclass=__FreeObject_meta__, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            metaclass=__FreeObject_meta__,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            metaclass=__FreeObject_meta__,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(Base, __gel_shape__="RequiredProps"):
            pass

        class PropsAsDeclared(Base, __gel_shape__="PropsAsDeclared"):
            pass

        class PropsAsOptional(Base, __gel_shape__="PropsAsOptional"):
            pass

        class RequiredLinks(Base, __gel_shape__="RequiredLinks"):
            pass

        class LinksAsDeclared(Base, __gel_shape__="LinksAsDeclared"):
            pass

        class LinksAsOptional(Base, __gel_shape__="LinksAsOptional"):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            metaclass=__FreeObject_meta__,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            metaclass=__FreeObject_meta__,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            metaclass=__FreeObject_meta__,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    FreeObject.__shapes__.RequiredId = FreeObject



#
# type std::Object
#
class __Object_base_shape__(__BaseObject_base_shape__):
    class __gel_reflection__(__BaseObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'Object')
        type_name = SchemaPath.from_segments('std', 'Object')
        abstract = True
        @LazyClassProperty["dict[builtins.str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[builtins.str, GelPointerReflection]:
            my_ptrs: dict[builtins.str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __BaseObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='std::Object',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __Object_default_shape__(
    __BaseObject_default_shape__,
    __Object_base_shape__
):
    class __defs__(__BaseObject_default_shape__.__defs__):
        pass


class __Object_backlinks__(__BaseObject_backlinks__):
    class __gel_reflection__(__BaseObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'Object')
        type_name = SchemaPath.from_segments('std', 'Object')
        @LazyClassProperty["dict[builtins.str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[builtins.str, GelPointerReflection]:
            my_ptrs: dict[builtins.str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __BaseObject_backlinks__.__gel_reflection__.pointers
            )


class Object(__Object_default_shape__, BaseObject, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Object_backlinks__] = GelObjectBacklinksModelDescriptor[__Object_backlinks__]()

    __gel_is_canonical__ = True
    tname__: Literal["std::Object"] = Field("std::Object", alias="__tname__")

    if TYPE_CHECKING:
        def __init__(self, /,) -> None:
            """Create a new std::Object object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update std::Object instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: builtins.bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[uuid] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch std::Object instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[bool]],
            id: UUID | type[uuid] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch std::Object instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str, EmptyDirection | builtins.str],
            id: Direction | builtins.str | builtins.str | builtins.bool | builtins.tuple[Direction | builtins.str, EmptyDirection | builtins.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(BaseObject.__links__):
        pass

    class __shapes__(BaseObject.__shapes__):
        class Base(
            __Object_default_shape__,
            BaseObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                def __init__(self, /,) -> None:
                    """Create a new std::Object object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update std::Object instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: builtins.bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[uuid] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch std::Object instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[bool]],
                    id: UUID | type[uuid] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch std::Object instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str] | builtins.tuple[Callable[[type[Self]], ExprCompatible], Direction | builtins.str, EmptyDirection | builtins.str],
                    id: Direction | builtins.str | builtins.str | builtins.bool | builtins.tuple[Direction | builtins.str, EmptyDirection | builtins.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, BaseObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            BaseObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            BaseObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            BaseObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            BaseObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            BaseObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            BaseObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            BaseObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            BaseObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            BaseObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            BaseObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            BaseObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Object.__shapes__.RequiredId = Object



from .. import schema as schema_shapes  # noqa: E402 F403


__all__ = (
    'BaseObject',
    'FreeObject',
    'Object',
    '__BaseObject_backlinks__',
    '__BaseObject_base_shape__',
    '__BaseObject_default_shape__',
    '__FreeObject_base_shape__',
    '__FreeObject_default_shape__',
    '__Object_backlinks__',
    '__Object_base_shape__',
    '__Object_default_shape__',
    'anyenum',
    'anynamedtuple',
    'anyobject',
    'anytuple',
    'anytype',
    'array',
    'for_',
    'multirange',
    'range',
    'tuple',
)
