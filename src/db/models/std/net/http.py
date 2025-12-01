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
from typing import TYPE_CHECKING
from typing_extensions import overload

from gel.models.pydantic import (
    AnnotatedExpr,
    ExprCompatible,
    FuncCall,
    OptionalComputedLink,
    OptionalLink,
    OptionalProperty,
    Property,
    Unspecified,
    UnspecifiedType,
    dispatch_overload,
    empty_set_if_none
)

from ...__shapes__ import std as std_shapes
from ...__shapes__.std.net import http as base_shapes

if TYPE_CHECKING:

    from typing import Any




class Response(base_shapes.Response, __gel_shape__="Default"):
    """type std::net::http::Response"""
    __gel_is_canonical__ = True

    body: OptionalProperty[std_shapes.bytes, bytes]
    created_at: Property[std_shapes.datetime, datetime]
    headers: OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]
    request: OptionalComputedLink[ScheduledRequest]
    status: OptionalProperty[std_shapes.int16, int]


class ScheduledRequest(base_shapes.ScheduledRequest, __gel_shape__="Default"):
    """type std::net::http::ScheduledRequest"""
    __gel_is_canonical__ = True

    body: OptionalProperty[std_shapes.bytes, bytes]
    created_at: Property[std_shapes.datetime, datetime]
    failure: OptionalProperty[std___types__.KindMessage_Tuple_9ed0572f1b, tuple[str, str,]]
    headers: OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]
    method: Property[base_shapes.Method, str]
    response: OptionalLink[Response]
    state: Property[std_net_shapes.RequestState, str]
    updated_at: Property[std_shapes.datetime, datetime]
    url: Property[std_shapes.str, str]
# function std::net::http::schedule_request(url: std::str, named only body: std::json, named only headers: optional array<tuple<name:std::str, value:std::str>> = {}, named only method: std::net::http::Method = std::net::http::Method.`GET`) -> std::net::http::ScheduledRequest
@overload
def schedule_request(
    url: std_shapes.str | str | type[std_shapes.str],
    *,
    body: std_shapes.json | str | type[std_shapes.json],
    headers: std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b] | type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | None | UnspecifiedType = Unspecified,
    method: base_shapes.Method | type[base_shapes.Method] | UnspecifiedType = Unspecified,
) -> type[ScheduledRequest]:
    match url:
        case str():
            url = std_shapes.str(url)
    match body:
        case str():
            body = std_shapes.json(body)
    __args__: list[ExprCompatible] = [url,]
    __kwargs__: dict[str, ExprCompatible] = {
        **{"body": body,},
        **{
            __k__: __v__
            for __k__, __v__ in {
                "headers": empty_set_if_none(headers, std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]),
                "method": method,
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        },
    }
    __rtype__ = ScheduledRequest  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::net::http::schedule_request",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::net::http::schedule_request(url: std::str, named only body: optional std::bytes = {}, named only headers: optional array<tuple<name:std::str, value:std::str>> = {}, named only method: std::net::http::Method = std::net::http::Method.`GET`) -> std::net::http::ScheduledRequest
@overload
def schedule_request(
    url: std_shapes.str | str | type[std_shapes.str],
    *,
    body: bytes | std_shapes.bytes | type[std_shapes.bytes] | None | UnspecifiedType = Unspecified,
    headers: std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b] | type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | None | UnspecifiedType = Unspecified,
    method: base_shapes.Method | type[base_shapes.Method] | UnspecifiedType = Unspecified,
) -> type[ScheduledRequest]:
    match url:
        case str():
            url = std_shapes.str(url)
    match body:
        case bytes():
            body = std_shapes.bytes(body)
    __args__: list[ExprCompatible] = [url,]
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {
            "body": empty_set_if_none(body, std_shapes.bytes),
            "headers": empty_set_if_none(headers, std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]),
            "method": method,
        }.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = ScheduledRequest  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::net::http::schedule_request",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


@dispatch_overload
def schedule_request(*args: Any, **kwargs: Any,) -> Any:
    pass



from .. import __types__ as std___types__  # noqa: E402 F403
from ...__shapes__.std import net as std_net_shapes  # noqa: E402 F403


Method = base_shapes.Method


__all__ = (
    'Method',
    'Response',
    'ScheduledRequest',
    'schedule_request',
)
