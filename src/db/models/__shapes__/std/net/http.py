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

from collections.abc import Callable
from datetime import datetime
from pydantic import Field
from typing import TYPE_CHECKING, Literal
from typing_extensions import Self, TypeAliasType
from uuid import UUID

from gel.models.pydantic import (
    AnnotatedExpr,
    Cardinality,
    CastOp,
    ComputedMultiLink,
    Direction,
    EmptyDirection,
    ExprCompatible,
    GelObjectBacklinksModelDescriptor,
    GelObjectModel,
    GelPointerReflection,
    LazyClassProperty,
    OptionalComputedLink,
    OptionalLink,
    OptionalProperty,
    ParametricTypeName,
    PathAlias,
    PointerKind,
    Property,
    PyConstType,
    SchemaPath,
    Unspecified,
    UnspecifiedType
)

from ... import std as std_shapes

if TYPE_CHECKING:

    from .... import schema
    from ....std.net import http as std_net_http


class Method(std_shapes.anyenum):
    GET = 'GET'
    POST = 'POST'
    PUT = 'PUT'
    DELETE = 'DELETE'
    HEAD = 'HEAD'
    OPTIONS = 'OPTIONS'
    PATCH = 'PATCH'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'net', 'http', 'Method')
        type_name = SchemaPath.from_segments('std', 'net', 'http', 'Method')





