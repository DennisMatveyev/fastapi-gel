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

from datetime import date, datetime, time, timedelta
from typing import TYPE_CHECKING, Any, cast
from typing_extensions import Self, overload

from gel import DateDuration, RelativeDuration
from gel.models.pydantic import (
    OPERAND_IS_ALIAS,
    AnnotatedExpr,
    BaseAlias,
    CastOp,
    DateImpl,
    DateTimeImpl,
    DateTimeLike,
    ExprCompatible,
    InfixOp,
    ParametricTypeName,
    PyTypeScalar,
    SchemaPath,
    TimeImpl,
    UnaryOp,
    Unspecified,
    dispatch_overload
)

from .. import std as std_shapes

if TYPE_CHECKING:

    from typing import ClassVar



class __date_duration_meta__(std_shapes.__anyscalar_meta__):
    # operator std::+(l: std::cal::date_duration, r: std::cal::local_date) -> std::cal::local_date
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[local_date]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_date  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::date_duration, r: std::cal::date_duration) -> std::cal::date_duration
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | date_duration | type[date_duration],
    ) -> type[date_duration]:
        match r:
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = date_duration  # type: ignore [valid-type, unused-ignore]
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

    # operator std::+(l: std::cal::date_duration, r: std::cal::date_duration) -> std::cal::date_duration
    def __radd__(  # type: ignore [override, unused-ignore]
        self,
        l: DateDuration | date_duration | type[date_duration],
    ) -> type[date_duration]:
        match l:
            case DateDuration():
                l = date_duration(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = date_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::date_duration, r: std::cal::date_duration) -> std::cal::date_duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: DateDuration | date_duration | type[date_duration],
    ) -> type[date_duration]:
        match l:
            case DateDuration():
                l = date_duration(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = date_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::date_duration, r: std::cal::date_duration) -> std::cal::date_duration
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | date_duration | type[date_duration],
    ) -> type[date_duration]:
        match r:
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = date_duration  # type: ignore [valid-type, unused-ignore]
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
    class date_duration(
        DateDuration,
        PyTypeScalar[DateDuration],
        std_shapes.anyscalar,
        metaclass=__date_duration_meta__
    ):
        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'date_duration')
            type_name = SchemaPath.from_segments('std', 'cal', 'date_duration')
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | RelativeDuration | str,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class date_duration(
        DateDuration,
        PyTypeScalar[DateDuration],
        std_shapes.anyscalar
    ):
        __gel_type_class__: ClassVar[type] = __date_duration_meta__

        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'date_duration')
            type_name = SchemaPath.from_segments('std', 'cal', 'date_duration')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | RelativeDuration | str,
        ) -> type[Self]:
            match expr:
                case RelativeDuration():
                    expr = relative_duration(expr)
                case str():
                    expr = std_shapes.str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __local_date_meta__(std_shapes.__anydiscrete_meta__):
    # operator std::+(l: std::cal::local_date, r: std::duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[local_datetime]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::local_date, r: std::cal::relative_duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: RelativeDuration | relative_duration | type[relative_duration],
    ) -> type[local_datetime]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::local_date, r: std::cal::date_duration) -> std::cal::local_date
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | date_duration | type[date_duration],
    ) -> type[local_date]:
        match r:
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_date  # type: ignore [valid-type, unused-ignore]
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

    # operator std::=(l: std::cal::local_date, r: std::cal::local_date) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (date, local_date, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::cal::local_date, r: std::cal::local_date) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[std_shapes.bool]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::cal::local_date, r: std::cal::local_date) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[std_shapes.bool]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::cal::local_date, r: std::cal::local_date) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[std_shapes.bool]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::cal::local_date, r: std::cal::local_date) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[std_shapes.bool]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::cal::local_date, r: std::cal::local_date) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (date, local_date, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_date, r: std::cal::local_date) -> std::cal::date_duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: date | local_date | type[local_date],
    ) -> type[date_duration]:
        match l:
            case date():
                l = local_date(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = date_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::local_date, r: std::duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[local_datetime]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_date, r: std::cal::local_date) -> std::cal::date_duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[date_duration]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = date_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_date, r: std::cal::relative_duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: RelativeDuration | relative_duration | type[relative_duration],
    ) -> type[local_datetime]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_date, r: std::cal::date_duration) -> std::cal::local_date
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | date_duration | type[date_duration],
    ) -> type[local_date]:
        match r:
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_date  # type: ignore [valid-type, unused-ignore]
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
    class local_date(
        DateImpl,
        PyTypeScalar[date],
        std_shapes.anydiscrete,
        metaclass=__local_date_meta__
    ):
        class __gel_reflection__(std_shapes.anydiscrete.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'local_date')
            type_name = SchemaPath.from_segments('std', 'cal', 'local_date')
        @classmethod
        def cast(cls, expr: ExprCompatible | str | datetime,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class local_date(DateImpl, PyTypeScalar[date], std_shapes.anydiscrete):
        __gel_type_class__: ClassVar[type] = __local_date_meta__

        class __gel_reflection__(std_shapes.anydiscrete.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'local_date')
            type_name = SchemaPath.from_segments('std', 'cal', 'local_date')

        @classmethod
        def cast(cls, expr: ExprCompatible | str | datetime,) -> type[Self]:
            match expr:
                case str():
                    expr = std_shapes.str(expr)
                case datetime():
                    expr = local_datetime(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __local_datetime_meta__(std_shapes.__anycontiguous_meta__):
    # operator std::+(l: std::cal::local_datetime, r: std::duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[local_datetime]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::local_datetime, r: std::cal::relative_duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[local_datetime]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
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

    # operator std::=(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (DateTimeLike, date, local_date, local_datetime, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[std_shapes.bool]:
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[std_shapes.bool]:
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[std_shapes.bool]:
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[std_shapes.bool]:
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (DateTimeLike, date, local_date, local_datetime, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::cal::relative_duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: DateTimeLike | local_datetime | type[local_datetime],
    ) -> type[relative_duration]:
        match l:
            case DateTimeLike():
                l = local_datetime(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::local_datetime, r: std::duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[local_datetime]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_datetime, r: std::cal::local_datetime) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | date | local_date | local_datetime | type[local_date] | type[local_datetime],
    ) -> type[relative_duration]:
        match r:
            case DateTimeLike():
                r = local_datetime(r)
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_datetime, r: std::cal::relative_duration) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[local_datetime]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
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
    class local_datetime(
        PyTypeScalar[datetime],
        std_shapes.anycontiguous,
        metaclass=__local_datetime_meta__
    ):
        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'local_datetime')
            type_name = SchemaPath.from_segments('std', 'cal', 'local_datetime')
        @overload  # type: ignore [override, unused-ignore]
        def __get__(self, instance: None, owner: type[Any], /,) -> type[Self]:  # type: ignore [override, unused-ignore]
            ...
        @overload
        def __get__(
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> datetime:
            ...
        def __get__(  # type: ignore [override, unused-ignore]
            self,
            instance: Any,
            owner: type[Any] | None = None,
            /,
        ) -> datetime | type[Self]:
            ...
        @classmethod
        def cast(cls, expr: ExprCompatible | str | date,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class local_datetime(
        DateTimeImpl,
        PyTypeScalar[datetime],
        std_shapes.anycontiguous
    ):
        __gel_type_class__: ClassVar[type] = __local_datetime_meta__

        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'local_datetime')
            type_name = SchemaPath.from_segments('std', 'cal', 'local_datetime')

        @classmethod
        def cast(cls, expr: ExprCompatible | str | date,) -> type[Self]:
            match expr:
                case str():
                    expr = std_shapes.str(expr)
                case date():
                    expr = local_date(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __local_time_meta__(std_shapes.__anyscalar_meta__):
    # operator std::+(l: std::cal::local_time, r: std::duration) -> std::cal::local_time
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[local_time]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_time  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::local_time, r: std::cal::relative_duration) -> std::cal::local_time
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[local_time]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_time  # type: ignore [valid-type, unused-ignore]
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

    # operator std::=(l: std::cal::local_time, r: std::cal::local_time) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (local_time, time, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::cal::local_time, r: std::cal::local_time) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[std_shapes.bool]:
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::cal::local_time, r: std::cal::local_time) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[std_shapes.bool]:
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::cal::local_time, r: std::cal::local_time) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[std_shapes.bool]:
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::cal::local_time, r: std::cal::local_time) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[std_shapes.bool]:
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::cal::local_time, r: std::cal::local_time) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (local_time, time, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_time, r: std::cal::local_time) -> std::cal::relative_duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: local_time | time | type[local_time],
    ) -> type[relative_duration]:
        match l:
            case time():
                l = local_time(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::local_time, r: std::duration) -> std::cal::local_time
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[local_time]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_time  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_time, r: std::cal::relative_duration) -> std::cal::local_time
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[local_time]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_time  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::local_time, r: std::cal::local_time) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[relative_duration]:
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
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
    class local_time(
        TimeImpl,
        PyTypeScalar[time],
        std_shapes.anyscalar,
        metaclass=__local_time_meta__
    ):
        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'local_time')
            type_name = SchemaPath.from_segments('std', 'cal', 'local_time')
        @classmethod
        def cast(cls, expr: ExprCompatible | str | datetime,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class local_time(TimeImpl, PyTypeScalar[time], std_shapes.anyscalar):
        __gel_type_class__: ClassVar[type] = __local_time_meta__

        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'local_time')
            type_name = SchemaPath.from_segments('std', 'cal', 'local_time')

        @classmethod
        def cast(cls, expr: ExprCompatible | str | datetime,) -> type[Self]:
            match expr:
                case str():
                    expr = std_shapes.str(expr)
                case datetime():
                    expr = local_datetime(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )



