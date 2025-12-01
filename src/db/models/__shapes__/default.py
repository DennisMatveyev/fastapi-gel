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

from collections.abc import Callable, Collection
from datetime import datetime
from pydantic import Field
from typing import TYPE_CHECKING, Any, Literal
from typing_extensions import Self, TypeAliasType, overload
from uuid import UUID

from gel.models.pydantic import (
    DEFAULT_VALUE,
    Cardinality,
    ComputedMultiLink,
    DefaultValue,
    Direction,
    EmptyDirection,
    ExprCompatible,
    GelObjectBacklinksModelDescriptor,
    GelObjectModel,
    GelPointerReflection,
    LazyClassProperty,
    OptionalMultiLink,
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

from . import std as std_shapes
from .. import std

if TYPE_CHECKING:

    from .. import default, schema




#
# type default::Timestamped
#
class __Timestamped_base_shape__(std_shapes.__Object_base_shape__):
    class __gel_reflection__(
        std_shapes.__Object_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('default', 'Timestamped')
        type_name = SchemaPath.from_segments('default', 'Timestamped')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'created_at': GelPointerReflection(
                    name='created_at',
                    type=SchemaPath.from_segments('std', 'datetime'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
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
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | std_shapes.__Object_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from .. import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='default::Timestamped',
                builtin=False,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __Timestamped_default_shape__(
    std_shapes.__Object_default_shape__,
    __Timestamped_base_shape__
):
    class __defs__(std_shapes.__Object_default_shape__.__defs__):
        created_at = TypeAliasType('created_at', 'Property[std_shapes.datetime, datetime]')
        updated_at = TypeAliasType('updated_at', 'Property[std_shapes.datetime, datetime]')


class __Timestamped_backlinks__(std_shapes.__Object_backlinks__):
    class __gel_reflection__(
        std_shapes.__Object_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('default', 'Timestamped')
        type_name = SchemaPath.from_segments('default', 'Timestamped')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | std_shapes.__Object_backlinks__.__gel_reflection__.pointers
            )


class Timestamped(
    __Timestamped_default_shape__,
    std_shapes.Object,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Timestamped_backlinks__] = GelObjectBacklinksModelDescriptor[__Timestamped_backlinks__]()

    tname__: Literal["default::Timestamped"] = Field("default::Timestamped", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            created_at: datetime | DefaultValue = DEFAULT_VALUE,
            updated_at: datetime | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new default::Timestamped object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            created_at: datetime | UnspecifiedType = Unspecified,
            updated_at: datetime | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing default::Timestamped object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *,
            created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update default::Timestamped instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std.uuid] | UnspecifiedType = Unspecified,
            created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch default::Timestamped instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std.bool]],
            id: UUID | type[std.uuid] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch default::Timestamped instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(std_shapes.Object.__links__):
        pass

    class __shapes__(std_shapes.Object.__shapes__):
        class Base(
            __Timestamped_default_shape__,
            std_shapes.Object.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    created_at: datetime | DefaultValue = DEFAULT_VALUE,
                    updated_at: datetime | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new default::Timestamped object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    created_at: datetime | UnspecifiedType = Unspecified,
                    updated_at: datetime | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing default::Timestamped object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *,
                    created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update default::Timestamped instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std.uuid] | UnspecifiedType = Unspecified,
                    created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch default::Timestamped instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std.bool]],
                    id: UUID | type[std.uuid] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch default::Timestamped instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            std_shapes.Object.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            std_shapes.Object.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            std_shapes.Object.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            std_shapes.Object.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            created_at: Property[std.datetime, datetime]
            updated_at: Property[std.datetime, datetime]

        class PropsAsDeclared(
            Base,
            std_shapes.Object.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            created_at: Property[std.datetime, datetime]
            updated_at: Property[std.datetime, datetime]

        class PropsAsOptional(
            Base,
            std_shapes.Object.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            created_at: OptionalProperty[std.datetime, datetime]
            updated_at: OptionalProperty[std.datetime, datetime]

        class RequiredLinks(
            Base,
            std_shapes.Object.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            std_shapes.Object.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            std_shapes.Object.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            std_shapes.Object.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            std_shapes.Object.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            std_shapes.Object.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Timestamped.__shapes__.RequiredId = Timestamped



#
# type default::Card
#
class __Card_base_shape__(__Timestamped_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__Timestamped_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('default', 'Card')
        type_name = SchemaPath.from_segments('default', 'Card')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'back': GelPointerReflection(
                    name='back',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'front': GelPointerReflection(
                    name='front',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'order': GelPointerReflection(
                    name='order',
                    type=SchemaPath.from_segments('std', 'int64'),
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
                | __Timestamped_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from .. import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='default::Card',
                builtin=False,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Card_default_shape__(
    __Timestamped_default_shape__,
    __Card_base_shape__
):
    class __defs__(__Timestamped_default_shape__.__defs__):
        back = TypeAliasType('back', 'Property[std_shapes.str, str]')
        front = TypeAliasType('front', 'Property[std_shapes.str, str]')
        order = TypeAliasType('order', 'Property[std_shapes.int64, int]')


class __Card_backlinks__(__Timestamped_backlinks__):
    class __gel_reflection__(__Timestamped_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('default', 'Card')
        type_name = SchemaPath.from_segments('default', 'Card')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'cards': GelPointerReflection(
                    name='cards',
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
                | __Timestamped_backlinks__.__gel_reflection__.pointers
            )

    cards: ComputedMultiLink[std_shapes.BaseObject]

class Card(__Card_default_shape__, Timestamped, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Card_backlinks__] = GelObjectBacklinksModelDescriptor[__Card_backlinks__]()

    tname__: Literal["default::Card"] = Field("default::Card", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            created_at: datetime | DefaultValue = DEFAULT_VALUE,
            updated_at: datetime | DefaultValue = DEFAULT_VALUE,
            back: str,
            front: str,
            order: int,
        ) -> None:
            """Create a new default::Card object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            created_at: datetime | UnspecifiedType = Unspecified,
            updated_at: datetime | UnspecifiedType = Unspecified,
            back: str | UnspecifiedType = Unspecified,
            front: str | UnspecifiedType = Unspecified,
            order: int | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing default::Card object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *,
            created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            back: str | type[std.str] | UnspecifiedType = Unspecified,
            front: str | type[std.str] | UnspecifiedType = Unspecified,
            order: int | type[std.int64] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update default::Card instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std.uuid] | UnspecifiedType = Unspecified,
            created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            back: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
            front: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
            order: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std.int64] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch default::Card instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std.bool]],
            id: UUID | type[std.uuid] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            back: str | type[std.str] | UnspecifiedType = Unspecified,
            front: str | type[std.str] | UnspecifiedType = Unspecified,
            order: int | type[std.int64] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch default::Card instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            back: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            front: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            order: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(Timestamped.__links__):
        pass

    class __shapes__(Timestamped.__shapes__):
        class Base(
            __Card_default_shape__,
            Timestamped.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    created_at: datetime | DefaultValue = DEFAULT_VALUE,
                    updated_at: datetime | DefaultValue = DEFAULT_VALUE,
                    back: str,
                    front: str,
                    order: int,
                ) -> None:
                    """Create a new default::Card object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    created_at: datetime | UnspecifiedType = Unspecified,
                    updated_at: datetime | UnspecifiedType = Unspecified,
                    back: str | UnspecifiedType = Unspecified,
                    front: str | UnspecifiedType = Unspecified,
                    order: int | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing default::Card object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *,
                    created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    back: str | type[std.str] | UnspecifiedType = Unspecified,
                    front: str | type[std.str] | UnspecifiedType = Unspecified,
                    order: int | type[std.int64] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update default::Card instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std.uuid] | UnspecifiedType = Unspecified,
                    created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    back: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
                    front: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
                    order: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std.int64] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch default::Card instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std.bool]],
                    id: UUID | type[std.uuid] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    back: str | type[std.str] | UnspecifiedType = Unspecified,
                    front: str | type[std.str] | UnspecifiedType = Unspecified,
                    order: int | type[std.int64] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch default::Card instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    back: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    front: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    order: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, Timestamped.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            Timestamped.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            Timestamped.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            Timestamped.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            back: Property[std.str, str]
            front: Property[std.str, str]
            order: Property[std.int64, int]

        class PropsAsDeclared(
            Base,
            Timestamped.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            back: Property[std.str, str]
            front: Property[std.str, str]
            order: Property[std.int64, int]

        class PropsAsOptional(
            Base,
            Timestamped.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            back: OptionalProperty[std.str, str]
            front: OptionalProperty[std.str, str]
            order: OptionalProperty[std.int64, int]

        class RequiredLinks(
            Base,
            Timestamped.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            Timestamped.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            Timestamped.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            Timestamped.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            Timestamped.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            Timestamped.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Card.__shapes__.RequiredId = Card



#
# type default::Deck
#
class __Deck_base_shape__(__Timestamped_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__Timestamped_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('default', 'Deck')
        type_name = SchemaPath.from_segments('default', 'Deck')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'cards': GelPointerReflection(
                    name='cards',
                    type=SchemaPath.from_segments('default', 'Card'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'description': GelPointerReflection(
                    name='description',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'name': GelPointerReflection(
                    name='name',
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
                | __Timestamped_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from .. import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='default::Deck',
                builtin=False,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Deck_default_shape__(
    __Timestamped_default_shape__,
    __Deck_base_shape__
):
    class __defs__(__Timestamped_default_shape__.__defs__):
        cards = TypeAliasType('cards', 'OptionalMultiLink[Card]')
        description = TypeAliasType('description', 'OptionalProperty[std_shapes.str, str]')
        name = TypeAliasType('name', 'Property[std_shapes.str, str]')


class __Deck_backlinks__(__Timestamped_backlinks__):
    class __gel_reflection__(__Timestamped_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('default', 'Deck')
        type_name = SchemaPath.from_segments('default', 'Deck')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __Timestamped_backlinks__.__gel_reflection__.pointers
            )


class Deck(__Deck_default_shape__, Timestamped, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Deck_backlinks__] = GelObjectBacklinksModelDescriptor[__Deck_backlinks__]()

    tname__: Literal["default::Deck"] = Field("default::Deck", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            created_at: datetime | DefaultValue = DEFAULT_VALUE,
            updated_at: datetime | DefaultValue = DEFAULT_VALUE,
            cards: Collection[Card] = [],
            description: str | None = None,
            name: str,
        ) -> None:
            """Create a new default::Deck object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            created_at: datetime | UnspecifiedType = Unspecified,
            updated_at: datetime | UnspecifiedType = Unspecified,
            cards: Collection[Card] | UnspecifiedType = Unspecified,
            description: str | None | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing default::Deck object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *,
            created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            cards: type[default.Card] | UnspecifiedType = Unspecified,
            description: str | type[std.str] | UnspecifiedType = Unspecified,
            name: str | type[std.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update default::Deck instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std.uuid] | UnspecifiedType = Unspecified,
            created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            cards: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[default.Card] | UnspecifiedType = Unspecified,
            description: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch default::Deck instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std.bool]],
            id: UUID | type[std.uuid] | UnspecifiedType = Unspecified,
            created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
            cards: type[default.Card] | UnspecifiedType = Unspecified,
            description: str | type[std.str] | UnspecifiedType = Unspecified,
            name: str | type[std.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch default::Deck instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            description: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(Timestamped.__links__):
        pass

    class __shapes__(Timestamped.__shapes__):
        class Base(
            __Deck_default_shape__,
            Timestamped.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    created_at: datetime | DefaultValue = DEFAULT_VALUE,
                    updated_at: datetime | DefaultValue = DEFAULT_VALUE,
                    cards: Collection[Card] = [],
                    description: str | None = None,
                    name: str,
                ) -> None:
                    """Create a new default::Deck object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    created_at: datetime | UnspecifiedType = Unspecified,
                    updated_at: datetime | UnspecifiedType = Unspecified,
                    cards: Collection[Card] | UnspecifiedType = Unspecified,
                    description: str | None | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing default::Deck object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *,
                    created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    cards: type[default.Card] | UnspecifiedType = Unspecified,
                    description: str | type[std.str] | UnspecifiedType = Unspecified,
                    name: str | type[std.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update default::Deck instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std.uuid] | UnspecifiedType = Unspecified,
                    created_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    cards: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[default.Card] | UnspecifiedType = Unspecified,
                    description: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch default::Deck instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std.bool]],
                    id: UUID | type[std.uuid] | UnspecifiedType = Unspecified,
                    created_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    updated_at: datetime | type[std.datetime] | UnspecifiedType = Unspecified,
                    cards: type[default.Card] | UnspecifiedType = Unspecified,
                    description: str | type[std.str] | UnspecifiedType = Unspecified,
                    name: str | type[std.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch default::Deck instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    created_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    updated_at: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    description: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, Timestamped.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            Timestamped.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            Timestamped.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            Timestamped.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            name: Property[std.str, str]

        class PropsAsDeclared(
            Base,
            Timestamped.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            description: OptionalProperty[std.str, str]
            name: Property[std.str, str]

        class PropsAsOptional(
            Base,
            Timestamped.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            description: OptionalProperty[std.str, str]
            name: OptionalProperty[std.str, str]

        class RequiredLinks(
            Base,
            Timestamped.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            Timestamped.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            cards: OptionalMultiLink[default_.Card]

        class LinksAsOptional(
            Base,
            Timestamped.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            cards: OptionalMultiLink[default_.Card]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            Timestamped.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            Timestamped.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            Timestamped.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Deck.__shapes__.RequiredId = Deck



from .. import default as default_  # noqa: E402 F403


__all__ = (
    'Card',
    'Deck',
    'Timestamped',
    '__Card_backlinks__',
    '__Card_base_shape__',
    '__Card_default_shape__',
    '__Deck_backlinks__',
    '__Deck_base_shape__',
    '__Deck_default_shape__',
    '__Timestamped_backlinks__',
    '__Timestamped_base_shape__',
    '__Timestamped_default_shape__',
)