#
# type std::net::http::Response
#
class __Response_base_shape__(std_shapes.__BaseObject_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        std_shapes.__BaseObject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('std', 'net', 'http', 'Response')
        type_name = SchemaPath.from_segments('std', 'net', 'http', 'Response')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'body': GelPointerReflection(
                    name='body',
                    type=SchemaPath.from_segments('std', 'bytes'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'created_at': GelPointerReflection(
                    name='created_at',
                    type=SchemaPath.from_segments('std', 'datetime'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'headers': GelPointerReflection(
                    name='headers',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'array'), [ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'name': SchemaPath.from_segments('std', 'str'), 'value': SchemaPath.from_segments('std', 'str')})]),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'request': GelPointerReflection(
                    name='request',
                    type=SchemaPath.from_segments('std', 'net', 'http', 'ScheduledRequest'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=True,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'status': GelPointerReflection(
                    name='status',
                    type=SchemaPath.from_segments('std', 'int16'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | std_shapes.__BaseObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from .... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='std::net::http::Response',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Response_default_shape__(
    std_shapes.__BaseObject_default_shape__,
    __Response_base_shape__
):
    class __defs__(std_shapes.__BaseObject_default_shape__.__defs__):
        body = TypeAliasType('body', 'OptionalProperty[std_shapes.bytes, bytes]')
        created_at = TypeAliasType('created_at', 'Property[std_shapes.datetime, datetime]')
        headers = TypeAliasType('headers', 'OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]')
        request = TypeAliasType('request', 'OptionalComputedLink[ScheduledRequest]')
        status = TypeAliasType('status', 'OptionalProperty[std_shapes.int16, int]')


class __Response_backlinks__(std_shapes.__BaseObject_backlinks__):
    class __gel_reflection__(
        std_shapes.__BaseObject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('std', 'net', 'http', 'Response')
        type_name = SchemaPath.from_segments('std', 'net', 'http', 'Response')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'response': GelPointerReflection(
                    name='response',
                    type=std_shapes.BaseObject,
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=True,
                    readonly=True,
                    has_default=False,
                    mutable=False,
                    properties=None,
                ),
            }
            return (
                my_ptrs
                | std_shapes.__BaseObject_backlinks__.__gel_reflection__.pointers
            )

    response: ComputedMultiLink[std_shapes.BaseObject]

class Response(
    __Response_default_shape__,
    std_shapes.BaseObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Response_backlinks__] = GelObjectBacklinksModelDescriptor[__Response_backlinks__]()

    tname__: Literal["std::net::http::Response"] = Field("std::net::http::Response", alias="__tname__")

    if TYPE_CHECKING:
        def __init__(
            self,
            /,
            *,
            body: bytes | None = None,
            created_at: datetime,
            headers: list[tuple[str, str,]] | None = None,
            status: int | None = None,
        ) -> None:
            """Create a new std::net::http::Response object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *,
            body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
            status: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update std::net::http::Response instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            body: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
            created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            headers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
            request: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_net_http.ScheduledRequest] | UnspecifiedType = Unspecified,
            status: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch std::net::http::Response instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
            request: type[std_net_http.ScheduledRequest] | UnspecifiedType = Unspecified,
            status: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch std::net::http::Response instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            body: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            status: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(std_shapes.BaseObject.__links__):
        pass

    class __shapes__(std_shapes.BaseObject.__shapes__):
        class Base(
            __Response_default_shape__,
            std_shapes.BaseObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                def __init__(
                    self,
                    /,
                    *,
                    body: bytes | None = None,
                    created_at: datetime,
                    headers: list[tuple[str, str,]] | None = None,
                    status: int | None = None,
                ) -> None:
                    """Create a new std::net::http::Response object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *,
                    body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
                    status: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update std::net::http::Response instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    body: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
                    created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    headers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
                    request: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_net_http.ScheduledRequest] | UnspecifiedType = Unspecified,
                    status: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch std::net::http::Response instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
                    request: type[std_net_http.ScheduledRequest] | UnspecifiedType = Unspecified,
                    status: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch std::net::http::Response instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    body: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    status: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            std_shapes.BaseObject.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            std_shapes.BaseObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            std_shapes.BaseObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            std_shapes.BaseObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            created_at: Property[std_shapes.datetime, datetime]

        class PropsAsDeclared(
            Base,
            std_shapes.BaseObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            body: OptionalProperty[std_shapes.bytes, bytes]
            created_at: Property[std_shapes.datetime, datetime]
            headers: OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]
            status: OptionalProperty[std_shapes.int16, int]

        class PropsAsOptional(
            Base,
            std_shapes.BaseObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            body: OptionalProperty[std_shapes.bytes, bytes]
            created_at: OptionalProperty[std_shapes.datetime, datetime]
            headers: OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]
            status: OptionalProperty[std_shapes.int16, int]

        class RequiredLinks(
            Base,
            std_shapes.BaseObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            std_shapes.BaseObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            request: OptionalComputedLink[std_net_http_.ScheduledRequest]

        class LinksAsOptional(
            Base,
            std_shapes.BaseObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            request: OptionalComputedLink[std_net_http_.ScheduledRequest]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            std_shapes.BaseObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            std_shapes.BaseObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            std_shapes.BaseObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Response.__shapes__.RequiredId = Response



#
# type std::net::http::ScheduledRequest
#
class __ScheduledRequest_base_shape__(std_shapes.__BaseObject_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        std_shapes.__BaseObject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('std', 'net', 'http', 'ScheduledRequest')
        type_name = SchemaPath.from_segments('std', 'net', 'http', 'ScheduledRequest')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'body': GelPointerReflection(
                    name='body',
                    type=SchemaPath.from_segments('std', 'bytes'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'created_at': GelPointerReflection(
                    name='created_at',
                    type=SchemaPath.from_segments('std', 'datetime'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'failure': GelPointerReflection(
                    name='failure',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'kind': SchemaPath.from_segments('std', 'net', 'RequestFailureKind'), 'message': SchemaPath.from_segments('std', 'str')}),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'headers': GelPointerReflection(
                    name='headers',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'array'), [ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'name': SchemaPath.from_segments('std', 'str'), 'value': SchemaPath.from_segments('std', 'str')})]),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'method': GelPointerReflection(
                    name='method',
                    type=SchemaPath.from_segments('std', 'net', 'http', 'Method'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'response': GelPointerReflection(
                    name='response',
                    type=SchemaPath.from_segments('std', 'net', 'http', 'Response'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'state': GelPointerReflection(
                    name='state',
                    type=SchemaPath.from_segments('std', 'net', 'RequestState'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'updated_at': GelPointerReflection(
                    name='updated_at',
                    type=SchemaPath.from_segments('std', 'datetime'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'url': GelPointerReflection(
                    name='url',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | std_shapes.__BaseObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from .... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='std::net::http::ScheduledRequest',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __ScheduledRequest_default_shape__(
    std_shapes.__BaseObject_default_shape__,
    __ScheduledRequest_base_shape__
):
    class __defs__(std_shapes.__BaseObject_default_shape__.__defs__):
        body = TypeAliasType('body', 'OptionalProperty[std_shapes.bytes, bytes]')
        created_at = TypeAliasType('created_at', 'Property[std_shapes.datetime, datetime]')
        failure = TypeAliasType('failure', 'OptionalProperty[std___types__.KindMessage_Tuple_9ed0572f1b, tuple[str, str,]]')
        headers = TypeAliasType('headers', 'OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]')
        method = TypeAliasType('method', 'Property[Method, str]')
        response = TypeAliasType('response', 'OptionalLink[Response]')
        state = TypeAliasType('state', 'Property[std_net_shapes.RequestState, str]')
        updated_at = TypeAliasType('updated_at', 'Property[std_shapes.datetime, datetime]')
        url = TypeAliasType('url', 'Property[std_shapes.str, str]')


class __ScheduledRequest_backlinks__(std_shapes.__BaseObject_backlinks__):
    class __gel_reflection__(
        std_shapes.__BaseObject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('std', 'net', 'http', 'ScheduledRequest')
        type_name = SchemaPath.from_segments('std', 'net', 'http', 'ScheduledRequest')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'request': GelPointerReflection(
                    name='request',
                    type=std_shapes.BaseObject,
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=True,
                    readonly=True,
                    has_default=False,
                    mutable=False,
                    properties=None,
                ),
            }
            return (
                my_ptrs
                | std_shapes.__BaseObject_backlinks__.__gel_reflection__.pointers
            )

    request: ComputedMultiLink[std_shapes.BaseObject]

class ScheduledRequest(
    __ScheduledRequest_default_shape__,
    std_shapes.BaseObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__ScheduledRequest_backlinks__] = GelObjectBacklinksModelDescriptor[__ScheduledRequest_backlinks__]()

    tname__: Literal["std::net::http::ScheduledRequest"] = Field("std::net::http::ScheduledRequest", alias="__tname__")

    if TYPE_CHECKING:
        def __init__(
            self,
            /,
            *,
            body: bytes | None = None,
            created_at: datetime,
            failure: tuple[str, str,] | None = None,
            headers: list[tuple[str, str,]] | None = None,
            method: str,
            response: Response | None = None,
            state: str,
            updated_at: datetime,
            url: str,
        ) -> None:
            """Create a new std::net::http::ScheduledRequest object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *,
            body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            failure: type[std___types__.KindMessage_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
            method: str | type[Method] | UnspecifiedType = Unspecified,
            response: type[std_net_http.Response] | UnspecifiedType = Unspecified,
            state: str | type[std_net_shapes.RequestState] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            url: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update std::net::http::ScheduledRequest instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            body: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
            created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            failure: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.KindMessage_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            headers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
            method: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[Method] | UnspecifiedType = Unspecified,
            response: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_net_http.Response] | UnspecifiedType = Unspecified,
            state: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_net_shapes.RequestState] | UnspecifiedType = Unspecified,
            updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            url: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch std::net::http::ScheduledRequest instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            failure: type[std___types__.KindMessage_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
            method: str | type[Method] | UnspecifiedType = Unspecified,
            response: type[std_net_http.Response] | UnspecifiedType = Unspecified,
            state: str | type[std_net_shapes.RequestState] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            url: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch std::net::http::ScheduledRequest instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            body: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            method: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            state: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            url: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(std_shapes.BaseObject.__links__):
        pass

    class __shapes__(std_shapes.BaseObject.__shapes__):
        class Base(
            __ScheduledRequest_default_shape__,
            std_shapes.BaseObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                def __init__(
                    self,
                    /,
                    *,
                    body: bytes | None = None,
                    created_at: datetime,
                    failure: tuple[str, str,] | None = None,
                    headers: list[tuple[str, str,]] | None = None,
                    method: str,
                    response: Response | None = None,
                    state: str,
                    updated_at: datetime,
                    url: str,
                ) -> None:
                    """Create a new std::net::http::ScheduledRequest object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *,
                    body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    failure: type[std___types__.KindMessage_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
                    method: str | type[Method] | UnspecifiedType = Unspecified,
                    response: type[std_net_http.Response] | UnspecifiedType = Unspecified,
                    state: str | type[std_net_shapes.RequestState] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    url: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update std::net::http::ScheduledRequest instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    body: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
                    created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    failure: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.KindMessage_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    headers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
                    method: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[Method] | UnspecifiedType = Unspecified,
                    response: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_net_http.Response] | UnspecifiedType = Unspecified,
                    state: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_net_shapes.RequestState] | UnspecifiedType = Unspecified,
                    updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    url: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch std::net::http::ScheduledRequest instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    body: bytes | type[std_shapes.bytes] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    failure: type[std___types__.KindMessage_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    headers: type[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b]] | UnspecifiedType = Unspecified,
                    method: str | type[Method] | UnspecifiedType = Unspecified,
                    response: type[std_net_http.Response] | UnspecifiedType = Unspecified,
                    state: str | type[std_net_shapes.RequestState] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    url: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch std::net::http::ScheduledRequest instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    body: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    method: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    state: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    url: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            std_shapes.BaseObject.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            std_shapes.BaseObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            std_shapes.BaseObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            std_shapes.BaseObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            created_at: Property[std_shapes.datetime, datetime]
            method: Property[Method, str]
            state: Property[std_net_shapes.RequestState, str]
            updated_at: Property[std_shapes.datetime, datetime]
            url: Property[std_shapes.str, str]

        class PropsAsDeclared(
            Base,
            std_shapes.BaseObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            body: OptionalProperty[std_shapes.bytes, bytes]
            created_at: Property[std_shapes.datetime, datetime]
            failure: OptionalProperty[std___types__.KindMessage_Tuple_9ed0572f1b, tuple[str, str,]]
            headers: OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]
            method: Property[Method, str]
            state: Property[std_net_shapes.RequestState, str]
            updated_at: Property[std_shapes.datetime, datetime]
            url: Property[std_shapes.str, str]

        class PropsAsOptional(
            Base,
            std_shapes.BaseObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            body: OptionalProperty[std_shapes.bytes, bytes]
            created_at: OptionalProperty[std_shapes.datetime, datetime]
            failure: OptionalProperty[std___types__.KindMessage_Tuple_9ed0572f1b, tuple[str, str,]]
            headers: OptionalProperty[std_shapes.array[std___types__.NameValue_Tuple_9ed0572f1b], list[tuple[str, str,]]]
            method: OptionalProperty[Method, str]
            state: OptionalProperty[std_net_shapes.RequestState, str]
            updated_at: OptionalProperty[std_shapes.datetime, datetime]
            url: OptionalProperty[std_shapes.str, str]

        class RequiredLinks(
            Base,
            std_shapes.BaseObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            std_shapes.BaseObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            response: OptionalLink[std_net_http_.Response]

        class LinksAsOptional(
            Base,
            std_shapes.BaseObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            response: OptionalLink[std_net_http_.Response]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            std_shapes.BaseObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            std_shapes.BaseObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            std_shapes.BaseObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    ScheduledRequest.__shapes__.RequiredId = ScheduledRequest



from .. import net as std_net_shapes  # noqa: E402 F403
from ....std import __types__ as std___types__  # noqa: E402 F403
from ....std.net import http as std_net_http_  # noqa: E402 F403


__all__ = (
    'Response',
    'ScheduledRequest',
    '__Response_backlinks__',
    '__Response_base_shape__',
    '__Response_default_shape__',
    '__ScheduledRequest_backlinks__',
    '__ScheduledRequest_base_shape__',
    '__ScheduledRequest_default_shape__',
)
