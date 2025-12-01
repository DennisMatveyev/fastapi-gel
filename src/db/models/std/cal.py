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

from datetime import date, time
from typing import TYPE_CHECKING
from typing_extensions import overload

from gel import DateDuration, RelativeDuration
from gel.models.pydantic import (
    AnnotatedExpr,
    DateTimeLike,
    DeferredImport,
    ExprCompatible,
    FuncCall,
    Unspecified,
    UnspecifiedType,
    dispatch_overload,
    empty_set_if_none
)

if TYPE_CHECKING:

    from typing import Any

    class std_shapes:
        from ..__shapes__.std import (
            datetime as datetime,
            float32 as float32,
            float64 as float64,
            int16 as int16,
            int32 as int32,
            int64 as int64,
            str as str
        )

else:

    std_shapes = DeferredImport("..__shapes__", attr="std", alias="std_shapes", package=__package__)


# function std::cal::date_get(dt: std::cal::local_date, el: std::str) -> std::float64
def date_get(
    dt: base_shapes.local_date | date | type[base_shapes.local_date],
    el: std_shapes.str | str | type[std_shapes.str],
) -> type[std_shapes.float64]:
    match dt:
        case date():
            dt = base_shapes.local_date(dt)
    match el:
        case str():
            el = std_shapes.str(el)
    __args__: list[ExprCompatible] = [dt, el,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::date_get",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::duration_normalize_days(dur: std::cal::relative_duration) -> std::cal::relative_duration
@overload
def duration_normalize_days(
    dur: RelativeDuration | base_shapes.relative_duration | type[base_shapes.relative_duration],
) -> type[base_shapes.relative_duration]:
    match dur:
        case RelativeDuration():
            dur = base_shapes.relative_duration(dur)
    __args__: list[ExprCompatible] = [dur,]
    __rtype__ = base_shapes.relative_duration  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::duration_normalize_days",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::duration_normalize_days(dur: std::cal::date_duration) -> std::cal::date_duration
@overload
def duration_normalize_days(
    dur: DateDuration | base_shapes.date_duration | type[base_shapes.date_duration],
) -> type[base_shapes.date_duration]:
    match dur:
        case DateDuration():
            dur = base_shapes.date_duration(dur)
    __args__: list[ExprCompatible] = [dur,]
    __rtype__ = base_shapes.date_duration  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::duration_normalize_days",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def duration_normalize_days(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::cal::duration_normalize_hours(dur: std::cal::relative_duration) -> std::cal::relative_duration
def duration_normalize_hours(
    dur: DateDuration | RelativeDuration | base_shapes.date_duration | base_shapes.relative_duration | type[base_shapes.date_duration] | type[base_shapes.relative_duration],
) -> type[base_shapes.relative_duration]:
    match dur:
        case RelativeDuration():
            dur = base_shapes.relative_duration(dur)
        case DateDuration():
            dur = base_shapes.date_duration(dur)
    __args__: list[ExprCompatible] = [dur,]
    __rtype__ = base_shapes.relative_duration  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::duration_normalize_hours",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::time_get(dt: std::cal::local_time, el: std::str) -> std::float64
def time_get(
    dt: base_shapes.local_time | time | type[base_shapes.local_time],
    el: std_shapes.str | str | type[std_shapes.str],
) -> type[std_shapes.float64]:
    match dt:
        case time():
            dt = base_shapes.local_time(dt)
    match el:
        case str():
            el = std_shapes.str(el)
    __args__: list[ExprCompatible] = [dt, el,]
    __rtype__ = std_shapes.float64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::time_get",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_date_duration(named only years: std::int64 = 0, named only months: std::int64 = 0, named only days: std::int64 = 0) -> std::cal::date_duration
def to_date_duration(
    *,
    years: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    months: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    days: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
) -> type[base_shapes.date_duration]:
    match years:
        case int():
            years = std_shapes.int64(years)
    match months:
        case int():
            months = std_shapes.int64(months)
    match days:
        case int():
            days = std_shapes.int64(days)
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {
            "years": years,
            "months": months,
            "days": days,
        }.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = base_shapes.date_duration  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_date_duration",
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_date(dt: std::datetime, zone: std::str) -> std::cal::local_date
@overload
def to_local_date(
    dt: DateTimeLike | std_shapes.datetime | type[std_shapes.datetime],
    zone: std_shapes.str | str | type[std_shapes.str],
) -> type[base_shapes.local_date]:
    match dt:
        case DateTimeLike():
            dt = std_shapes.datetime(dt)
    match zone:
        case str():
            zone = std_shapes.str(zone)
    __args__: list[ExprCompatible] = [dt, zone,]
    __rtype__ = base_shapes.local_date  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_date",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_date(s: std::str, fmt: optional std::str = {}) -> std::cal::local_date
@overload
def to_local_date(
    s: std_shapes.str | str | type[std_shapes.str],
    fmt: std_shapes.str | str | type[std_shapes.str] | None | UnspecifiedType = Unspecified,
) -> type[base_shapes.local_date]:
    match s:
        case str():
            s = std_shapes.str(s)
    match fmt:
        case str():
            fmt = std_shapes.str(fmt)
    __args__: list[ExprCompatible] = [
        *(s,),
        *(
            __v__
            for __v__ in (empty_set_if_none(fmt, std_shapes.str),)
            if not isinstance(__v__, UnspecifiedType)
        ),
    ]
    __rtype__ = base_shapes.local_date  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_date",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_date(year: std::int64, month: std::int64, day: std::int64) -> std::cal::local_date
@overload
def to_local_date(
    year: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    month: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    day: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[base_shapes.local_date]:
    match year:
        case int():
            year = std_shapes.int64(year)
    match month:
        case int():
            month = std_shapes.int64(month)
    match day:
        case int():
            day = std_shapes.int64(day)
    __args__: list[ExprCompatible] = [year, month, day,]
    __rtype__ = base_shapes.local_date  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_date",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def to_local_date(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::cal::to_local_datetime(dt: std::datetime, zone: std::str) -> std::cal::local_datetime
@overload
def to_local_datetime(
    dt: DateTimeLike | std_shapes.datetime | type[std_shapes.datetime],
    zone: std_shapes.str | str | type[std_shapes.str],
) -> type[base_shapes.local_datetime]:
    match dt:
        case DateTimeLike():
            dt = std_shapes.datetime(dt)
    match zone:
        case str():
            zone = std_shapes.str(zone)
    __args__: list[ExprCompatible] = [dt, zone,]
    __rtype__ = base_shapes.local_datetime  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_datetime",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_datetime(s: std::str, fmt: optional std::str = {}) -> std::cal::local_datetime
@overload
def to_local_datetime(
    s: std_shapes.str | str | type[std_shapes.str],
    fmt: std_shapes.str | str | type[std_shapes.str] | None | UnspecifiedType = Unspecified,
) -> type[base_shapes.local_datetime]:
    match s:
        case str():
            s = std_shapes.str(s)
    match fmt:
        case str():
            fmt = std_shapes.str(fmt)
    __args__: list[ExprCompatible] = [
        *(s,),
        *(
            __v__
            for __v__ in (empty_set_if_none(fmt, std_shapes.str),)
            if not isinstance(__v__, UnspecifiedType)
        ),
    ]
    __rtype__ = base_shapes.local_datetime  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_datetime",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_datetime(year: std::int64, month: std::int64, day: std::int64, hour: std::int64, min: std::int64, sec: std::float64) -> std::cal::local_datetime
@overload
def to_local_datetime(
    year: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    month: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    day: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    hour: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    min: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    sec: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[base_shapes.local_datetime]:
    match year:
        case int():
            year = std_shapes.int64(year)
    match month:
        case int():
            month = std_shapes.int64(month)
    match day:
        case int():
            day = std_shapes.int64(day)
    match hour:
        case int():
            hour = std_shapes.int64(hour)
    match min:
        case int():
            min = std_shapes.int64(min)
    match sec:
        case float():
            sec = std_shapes.float64(sec)
        case int():
            sec = std_shapes.int64(sec)
    __args__: list[ExprCompatible] = [year, month, day, hour, min, sec,]
    __rtype__ = base_shapes.local_datetime  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_datetime",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def to_local_datetime(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::cal::to_local_time(dt: std::datetime, zone: std::str) -> std::cal::local_time
@overload
def to_local_time(
    dt: DateTimeLike | std_shapes.datetime | type[std_shapes.datetime],
    zone: std_shapes.str | str | type[std_shapes.str],
) -> type[base_shapes.local_time]:
    match dt:
        case DateTimeLike():
            dt = std_shapes.datetime(dt)
    match zone:
        case str():
            zone = std_shapes.str(zone)
    __args__: list[ExprCompatible] = [dt, zone,]
    __rtype__ = base_shapes.local_time  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_time",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_time(s: std::str, fmt: optional std::str = {}) -> std::cal::local_time
@overload
def to_local_time(
    s: std_shapes.str | str | type[std_shapes.str],
    fmt: std_shapes.str | str | type[std_shapes.str] | None | UnspecifiedType = Unspecified,
) -> type[base_shapes.local_time]:
    match s:
        case str():
            s = std_shapes.str(s)
    match fmt:
        case str():
            fmt = std_shapes.str(fmt)
    __args__: list[ExprCompatible] = [
        *(s,),
        *(
            __v__
            for __v__ in (empty_set_if_none(fmt, std_shapes.str),)
            if not isinstance(__v__, UnspecifiedType)
        ),
    ]
    __rtype__ = base_shapes.local_time  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_time",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::cal::to_local_time(hour: std::int64, min: std::int64, sec: std::float64) -> std::cal::local_time
@overload
def to_local_time(
    hour: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    min: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
    sec: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64],
) -> type[base_shapes.local_time]:
    match hour:
        case int():
            hour = std_shapes.int64(hour)
    match min:
        case int():
            min = std_shapes.int64(min)
    match sec:
        case float():
            sec = std_shapes.float64(sec)
        case int():
            sec = std_shapes.int64(sec)
    __args__: list[ExprCompatible] = [hour, min, sec,]
    __rtype__ = base_shapes.local_time  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_local_time",
            args=__args__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def to_local_time(*args: Any, **kwargs: Any,) -> Any:
    pass

# function std::cal::to_relative_duration(named only years: std::int64 = 0, named only months: std::int64 = 0, named only days: std::int64 = 0, named only hours: std::int64 = 0, named only minutes: std::int64 = 0, named only seconds: std::float64 = 0, named only microseconds: std::int64 = 0) -> std::cal::relative_duration
def to_relative_duration(
    *,
    years: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    months: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    days: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    hours: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    minutes: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    seconds: float | float | int | int | int | std_shapes.float32 | std_shapes.float64 | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.float32] | type[std_shapes.float64] | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
    microseconds: int | int | int | std_shapes.int16 | std_shapes.int32 | std_shapes.int64 | type[std_shapes.int16] | type[std_shapes.int32] | type[std_shapes.int64] | UnspecifiedType = Unspecified,
) -> type[base_shapes.relative_duration]:
    match years:
        case int():
            years = std_shapes.int64(years)
    match months:
        case int():
            months = std_shapes.int64(months)
    match days:
        case int():
            days = std_shapes.int64(days)
    match hours:
        case int():
            hours = std_shapes.int64(hours)
    match minutes:
        case int():
            minutes = std_shapes.int64(minutes)
    match seconds:
        case float():
            seconds = std_shapes.float64(seconds)
        case int():
            seconds = std_shapes.int64(seconds)
    match microseconds:
        case int():
            microseconds = std_shapes.int64(microseconds)
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {
            "years": years,
            "months": months,
            "days": days,
            "hours": hours,
            "minutes": minutes,
            "seconds": seconds,
            "microseconds": microseconds,
        }.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = base_shapes.relative_duration  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::cal::to_relative_duration",
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )




from ..__shapes__.std import cal as base_shapes  # noqa: E402 F403


date_duration = base_shapes.date_duration
local_date = base_shapes.local_date
local_datetime = base_shapes.local_datetime
local_time = base_shapes.local_time
relative_duration = base_shapes.relative_duration


__all__ = (
    'date_duration',
    'date_get',
    'duration_normalize_days',
    'duration_normalize_hours',
    'local_date',
    'local_datetime',
    'local_time',
    'relative_duration',
    'time_get',
    'to_date_duration',
    'to_local_date',
    'to_local_datetime',
    'to_local_time',
    'to_relative_duration',
)