class __relative_duration_meta__(std_shapes.__anyscalar_meta__):
    # operator std::-(v: std::cal::relative_duration) -> std::cal::relative_duration
    def __neg__(self,) -> type[relative_duration]:  # type: ignore [override, unused-ignore]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            UnaryOp(
                expr=self,
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::duration) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[relative_duration]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::datetime) -> std::datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateTimeLike | std_shapes.datetime | type[std_shapes.datetime],
    ) -> type[std_shapes.datetime]:
        match r:
            case DateTimeLike():
                r = std_shapes.datetime(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::cal::local_datetime) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: local_datetime | type[local_datetime],
    ) -> type[local_datetime]:
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::cal::local_date) -> std::cal::local_datetime
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: date | local_date | type[local_date],
    ) -> type[local_datetime]:
        match r:
            case date():
                r = local_date(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_datetime  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[relative_duration]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::cal::local_time) -> std::cal::local_time
    @overload  # type: ignore [override, unused-ignore]
    def __add__(  # type: ignore [override, unused-ignore]
        self,
        r: local_time | time | type[local_time],
    ) -> type[local_time]:
        match r:
            case time():
                r = local_time(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = local_time  # type: ignore [valid-type, unused-ignore]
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

    # operator std::=(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (DateDuration, RelativeDuration, date_duration, relative_duration, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>=(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[std_shapes.bool]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::>(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[std_shapes.bool]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op=">",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<=(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[std_shapes.bool]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::<(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[std_shapes.bool]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="<",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::!=(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (DateDuration, RelativeDuration, date_duration, relative_duration, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = std_shapes.bool  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="!=",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::+(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::cal::relative_duration
    def __radd__(  # type: ignore [override, unused-ignore]
        self,
        l: RelativeDuration | relative_duration | type[relative_duration],
    ) -> type[relative_duration]:
        match l:
            case RelativeDuration():
                l = relative_duration(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="+",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::cal::relative_duration
    def __rsub__(  # type: ignore [override, unused-ignore]
        self,
        l: RelativeDuration | relative_duration | type[relative_duration],
    ) -> type[relative_duration]:
        match l:
            case RelativeDuration():
                l = relative_duration(l)
        __args__: list[ExprCompatible] = [l,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=__args__[0],
                rexpr=self,
            ),
        )


    # operator std::-(l: std::cal::relative_duration, r: std::duration) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: std_shapes.duration | timedelta | type[std_shapes.duration],
    ) -> type[relative_duration]:
        match r:
            case timedelta():
                r = std_shapes.duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
        return AnnotatedExpr(  # type: ignore [return-value]
            __rtype__,
            InfixOp(
                op="-",
                type_=__rtype__.__gel_reflection__.type_name,
                lexpr=self,
                rexpr=__args__[0],
            ),
        )


    # operator std::-(l: std::cal::relative_duration, r: std::cal::relative_duration) -> std::cal::relative_duration
    @overload  # type: ignore [override, unused-ignore]
    def __sub__(  # type: ignore [override, unused-ignore]
        self,
        r: DateDuration | RelativeDuration | date_duration | relative_duration | type[date_duration] | type[relative_duration],
    ) -> type[relative_duration]:
        match r:
            case RelativeDuration():
                r = relative_duration(r)
            case DateDuration():
                r = date_duration(r)
        __args__: list[ExprCompatible] = [r,]
        __rtype__ = relative_duration  # type: ignore [valid-type, unused-ignore]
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
    class relative_duration(
        RelativeDuration,
        PyTypeScalar[RelativeDuration],
        std_shapes.anyscalar,
        metaclass=__relative_duration_meta__
    ):
        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'relative_duration')
            type_name = SchemaPath.from_segments('std', 'cal', 'relative_duration')
        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | DateDuration | timedelta | str,
        ) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class relative_duration(
        RelativeDuration,
        PyTypeScalar[RelativeDuration],
        std_shapes.anyscalar
    ):
        __gel_type_class__: ClassVar[type] = __relative_duration_meta__

        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'cal', 'relative_duration')
            type_name = SchemaPath.from_segments('std', 'cal', 'relative_duration')

        @classmethod
        def cast(
            cls,
            expr: ExprCompatible | DateDuration | timedelta | str,
        ) -> type[Self]:
            match expr:
                case DateDuration():
                    expr = date_duration(expr)
                case timedelta():
                    expr = std_shapes.duration(expr)
                case str():
                    expr = std_shapes.str(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )




__all__ = ()
