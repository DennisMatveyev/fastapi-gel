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
from datetime import timedelta
from pydantic import Field
from typing import TYPE_CHECKING, Any, Literal, cast
from typing_extensions import Self, TypeAliasType, overload
from uuid import UUID

from gel import ConfigMemory
from gel.models.pydantic import (
    DEFAULT_VALUE,
    OPERAND_IS_ALIAS,
    AnnotatedExpr,
    BaseAlias,
    Cardinality,
    CastOp,
    ComputedMultiLink,
    DefaultValue,
    Direction,
    EmptyDirection,
    ExprCompatible,
    GelObjectBacklinksModelDescriptor,
    GelObjectModel,
    GelPointerReflection,
    InfixOp,
    LazyClassProperty,
    MultiProperty,
    OptionalLink,
    OptionalMultiLink,
    OptionalProperty,
    ParametricTypeName,
    PathAlias,
    PointerKind,
    Property,
    PyConstType,
    PyTypeScalar,
    SchemaPath,
    Unspecified,
    UnspecifiedType
)

from .. import std as std_shapes

if TYPE_CHECKING:

    from typing import ClassVar

    from ... import cfg, schema


class AllowBareDDL(std_shapes.anyenum):
    AlwaysAllow = 'AlwaysAllow'
    NeverAllow = 'NeverAllow'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'AllowBareDDL')
        type_name = SchemaPath.from_segments('cfg', 'AllowBareDDL')



class ConnectionTransport(std_shapes.anyenum):
    TCP = 'TCP'
    TCP_PG = 'TCP_PG'
    HTTP = 'HTTP'
    SIMPLE_HTTP = 'SIMPLE_HTTP'
    HTTP_METRICS = 'HTTP_METRICS'
    HTTP_HEALTH = 'HTTP_HEALTH'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'ConnectionTransport')
        type_name = SchemaPath.from_segments('cfg', 'ConnectionTransport')



class QueryCacheMode(std_shapes.anyenum):
    InMemory = 'InMemory'
    RegInline = 'RegInline'
    PgFunc = 'PgFunc'
    Default = 'Default'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'QueryCacheMode')
        type_name = SchemaPath.from_segments('cfg', 'QueryCacheMode')



class QueryStatsOption(std_shapes.anyenum):
    None_ = 'None'
    All = 'All'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'QueryStatsOption')
        type_name = SchemaPath.from_segments('cfg', 'QueryStatsOption')



class SMTPSecurity(std_shapes.anyenum):
    PlainText = 'PlainText'
    TLS = 'TLS'
    STARTTLS = 'STARTTLS'
    STARTTLSOrPlainText = 'STARTTLSOrPlainText'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'SMTPSecurity')
        type_name = SchemaPath.from_segments('cfg', 'SMTPSecurity')



class StoreMigrationSDL(std_shapes.anyenum):
    AlwaysStore = 'AlwaysStore'
    NeverStore = 'NeverStore'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'StoreMigrationSDL')
        type_name = SchemaPath.from_segments('cfg', 'StoreMigrationSDL')




class __memory_meta__(std_shapes.__anyscalar_meta__):
    # operator std::=(l: cfg::memory, r: cfg::memory) -> std::bool
    def __eq__(  # type: ignore [override, unused-ignore]
        self,
        r: ConfigMemory | memory | type[memory],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (ConfigMemory, memory, BaseAlias))):
            return type.__eq__(self, r)  # type: ignore [return-value]
        match r:
            case ConfigMemory():
                r = memory(r)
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


    # operator std::>=(l: cfg::memory, r: cfg::memory) -> std::bool
    def __ge__(  # type: ignore [override, unused-ignore]
        self,
        r: ConfigMemory | memory | type[memory],
    ) -> type[std_shapes.bool]:
        match r:
            case ConfigMemory():
                r = memory(r)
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


    # operator std::>(l: cfg::memory, r: cfg::memory) -> std::bool
    def __gt__(  # type: ignore [override, unused-ignore]
        self,
        r: ConfigMemory | memory | type[memory],
    ) -> type[std_shapes.bool]:
        match r:
            case ConfigMemory():
                r = memory(r)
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


    # operator std::<=(l: cfg::memory, r: cfg::memory) -> std::bool
    def __le__(  # type: ignore [override, unused-ignore]
        self,
        r: ConfigMemory | memory | type[memory],
    ) -> type[std_shapes.bool]:
        match r:
            case ConfigMemory():
                r = memory(r)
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


    # operator std::<(l: cfg::memory, r: cfg::memory) -> std::bool
    def __lt__(  # type: ignore [override, unused-ignore]
        self,
        r: ConfigMemory | memory | type[memory],
    ) -> type[std_shapes.bool]:
        match r:
            case ConfigMemory():
                r = memory(r)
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


    # operator std::!=(l: cfg::memory, r: cfg::memory) -> std::bool
    def __ne__(  # type: ignore [override, unused-ignore]
        self,
        r: ConfigMemory | memory | type[memory],
    ) -> type[std_shapes.bool]:
        if not TYPE_CHECKING and not OPERAND_IS_ALIAS.get() and (isinstance(r, type) or not isinstance(r, (ConfigMemory, memory, BaseAlias))):
            return type.__ne__(self, r)  # type: ignore [return-value]
        match r:
            case ConfigMemory():
                r = memory(r)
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


if TYPE_CHECKING:
    class memory(
        ConfigMemory,
        PyTypeScalar[ConfigMemory],
        std_shapes.anyscalar,
        metaclass=__memory_meta__
    ):
        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('cfg', 'memory')
            type_name = SchemaPath.from_segments('cfg', 'memory')
        @classmethod
        def cast(cls, expr: ExprCompatible | str | int,) -> type[Self]:
            ...

if not TYPE_CHECKING:
    class memory(
        ConfigMemory,
        PyTypeScalar[ConfigMemory],
        std_shapes.anyscalar
    ):
        __gel_type_class__: ClassVar[type] = __memory_meta__

        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('cfg', 'memory')
            type_name = SchemaPath.from_segments('cfg', 'memory')

        @classmethod
        def cast(cls, expr: ExprCompatible | str | int,) -> type[Self]:
            match expr:
                case str():
                    expr = std_shapes.str(expr)
                case int():
                    expr = std_shapes.int64(expr)

            return AnnotatedExpr(  # type: ignore [return-value]
                cls,
                CastOp(
                    expr=expr,
                    type_=cls.__gel_reflection__.type_name,
                )
            )




#
# type cfg::ConfigObject
#
class __ConfigObject_base_shape__(std_shapes.__BaseObject_base_shape__):
    class __gel_reflection__(
        std_shapes.__BaseObject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('cfg', 'ConfigObject')
        type_name = SchemaPath.from_segments('cfg', 'ConfigObject')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | std_shapes.__BaseObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::ConfigObject',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __ConfigObject_default_shape__(
    std_shapes.__BaseObject_default_shape__,
    __ConfigObject_base_shape__
):
    class __defs__(std_shapes.__BaseObject_default_shape__.__defs__):
        pass


class __ConfigObject_backlinks__(std_shapes.__BaseObject_backlinks__):
    class __gel_reflection__(
        std_shapes.__BaseObject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('cfg', 'ConfigObject')
        type_name = SchemaPath.from_segments('cfg', 'ConfigObject')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | std_shapes.__BaseObject_backlinks__.__gel_reflection__.pointers
            )


class ConfigObject(
    __ConfigObject_default_shape__,
    std_shapes.BaseObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__ConfigObject_backlinks__] = GelObjectBacklinksModelDescriptor[__ConfigObject_backlinks__]()

    tname__: Literal["cfg::ConfigObject"] = Field("cfg::ConfigObject", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(self, /,) -> None:  # type: ignore [misc, override, unused-ignore]
            """Create a new cfg::ConfigObject object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(self, /, id: UUID,) -> None:  # type: ignore [misc, override, unused-ignore]
            """Update an existing cfg::ConfigObject object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::ConfigObject instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::ConfigObject instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::ConfigObject instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(std_shapes.BaseObject.__links__):
        pass

    class __shapes__(std_shapes.BaseObject.__shapes__):
        class Base(
            __ConfigObject_default_shape__,
            std_shapes.BaseObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(self, /,) -> None:  # type: ignore [misc, override, unused-ignore]
                    """Create a new cfg::ConfigObject object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(self, /, id: UUID,) -> None:  # type: ignore [misc, override, unused-ignore]
                    """Update an existing cfg::ConfigObject object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::ConfigObject instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::ConfigObject instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::ConfigObject instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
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
            pass

        class PropsAsDeclared(
            Base,
            std_shapes.BaseObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            std_shapes.BaseObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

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
            pass

        class LinksAsOptional(
            Base,
            std_shapes.BaseObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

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
    ConfigObject.__shapes__.RequiredId = ConfigObject



#
# type cfg::AbstractConfig
#
class __AbstractConfig_base_shape__(__ConfigObject_base_shape__):
    class __gel_reflection__(__ConfigObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'AbstractConfig')
        type_name = SchemaPath.from_segments('cfg', 'AbstractConfig')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                '_pg_prepared_statement_cache_size': GelPointerReflection(
                    name='_pg_prepared_statement_cache_size',
                    type=SchemaPath.from_segments('std', 'int16'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'allow_bare_ddl': GelPointerReflection(
                    name='allow_bare_ddl',
                    type=SchemaPath.from_segments('cfg', 'AllowBareDDL'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'allow_dml_in_functions': GelPointerReflection(
                    name='allow_dml_in_functions',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'allow_user_specified_id': GelPointerReflection(
                    name='allow_user_specified_id',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'apply_access_policies': GelPointerReflection(
                    name='apply_access_policies',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'apply_access_policies_pg': GelPointerReflection(
                    name='apply_access_policies_pg',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'auth': GelPointerReflection(
                    name='auth',
                    type=SchemaPath.from_segments('cfg', 'Auth'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'auto_rebuild_query_cache': GelPointerReflection(
                    name='auto_rebuild_query_cache',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'auto_rebuild_query_cache_timeout': GelPointerReflection(
                    name='auto_rebuild_query_cache_timeout',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'cors_allow_origins': GelPointerReflection(
                    name='cors_allow_origins',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'current_email_provider_name': GelPointerReflection(
                    name='current_email_provider_name',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'default_statistics_target': GelPointerReflection(
                    name='default_statistics_target',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'default_transaction_access_mode': GelPointerReflection(
                    name='default_transaction_access_mode',
                    type=SchemaPath.from_segments('sys', 'TransactionAccessMode'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'default_transaction_deferrable': GelPointerReflection(
                    name='default_transaction_deferrable',
                    type=SchemaPath.from_segments('sys', 'TransactionDeferrability'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'default_transaction_isolation': GelPointerReflection(
                    name='default_transaction_isolation',
                    type=SchemaPath.from_segments('sys', 'TransactionIsolation'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'effective_cache_size': GelPointerReflection(
                    name='effective_cache_size',
                    type=SchemaPath.from_segments('cfg', 'memory'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'effective_io_concurrency': GelPointerReflection(
                    name='effective_io_concurrency',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'email_providers': GelPointerReflection(
                    name='email_providers',
                    type=SchemaPath.from_segments('cfg', 'EmailProviderConfig'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'extensions': GelPointerReflection(
                    name='extensions',
                    type=SchemaPath.from_segments('cfg', 'ExtensionConfig'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=True,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'force_database_error': GelPointerReflection(
                    name='force_database_error',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'http_max_connections': GelPointerReflection(
                    name='http_max_connections',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'listen_addresses': GelPointerReflection(
                    name='listen_addresses',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'listen_port': GelPointerReflection(
                    name='listen_port',
                    type=SchemaPath.from_segments('std', 'int32'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'maintenance_work_mem': GelPointerReflection(
                    name='maintenance_work_mem',
                    type=SchemaPath.from_segments('cfg', 'memory'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'query_cache_mode': GelPointerReflection(
                    name='query_cache_mode',
                    type=SchemaPath.from_segments('cfg', 'QueryCacheMode'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'query_cache_size': GelPointerReflection(
                    name='query_cache_size',
                    type=SchemaPath.from_segments('std', 'int32'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'query_execution_timeout': GelPointerReflection(
                    name='query_execution_timeout',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'query_work_mem': GelPointerReflection(
                    name='query_work_mem',
                    type=SchemaPath.from_segments('cfg', 'memory'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'session_idle_timeout': GelPointerReflection(
                    name='session_idle_timeout',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'session_idle_transaction_timeout': GelPointerReflection(
                    name='session_idle_transaction_timeout',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'shared_buffers': GelPointerReflection(
                    name='shared_buffers',
                    type=SchemaPath.from_segments('cfg', 'memory'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'simple_scoping': GelPointerReflection(
                    name='simple_scoping',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'store_migration_sdl': GelPointerReflection(
                    name='store_migration_sdl',
                    type=SchemaPath.from_segments('cfg', 'StoreMigrationSDL'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'track_query_stats': GelPointerReflection(
                    name='track_query_stats',
                    type=SchemaPath.from_segments('cfg', 'QueryStatsOption'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'warn_old_scoping': GelPointerReflection(
                    name='warn_old_scoping',
                    type=SchemaPath.from_segments('std', 'bool'),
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
                | __ConfigObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::AbstractConfig',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __AbstractConfig_default_shape__(
    __ConfigObject_default_shape__,
    __AbstractConfig_base_shape__
):
    class __defs__(__ConfigObject_default_shape__.__defs__):
        _pg_prepared_statement_cache_size = TypeAliasType('_pg_prepared_statement_cache_size', 'Property[std_shapes.int16, int]')
        allow_bare_ddl = TypeAliasType('allow_bare_ddl', 'OptionalProperty[AllowBareDDL, str]')
        allow_dml_in_functions = TypeAliasType('allow_dml_in_functions', 'OptionalProperty[std_shapes.bool, bool]')
        allow_user_specified_id = TypeAliasType('allow_user_specified_id', 'OptionalProperty[std_shapes.bool, bool]')
        apply_access_policies = TypeAliasType('apply_access_policies', 'OptionalProperty[std_shapes.bool, bool]')
        apply_access_policies_pg = TypeAliasType('apply_access_policies_pg', 'OptionalProperty[std_shapes.bool, bool]')
        auth = TypeAliasType('auth', 'OptionalMultiLink[Auth]')
        auto_rebuild_query_cache = TypeAliasType('auto_rebuild_query_cache', 'OptionalProperty[std_shapes.bool, bool]')
        auto_rebuild_query_cache_timeout = TypeAliasType('auto_rebuild_query_cache_timeout', 'OptionalProperty[std_shapes.duration, timedelta]')
        cors_allow_origins = TypeAliasType('cors_allow_origins', 'MultiProperty[std_shapes.str, str]')
        current_email_provider_name = TypeAliasType('current_email_provider_name', 'OptionalProperty[std_shapes.str, str]')
        default_statistics_target = TypeAliasType('default_statistics_target', 'OptionalProperty[std_shapes.int64, int]')
        default_transaction_access_mode = TypeAliasType('default_transaction_access_mode', 'Property[sys_shapes.TransactionAccessMode, str]')
        default_transaction_deferrable = TypeAliasType('default_transaction_deferrable', 'Property[sys_shapes.TransactionDeferrability, str]')
        default_transaction_isolation = TypeAliasType('default_transaction_isolation', 'Property[sys_shapes.TransactionIsolation, str]')
        effective_cache_size = TypeAliasType('effective_cache_size', 'OptionalProperty[memory, ConfigMemory]')
        effective_io_concurrency = TypeAliasType('effective_io_concurrency', 'OptionalProperty[std_shapes.int64, int]')
        email_providers = TypeAliasType('email_providers', 'OptionalMultiLink[EmailProviderConfig]')
        extensions = TypeAliasType('extensions', 'ComputedMultiLink[ExtensionConfig]')
        force_database_error = TypeAliasType('force_database_error', 'OptionalProperty[std_shapes.str, str]')
        http_max_connections = TypeAliasType('http_max_connections', 'OptionalProperty[std_shapes.int64, int]')
        listen_addresses = TypeAliasType('listen_addresses', 'MultiProperty[std_shapes.str, str]')
        listen_port = TypeAliasType('listen_port', 'Property[std_shapes.int32, int]')
        maintenance_work_mem = TypeAliasType('maintenance_work_mem', 'OptionalProperty[memory, ConfigMemory]')
        query_cache_mode = TypeAliasType('query_cache_mode', 'OptionalProperty[QueryCacheMode, str]')
        query_cache_size = TypeAliasType('query_cache_size', 'OptionalProperty[std_shapes.int32, int]')
        query_execution_timeout = TypeAliasType('query_execution_timeout', 'Property[std_shapes.duration, timedelta]')
        query_work_mem = TypeAliasType('query_work_mem', 'OptionalProperty[memory, ConfigMemory]')
        session_idle_timeout = TypeAliasType('session_idle_timeout', 'Property[std_shapes.duration, timedelta]')
        session_idle_transaction_timeout = TypeAliasType('session_idle_transaction_timeout', 'Property[std_shapes.duration, timedelta]')
        shared_buffers = TypeAliasType('shared_buffers', 'OptionalProperty[memory, ConfigMemory]')
        simple_scoping = TypeAliasType('simple_scoping', 'OptionalProperty[std_shapes.bool, bool]')
        store_migration_sdl = TypeAliasType('store_migration_sdl', 'OptionalProperty[StoreMigrationSDL, str]')
        track_query_stats = TypeAliasType('track_query_stats', 'OptionalProperty[QueryStatsOption, str]')
        warn_old_scoping = TypeAliasType('warn_old_scoping', 'OptionalProperty[std_shapes.bool, bool]')


class __AbstractConfig_backlinks__(__ConfigObject_backlinks__):
    class __gel_reflection__(__ConfigObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'AbstractConfig')
        type_name = SchemaPath.from_segments('cfg', 'AbstractConfig')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'cfg': GelPointerReflection(
                    name='cfg',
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
                | __ConfigObject_backlinks__.__gel_reflection__.pointers
            )

    cfg: ComputedMultiLink[std_shapes.BaseObject]

class AbstractConfig(
    __AbstractConfig_default_shape__,
    ConfigObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__AbstractConfig_backlinks__] = GelObjectBacklinksModelDescriptor[__AbstractConfig_backlinks__]()

    tname__: Literal["cfg::AbstractConfig"] = Field("cfg::AbstractConfig", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
            allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
            allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
            allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
            auth: Collection[Auth] = [],
            auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
            auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
            cors_allow_origins: Collection[str] = [],
            current_email_provider_name: str | None = None,
            default_statistics_target: int | None = None,
            default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
            effective_cache_size: ConfigMemory | None = None,
            effective_io_concurrency: int | None = None,
            email_providers: Collection[EmailProviderConfig] = [],
            force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
            http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
            listen_addresses: Collection[str] = [],
            listen_port: int | DefaultValue = DEFAULT_VALUE,
            maintenance_work_mem: ConfigMemory | None = None,
            query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
            query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
            query_execution_timeout: timedelta,
            query_work_mem: ConfigMemory | None = None,
            session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            shared_buffers: ConfigMemory | None = None,
            simple_scoping: bool | None = None,
            store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
            track_query_stats: str | None = None,
            warn_old_scoping: bool | None = None,
        ) -> None:
            """Create a new cfg::AbstractConfig object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
            auth: Collection[Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
            cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | None | UnspecifiedType = Unspecified,
            default_statistics_target: int | None | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
            email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | None | UnspecifiedType = Unspecified,
            http_max_connections: int | None | UnspecifiedType = Unspecified,
            listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
            listen_port: int | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            query_cache_mode: str | None | UnspecifiedType = Unspecified,
            query_cache_size: int | None | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
            simple_scoping: bool | None | UnspecifiedType = Unspecified,
            store_migration_sdl: str | None | UnspecifiedType = Unspecified,
            track_query_stats: str | None | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::AbstractConfig object with the matching `id`.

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
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::AbstractConfig instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::AbstractConfig instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::AbstractConfig instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(ConfigObject.__links__):
        pass

    class __shapes__(ConfigObject.__shapes__):
        class Base(
            __AbstractConfig_default_shape__,
            ConfigObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
                    allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
                    allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
                    allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
                    auth: Collection[Auth] = [],
                    auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
                    auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
                    cors_allow_origins: Collection[str] = [],
                    current_email_provider_name: str | None = None,
                    default_statistics_target: int | None = None,
                    default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
                    effective_cache_size: ConfigMemory | None = None,
                    effective_io_concurrency: int | None = None,
                    email_providers: Collection[EmailProviderConfig] = [],
                    force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
                    http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
                    listen_addresses: Collection[str] = [],
                    listen_port: int | DefaultValue = DEFAULT_VALUE,
                    maintenance_work_mem: ConfigMemory | None = None,
                    query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
                    query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
                    query_execution_timeout: timedelta,
                    query_work_mem: ConfigMemory | None = None,
                    session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    shared_buffers: ConfigMemory | None = None,
                    simple_scoping: bool | None = None,
                    store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
                    track_query_stats: str | None = None,
                    warn_old_scoping: bool | None = None,
                ) -> None:
                    """Create a new cfg::AbstractConfig object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
                    auth: Collection[Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
                    cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | None | UnspecifiedType = Unspecified,
                    default_statistics_target: int | None | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
                    email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | None | UnspecifiedType = Unspecified,
                    http_max_connections: int | None | UnspecifiedType = Unspecified,
                    listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
                    listen_port: int | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    query_cache_mode: str | None | UnspecifiedType = Unspecified,
                    query_cache_size: int | None | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
                    simple_scoping: bool | None | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | None | UnspecifiedType = Unspecified,
                    track_query_stats: str | None | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::AbstractConfig object with the matching `id`.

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
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::AbstractConfig instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::AbstractConfig instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::AbstractConfig instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, ConfigObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            ConfigObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ConfigObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ConfigObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            _pg_prepared_statement_cache_size: Property[std_shapes.int16, int]
            default_transaction_access_mode: Property[sys_shapes.TransactionAccessMode, str]
            default_transaction_deferrable: Property[sys_shapes.TransactionDeferrability, str]
            default_transaction_isolation: Property[sys_shapes.TransactionIsolation, str]
            listen_port: Property[std_shapes.int32, int]
            query_execution_timeout: Property[std_shapes.duration, timedelta]
            session_idle_timeout: Property[std_shapes.duration, timedelta]
            session_idle_transaction_timeout: Property[std_shapes.duration, timedelta]

        class PropsAsDeclared(
            Base,
            ConfigObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            _pg_prepared_statement_cache_size: Property[std_shapes.int16, int]
            allow_bare_ddl: OptionalProperty[AllowBareDDL, str]
            allow_dml_in_functions: OptionalProperty[std_shapes.bool, bool]
            allow_user_specified_id: OptionalProperty[std_shapes.bool, bool]
            apply_access_policies: OptionalProperty[std_shapes.bool, bool]
            apply_access_policies_pg: OptionalProperty[std_shapes.bool, bool]
            auto_rebuild_query_cache: OptionalProperty[std_shapes.bool, bool]
            auto_rebuild_query_cache_timeout: OptionalProperty[std_shapes.duration, timedelta]
            cors_allow_origins: MultiProperty[std_shapes.str, str]
            current_email_provider_name: OptionalProperty[std_shapes.str, str]
            default_statistics_target: OptionalProperty[std_shapes.int64, int]
            default_transaction_access_mode: Property[sys_shapes.TransactionAccessMode, str]
            default_transaction_deferrable: Property[sys_shapes.TransactionDeferrability, str]
            default_transaction_isolation: Property[sys_shapes.TransactionIsolation, str]
            effective_cache_size: OptionalProperty[memory, ConfigMemory]
            effective_io_concurrency: OptionalProperty[std_shapes.int64, int]
            force_database_error: OptionalProperty[std_shapes.str, str]
            http_max_connections: OptionalProperty[std_shapes.int64, int]
            listen_addresses: MultiProperty[std_shapes.str, str]
            listen_port: Property[std_shapes.int32, int]
            maintenance_work_mem: OptionalProperty[memory, ConfigMemory]
            query_cache_mode: OptionalProperty[QueryCacheMode, str]
            query_cache_size: OptionalProperty[std_shapes.int32, int]
            query_execution_timeout: Property[std_shapes.duration, timedelta]
            query_work_mem: OptionalProperty[memory, ConfigMemory]
            session_idle_timeout: Property[std_shapes.duration, timedelta]
            session_idle_transaction_timeout: Property[std_shapes.duration, timedelta]
            shared_buffers: OptionalProperty[memory, ConfigMemory]
            simple_scoping: OptionalProperty[std_shapes.bool, bool]
            store_migration_sdl: OptionalProperty[StoreMigrationSDL, str]
            track_query_stats: OptionalProperty[QueryStatsOption, str]
            warn_old_scoping: OptionalProperty[std_shapes.bool, bool]

        class PropsAsOptional(
            Base,
            ConfigObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            _pg_prepared_statement_cache_size: OptionalProperty[std_shapes.int16, int]
            allow_bare_ddl: OptionalProperty[AllowBareDDL, str]
            allow_dml_in_functions: OptionalProperty[std_shapes.bool, bool]
            allow_user_specified_id: OptionalProperty[std_shapes.bool, bool]
            apply_access_policies: OptionalProperty[std_shapes.bool, bool]
            apply_access_policies_pg: OptionalProperty[std_shapes.bool, bool]
            auto_rebuild_query_cache: OptionalProperty[std_shapes.bool, bool]
            auto_rebuild_query_cache_timeout: OptionalProperty[std_shapes.duration, timedelta]
            cors_allow_origins: MultiProperty[std_shapes.str, str]
            current_email_provider_name: OptionalProperty[std_shapes.str, str]
            default_statistics_target: OptionalProperty[std_shapes.int64, int]
            default_transaction_access_mode: OptionalProperty[sys_shapes.TransactionAccessMode, str]
            default_transaction_deferrable: OptionalProperty[sys_shapes.TransactionDeferrability, str]
            default_transaction_isolation: OptionalProperty[sys_shapes.TransactionIsolation, str]
            effective_cache_size: OptionalProperty[memory, ConfigMemory]
            effective_io_concurrency: OptionalProperty[std_shapes.int64, int]
            force_database_error: OptionalProperty[std_shapes.str, str]
            http_max_connections: OptionalProperty[std_shapes.int64, int]
            listen_addresses: MultiProperty[std_shapes.str, str]
            listen_port: OptionalProperty[std_shapes.int32, int]
            maintenance_work_mem: OptionalProperty[memory, ConfigMemory]
            query_cache_mode: OptionalProperty[QueryCacheMode, str]
            query_cache_size: OptionalProperty[std_shapes.int32, int]
            query_execution_timeout: OptionalProperty[std_shapes.duration, timedelta]
            query_work_mem: OptionalProperty[memory, ConfigMemory]
            session_idle_timeout: OptionalProperty[std_shapes.duration, timedelta]
            session_idle_transaction_timeout: OptionalProperty[std_shapes.duration, timedelta]
            shared_buffers: OptionalProperty[memory, ConfigMemory]
            simple_scoping: OptionalProperty[std_shapes.bool, bool]
            store_migration_sdl: OptionalProperty[StoreMigrationSDL, str]
            track_query_stats: OptionalProperty[QueryStatsOption, str]
            warn_old_scoping: OptionalProperty[std_shapes.bool, bool]

        class RequiredLinks(
            Base,
            ConfigObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            ConfigObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            auth: OptionalMultiLink[cfg_.Auth]
            email_providers: OptionalMultiLink[cfg_.EmailProviderConfig]
            extensions: ComputedMultiLink[cfg_.ExtensionConfig]

        class LinksAsOptional(
            Base,
            ConfigObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            auth: OptionalMultiLink[cfg_.Auth]
            email_providers: OptionalMultiLink[cfg_.EmailProviderConfig]
            extensions: ComputedMultiLink[cfg_.ExtensionConfig]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ConfigObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ConfigObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ConfigObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    AbstractConfig.__shapes__.RequiredId = AbstractConfig



#
# type cfg::Auth
#
class __Auth_base_shape__(__ConfigObject_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__ConfigObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Auth')
        type_name = SchemaPath.from_segments('cfg', 'Auth')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'comment': GelPointerReflection(
                    name='comment',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=True,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'method': GelPointerReflection(
                    name='method',
                    type=SchemaPath.from_segments('cfg', 'AuthMethod'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=True,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'priority': GelPointerReflection(
                    name='priority',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=True,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'user': GelPointerReflection(
                    name='user',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=True,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __ConfigObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::Auth',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Auth_default_shape__(
    __ConfigObject_default_shape__,
    __Auth_base_shape__
):
    class __defs__(__ConfigObject_default_shape__.__defs__):
        comment = TypeAliasType('comment', 'OptionalProperty[std_shapes.str, str]')
        method = TypeAliasType('method', 'OptionalLink[AuthMethod]')
        priority = TypeAliasType('priority', 'Property[std_shapes.int64, int]')
        user = TypeAliasType('user', 'MultiProperty[std_shapes.str, str]')


class __Auth_backlinks__(__ConfigObject_backlinks__):
    class __gel_reflection__(__ConfigObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Auth')
        type_name = SchemaPath.from_segments('cfg', 'Auth')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'auth': GelPointerReflection(
                    name='auth',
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
                | __ConfigObject_backlinks__.__gel_reflection__.pointers
            )

    auth: ComputedMultiLink[std_shapes.BaseObject]

class Auth(__Auth_default_shape__, ConfigObject, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Auth_backlinks__] = GelObjectBacklinksModelDescriptor[__Auth_backlinks__]()

    tname__: Literal["cfg::Auth"] = Field("cfg::Auth", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            comment: str | None = None,
            method: AuthMethod | None = None,
            priority: int,
            user: Collection[str] | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new cfg::Auth object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            comment: str | None | UnspecifiedType = Unspecified,
            method: AuthMethod | None | UnspecifiedType = Unspecified,
            priority: int | UnspecifiedType = Unspecified,
            user: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::Auth object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::Auth instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            comment: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            method: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.AuthMethod] | UnspecifiedType = Unspecified,
            priority: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            user: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::Auth instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            comment: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            method: type[cfg.AuthMethod] | UnspecifiedType = Unspecified,
            priority: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            user: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::Auth instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            comment: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            priority: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            user: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(ConfigObject.__links__):
        pass

    class __shapes__(ConfigObject.__shapes__):
        class Base(
            __Auth_default_shape__,
            ConfigObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    comment: str | None = None,
                    method: AuthMethod | None = None,
                    priority: int,
                    user: Collection[str] | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new cfg::Auth object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    comment: str | None | UnspecifiedType = Unspecified,
                    method: AuthMethod | None | UnspecifiedType = Unspecified,
                    priority: int | UnspecifiedType = Unspecified,
                    user: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::Auth object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::Auth instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    comment: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    method: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.AuthMethod] | UnspecifiedType = Unspecified,
                    priority: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    user: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::Auth instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    comment: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    method: type[cfg.AuthMethod] | UnspecifiedType = Unspecified,
                    priority: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    user: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::Auth instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    comment: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    priority: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    user: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, ConfigObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            ConfigObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ConfigObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ConfigObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            priority: Property[std_shapes.int64, int]

        class PropsAsDeclared(
            Base,
            ConfigObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            comment: OptionalProperty[std_shapes.str, str]
            priority: Property[std_shapes.int64, int]
            user: MultiProperty[std_shapes.str, str]

        class PropsAsOptional(
            Base,
            ConfigObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            comment: OptionalProperty[std_shapes.str, str]
            priority: OptionalProperty[std_shapes.int64, int]
            user: MultiProperty[std_shapes.str, str]

        class RequiredLinks(
            Base,
            ConfigObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            ConfigObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            method: OptionalLink[cfg_.AuthMethod]

        class LinksAsOptional(
            Base,
            ConfigObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            method: OptionalLink[cfg_.AuthMethod]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ConfigObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ConfigObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ConfigObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Auth.__shapes__.RequiredId = Auth



#
# type cfg::AuthMethod
#
class __AuthMethod_base_shape__(__ConfigObject_base_shape__):
    class __gel_reflection__(__ConfigObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'AuthMethod')
        type_name = SchemaPath.from_segments('cfg', 'AuthMethod')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'transports': GelPointerReflection(
                    name='transports',
                    type=SchemaPath.from_segments('cfg', 'ConnectionTransport'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=True,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __ConfigObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::AuthMethod',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __AuthMethod_default_shape__(
    __ConfigObject_default_shape__,
    __AuthMethod_base_shape__
):
    class __defs__(__ConfigObject_default_shape__.__defs__):
        transports = TypeAliasType('transports', 'MultiProperty[ConnectionTransport, str]')


class __AuthMethod_backlinks__(__ConfigObject_backlinks__):
    class __gel_reflection__(__ConfigObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'AuthMethod')
        type_name = SchemaPath.from_segments('cfg', 'AuthMethod')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'method': GelPointerReflection(
                    name='method',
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
                | __ConfigObject_backlinks__.__gel_reflection__.pointers
            )

    method: ComputedMultiLink[std_shapes.BaseObject]

class AuthMethod(
    __AuthMethod_default_shape__,
    ConfigObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__AuthMethod_backlinks__] = GelObjectBacklinksModelDescriptor[__AuthMethod_backlinks__]()

    tname__: Literal["cfg::AuthMethod"] = Field("cfg::AuthMethod", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(self, /, *, transports: Collection[str] = [],) -> None:  # type: ignore [misc, override, unused-ignore]
            """Create a new cfg::AuthMethod object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            transports: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::AuthMethod object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::AuthMethod instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::AuthMethod instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::AuthMethod instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(ConfigObject.__links__):
        pass

    class __shapes__(ConfigObject.__shapes__):
        class Base(
            __AuthMethod_default_shape__,
            ConfigObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    transports: Collection[str] = [],
                ) -> None:
                    """Create a new cfg::AuthMethod object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    transports: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::AuthMethod object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::AuthMethod instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::AuthMethod instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::AuthMethod instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, ConfigObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            ConfigObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ConfigObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ConfigObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            ConfigObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class PropsAsOptional(
            Base,
            ConfigObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class RequiredLinks(
            Base,
            ConfigObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            ConfigObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            ConfigObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ConfigObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ConfigObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ConfigObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    AuthMethod.__shapes__.RequiredId = AuthMethod



#
# type cfg::EmailProviderConfig
#
class __EmailProviderConfig_base_shape__(__ConfigObject_base_shape__):
    class __gel_reflection__(__ConfigObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'EmailProviderConfig')
        type_name = SchemaPath.from_segments('cfg', 'EmailProviderConfig')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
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
                | __ConfigObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::EmailProviderConfig',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __EmailProviderConfig_default_shape__(
    __ConfigObject_default_shape__,
    __EmailProviderConfig_base_shape__
):
    class __defs__(__ConfigObject_default_shape__.__defs__):
        name = TypeAliasType('name', 'Property[std_shapes.str, str]')


class __EmailProviderConfig_backlinks__(__ConfigObject_backlinks__):
    class __gel_reflection__(__ConfigObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'EmailProviderConfig')
        type_name = SchemaPath.from_segments('cfg', 'EmailProviderConfig')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'email_providers': GelPointerReflection(
                    name='email_providers',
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
                | __ConfigObject_backlinks__.__gel_reflection__.pointers
            )

    email_providers: ComputedMultiLink[std_shapes.BaseObject]

class EmailProviderConfig(
    __EmailProviderConfig_default_shape__,
    ConfigObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__EmailProviderConfig_backlinks__] = GelObjectBacklinksModelDescriptor[__EmailProviderConfig_backlinks__]()

    tname__: Literal["cfg::EmailProviderConfig"] = Field("cfg::EmailProviderConfig", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(self, /, *, name: str,) -> None:  # type: ignore [misc, override, unused-ignore]
            """Create a new cfg::EmailProviderConfig object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            name: str | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::EmailProviderConfig object with the matching `id`.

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
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::EmailProviderConfig instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::EmailProviderConfig instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::EmailProviderConfig instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(ConfigObject.__links__):
        pass

    class __shapes__(ConfigObject.__shapes__):
        class Base(
            __EmailProviderConfig_default_shape__,
            ConfigObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(self, /, *, name: str,) -> None:  # type: ignore [misc, override, unused-ignore]
                    """Create a new cfg::EmailProviderConfig object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    name: str | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::EmailProviderConfig object with the matching `id`.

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
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::EmailProviderConfig instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::EmailProviderConfig instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::EmailProviderConfig instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, ConfigObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            ConfigObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ConfigObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ConfigObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            name: Property[std_shapes.str, str]

        class PropsAsDeclared(
            Base,
            ConfigObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            name: Property[std_shapes.str, str]

        class PropsAsOptional(
            Base,
            ConfigObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            name: OptionalProperty[std_shapes.str, str]

        class RequiredLinks(
            Base,
            ConfigObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            ConfigObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            ConfigObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ConfigObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ConfigObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ConfigObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    EmailProviderConfig.__shapes__.RequiredId = EmailProviderConfig



#
# type cfg::ExtensionConfig
#
class __ExtensionConfig_base_shape__(__ConfigObject_base_shape__):
    class __gel_reflection__(__ConfigObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'ExtensionConfig')
        type_name = SchemaPath.from_segments('cfg', 'ExtensionConfig')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'cfg': GelPointerReflection(
                    name='cfg',
                    type=SchemaPath.from_segments('cfg', 'AbstractConfig'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __ConfigObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::ExtensionConfig',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __ExtensionConfig_default_shape__(
    __ConfigObject_default_shape__,
    __ExtensionConfig_base_shape__
):
    class __defs__(__ConfigObject_default_shape__.__defs__):
        cfg = TypeAliasType('cfg', 'AbstractConfig')


class __ExtensionConfig_backlinks__(__ConfigObject_backlinks__):
    class __gel_reflection__(__ConfigObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'ExtensionConfig')
        type_name = SchemaPath.from_segments('cfg', 'ExtensionConfig')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'extensions': GelPointerReflection(
                    name='extensions',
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
                | __ConfigObject_backlinks__.__gel_reflection__.pointers
            )

    extensions: ComputedMultiLink[std_shapes.BaseObject]

class ExtensionConfig(
    __ExtensionConfig_default_shape__,
    ConfigObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__ExtensionConfig_backlinks__] = GelObjectBacklinksModelDescriptor[__ExtensionConfig_backlinks__]()

    tname__: Literal["cfg::ExtensionConfig"] = Field("cfg::ExtensionConfig", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(self, /, *, cfg: AbstractConfig | None = None,) -> None:  # type: ignore [misc, override, unused-ignore]
            """Create a new cfg::ExtensionConfig object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            cfg: AbstractConfig | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::ExtensionConfig object with the matching `id`.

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
            cfg: type[cfg.AbstractConfig] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::ExtensionConfig instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            cfg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.AbstractConfig] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::ExtensionConfig instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            cfg: type[cfg.AbstractConfig] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::ExtensionConfig instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(ConfigObject.__links__):
        pass

    class __shapes__(ConfigObject.__shapes__):
        class Base(
            __ExtensionConfig_default_shape__,
            ConfigObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    cfg: AbstractConfig | None = None,
                ) -> None:
                    """Create a new cfg::ExtensionConfig object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    cfg: AbstractConfig | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::ExtensionConfig object with the matching `id`.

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
                    cfg: type[cfg.AbstractConfig] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::ExtensionConfig instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    cfg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.AbstractConfig] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::ExtensionConfig instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    cfg: type[cfg.AbstractConfig] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::ExtensionConfig instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, ConfigObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            ConfigObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ConfigObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ConfigObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            ConfigObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            ConfigObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            ConfigObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            cfg: cfg_.AbstractConfig

        class LinksAsDeclared(
            Base,
            ConfigObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            cfg: cfg_.AbstractConfig

        class LinksAsOptional(
            Base,
            ConfigObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            cfg: cfg_.AbstractConfig

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ConfigObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ConfigObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ConfigObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    ExtensionConfig.__shapes__.RequiredId = ExtensionConfig



#
# type cfg::Config
#
class __Config_base_shape__(__AbstractConfig_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AbstractConfig_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Config')
        type_name = SchemaPath.from_segments('cfg', 'Config')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AbstractConfig_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::Config',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Config_default_shape__(
    __AbstractConfig_default_shape__,
    __Config_base_shape__
):
    class __defs__(__AbstractConfig_default_shape__.__defs__):
        pass


class __Config_backlinks__(__AbstractConfig_backlinks__):
    class __gel_reflection__(__AbstractConfig_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Config')
        type_name = SchemaPath.from_segments('cfg', 'Config')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AbstractConfig_backlinks__.__gel_reflection__.pointers
            )


class Config(
    __Config_default_shape__,
    AbstractConfig,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Config_backlinks__] = GelObjectBacklinksModelDescriptor[__Config_backlinks__]()

    tname__: Literal["cfg::Config"] = Field("cfg::Config", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
            allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
            allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
            allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
            auth: Collection[Auth] = [],
            auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
            auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
            cors_allow_origins: Collection[str] = [],
            current_email_provider_name: str | None = None,
            default_statistics_target: int | None = None,
            default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
            effective_cache_size: ConfigMemory | None = None,
            effective_io_concurrency: int | None = None,
            email_providers: Collection[EmailProviderConfig] = [],
            force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
            http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
            listen_addresses: Collection[str] = [],
            listen_port: int | DefaultValue = DEFAULT_VALUE,
            maintenance_work_mem: ConfigMemory | None = None,
            query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
            query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
            query_execution_timeout: timedelta,
            query_work_mem: ConfigMemory | None = None,
            session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            shared_buffers: ConfigMemory | None = None,
            simple_scoping: bool | None = None,
            store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
            track_query_stats: str | None = None,
            warn_old_scoping: bool | None = None,
        ) -> None:
            """Create a new cfg::Config object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
            auth: Collection[Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
            cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | None | UnspecifiedType = Unspecified,
            default_statistics_target: int | None | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
            email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | None | UnspecifiedType = Unspecified,
            http_max_connections: int | None | UnspecifiedType = Unspecified,
            listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
            listen_port: int | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            query_cache_mode: str | None | UnspecifiedType = Unspecified,
            query_cache_size: int | None | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
            simple_scoping: bool | None | UnspecifiedType = Unspecified,
            store_migration_sdl: str | None | UnspecifiedType = Unspecified,
            track_query_stats: str | None | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::Config object with the matching `id`.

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
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::Config instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::Config instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::Config instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AbstractConfig.__links__):
        pass

    class __shapes__(AbstractConfig.__shapes__):
        class Base(
            __Config_default_shape__,
            AbstractConfig.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
                    allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
                    allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
                    allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
                    auth: Collection[Auth] = [],
                    auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
                    auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
                    cors_allow_origins: Collection[str] = [],
                    current_email_provider_name: str | None = None,
                    default_statistics_target: int | None = None,
                    default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
                    effective_cache_size: ConfigMemory | None = None,
                    effective_io_concurrency: int | None = None,
                    email_providers: Collection[EmailProviderConfig] = [],
                    force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
                    http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
                    listen_addresses: Collection[str] = [],
                    listen_port: int | DefaultValue = DEFAULT_VALUE,
                    maintenance_work_mem: ConfigMemory | None = None,
                    query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
                    query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
                    query_execution_timeout: timedelta,
                    query_work_mem: ConfigMemory | None = None,
                    session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    shared_buffers: ConfigMemory | None = None,
                    simple_scoping: bool | None = None,
                    store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
                    track_query_stats: str | None = None,
                    warn_old_scoping: bool | None = None,
                ) -> None:
                    """Create a new cfg::Config object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
                    auth: Collection[Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
                    cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | None | UnspecifiedType = Unspecified,
                    default_statistics_target: int | None | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
                    email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | None | UnspecifiedType = Unspecified,
                    http_max_connections: int | None | UnspecifiedType = Unspecified,
                    listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
                    listen_port: int | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    query_cache_mode: str | None | UnspecifiedType = Unspecified,
                    query_cache_size: int | None | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
                    simple_scoping: bool | None | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | None | UnspecifiedType = Unspecified,
                    track_query_stats: str | None | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::Config object with the matching `id`.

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
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::Config instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::Config instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::Config instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AbstractConfig.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AbstractConfig.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AbstractConfig.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AbstractConfig.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AbstractConfig.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            AbstractConfig.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            AbstractConfig.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AbstractConfig.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AbstractConfig.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AbstractConfig.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AbstractConfig.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AbstractConfig.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Config.__shapes__.RequiredId = Config



#
# type cfg::DatabaseConfig
#
class __DatabaseConfig_base_shape__(__AbstractConfig_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AbstractConfig_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'DatabaseConfig')
        type_name = SchemaPath.from_segments('cfg', 'DatabaseConfig')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AbstractConfig_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::DatabaseConfig',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __DatabaseConfig_default_shape__(
    __AbstractConfig_default_shape__,
    __DatabaseConfig_base_shape__
):
    class __defs__(__AbstractConfig_default_shape__.__defs__):
        pass


class __DatabaseConfig_backlinks__(__AbstractConfig_backlinks__):
    class __gel_reflection__(__AbstractConfig_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'DatabaseConfig')
        type_name = SchemaPath.from_segments('cfg', 'DatabaseConfig')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AbstractConfig_backlinks__.__gel_reflection__.pointers
            )


class DatabaseConfig(
    __DatabaseConfig_default_shape__,
    AbstractConfig,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__DatabaseConfig_backlinks__] = GelObjectBacklinksModelDescriptor[__DatabaseConfig_backlinks__]()

    tname__: Literal["cfg::DatabaseConfig"] = Field("cfg::DatabaseConfig", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
            allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
            allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
            allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
            auth: Collection[Auth] = [],
            auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
            auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
            cors_allow_origins: Collection[str] = [],
            current_email_provider_name: str | None = None,
            default_statistics_target: int | None = None,
            default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
            effective_cache_size: ConfigMemory | None = None,
            effective_io_concurrency: int | None = None,
            email_providers: Collection[EmailProviderConfig] = [],
            force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
            http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
            listen_addresses: Collection[str] = [],
            listen_port: int | DefaultValue = DEFAULT_VALUE,
            maintenance_work_mem: ConfigMemory | None = None,
            query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
            query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
            query_execution_timeout: timedelta,
            query_work_mem: ConfigMemory | None = None,
            session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            shared_buffers: ConfigMemory | None = None,
            simple_scoping: bool | None = None,
            store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
            track_query_stats: str | None = None,
            warn_old_scoping: bool | None = None,
        ) -> None:
            """Create a new cfg::DatabaseConfig object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
            auth: Collection[Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
            cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | None | UnspecifiedType = Unspecified,
            default_statistics_target: int | None | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
            email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | None | UnspecifiedType = Unspecified,
            http_max_connections: int | None | UnspecifiedType = Unspecified,
            listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
            listen_port: int | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            query_cache_mode: str | None | UnspecifiedType = Unspecified,
            query_cache_size: int | None | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
            simple_scoping: bool | None | UnspecifiedType = Unspecified,
            store_migration_sdl: str | None | UnspecifiedType = Unspecified,
            track_query_stats: str | None | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::DatabaseConfig object with the matching `id`.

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
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::DatabaseConfig instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::DatabaseConfig instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::DatabaseConfig instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AbstractConfig.__links__):
        pass

    class __shapes__(AbstractConfig.__shapes__):
        class Base(
            __DatabaseConfig_default_shape__,
            AbstractConfig.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
                    allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
                    allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
                    allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
                    auth: Collection[Auth] = [],
                    auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
                    auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
                    cors_allow_origins: Collection[str] = [],
                    current_email_provider_name: str | None = None,
                    default_statistics_target: int | None = None,
                    default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
                    effective_cache_size: ConfigMemory | None = None,
                    effective_io_concurrency: int | None = None,
                    email_providers: Collection[EmailProviderConfig] = [],
                    force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
                    http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
                    listen_addresses: Collection[str] = [],
                    listen_port: int | DefaultValue = DEFAULT_VALUE,
                    maintenance_work_mem: ConfigMemory | None = None,
                    query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
                    query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
                    query_execution_timeout: timedelta,
                    query_work_mem: ConfigMemory | None = None,
                    session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    shared_buffers: ConfigMemory | None = None,
                    simple_scoping: bool | None = None,
                    store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
                    track_query_stats: str | None = None,
                    warn_old_scoping: bool | None = None,
                ) -> None:
                    """Create a new cfg::DatabaseConfig object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
                    auth: Collection[Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
                    cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | None | UnspecifiedType = Unspecified,
                    default_statistics_target: int | None | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
                    email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | None | UnspecifiedType = Unspecified,
                    http_max_connections: int | None | UnspecifiedType = Unspecified,
                    listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
                    listen_port: int | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    query_cache_mode: str | None | UnspecifiedType = Unspecified,
                    query_cache_size: int | None | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
                    simple_scoping: bool | None | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | None | UnspecifiedType = Unspecified,
                    track_query_stats: str | None | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::DatabaseConfig object with the matching `id`.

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
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::DatabaseConfig instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::DatabaseConfig instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::DatabaseConfig instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AbstractConfig.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AbstractConfig.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AbstractConfig.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AbstractConfig.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AbstractConfig.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            AbstractConfig.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            AbstractConfig.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AbstractConfig.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AbstractConfig.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AbstractConfig.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AbstractConfig.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AbstractConfig.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    DatabaseConfig.__shapes__.RequiredId = DatabaseConfig



#
# type cfg::InstanceConfig
#
class __InstanceConfig_base_shape__(__AbstractConfig_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AbstractConfig_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'InstanceConfig')
        type_name = SchemaPath.from_segments('cfg', 'InstanceConfig')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AbstractConfig_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::InstanceConfig',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __InstanceConfig_default_shape__(
    __AbstractConfig_default_shape__,
    __InstanceConfig_base_shape__
):
    class __defs__(__AbstractConfig_default_shape__.__defs__):
        pass


class __InstanceConfig_backlinks__(__AbstractConfig_backlinks__):
    class __gel_reflection__(__AbstractConfig_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'InstanceConfig')
        type_name = SchemaPath.from_segments('cfg', 'InstanceConfig')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AbstractConfig_backlinks__.__gel_reflection__.pointers
            )


class InstanceConfig(
    __InstanceConfig_default_shape__,
    AbstractConfig,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__InstanceConfig_backlinks__] = GelObjectBacklinksModelDescriptor[__InstanceConfig_backlinks__]()

    tname__: Literal["cfg::InstanceConfig"] = Field("cfg::InstanceConfig", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
            allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
            allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
            allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
            apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
            auth: Collection[Auth] = [],
            auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
            auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
            cors_allow_origins: Collection[str] = [],
            current_email_provider_name: str | None = None,
            default_statistics_target: int | None = None,
            default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
            default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
            effective_cache_size: ConfigMemory | None = None,
            effective_io_concurrency: int | None = None,
            email_providers: Collection[EmailProviderConfig] = [],
            force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
            http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
            listen_addresses: Collection[str] = [],
            listen_port: int | DefaultValue = DEFAULT_VALUE,
            maintenance_work_mem: ConfigMemory | None = None,
            query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
            query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
            query_execution_timeout: timedelta,
            query_work_mem: ConfigMemory | None = None,
            session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
            shared_buffers: ConfigMemory | None = None,
            simple_scoping: bool | None = None,
            store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
            track_query_stats: str | None = None,
            warn_old_scoping: bool | None = None,
        ) -> None:
            """Create a new cfg::InstanceConfig object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies: bool | None | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
            auth: Collection[Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
            cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | None | UnspecifiedType = Unspecified,
            default_statistics_target: int | None | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
            email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | None | UnspecifiedType = Unspecified,
            http_max_connections: int | None | UnspecifiedType = Unspecified,
            listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
            listen_port: int | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            query_cache_mode: str | None | UnspecifiedType = Unspecified,
            query_cache_size: int | None | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
            simple_scoping: bool | None | UnspecifiedType = Unspecified,
            store_migration_sdl: str | None | UnspecifiedType = Unspecified,
            track_query_stats: str | None | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::InstanceConfig object with the matching `id`.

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
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::InstanceConfig instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::InstanceConfig instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
            allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
            default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
            effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
            extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
            force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
            query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
            simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
            track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
            warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::InstanceConfig instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AbstractConfig.__links__):
        pass

    class __shapes__(AbstractConfig.__shapes__):
        class Base(
            __InstanceConfig_default_shape__,
            AbstractConfig.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    _pg_prepared_statement_cache_size: int | DefaultValue = DEFAULT_VALUE,
                    allow_bare_ddl: str | None | DefaultValue = DEFAULT_VALUE,
                    allow_dml_in_functions: bool | None | DefaultValue = DEFAULT_VALUE,
                    allow_user_specified_id: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies: bool | None | DefaultValue = DEFAULT_VALUE,
                    apply_access_policies_pg: bool | None | DefaultValue = DEFAULT_VALUE,
                    auth: Collection[Auth] = [],
                    auto_rebuild_query_cache: bool | None | DefaultValue = DEFAULT_VALUE,
                    auto_rebuild_query_cache_timeout: timedelta | None | DefaultValue = DEFAULT_VALUE,
                    cors_allow_origins: Collection[str] = [],
                    current_email_provider_name: str | None = None,
                    default_statistics_target: int | None = None,
                    default_transaction_access_mode: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_deferrable: str | DefaultValue = DEFAULT_VALUE,
                    default_transaction_isolation: str | DefaultValue = DEFAULT_VALUE,
                    effective_cache_size: ConfigMemory | None = None,
                    effective_io_concurrency: int | None = None,
                    email_providers: Collection[EmailProviderConfig] = [],
                    force_database_error: str | None | DefaultValue = DEFAULT_VALUE,
                    http_max_connections: int | None | DefaultValue = DEFAULT_VALUE,
                    listen_addresses: Collection[str] = [],
                    listen_port: int | DefaultValue = DEFAULT_VALUE,
                    maintenance_work_mem: ConfigMemory | None = None,
                    query_cache_mode: str | None | DefaultValue = DEFAULT_VALUE,
                    query_cache_size: int | None | DefaultValue = DEFAULT_VALUE,
                    query_execution_timeout: timedelta,
                    query_work_mem: ConfigMemory | None = None,
                    session_idle_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    session_idle_transaction_timeout: timedelta | DefaultValue = DEFAULT_VALUE,
                    shared_buffers: ConfigMemory | None = None,
                    simple_scoping: bool | None = None,
                    store_migration_sdl: str | None | DefaultValue = DEFAULT_VALUE,
                    track_query_stats: str | None = None,
                    warn_old_scoping: bool | None = None,
                ) -> None:
                    """Create a new cfg::InstanceConfig object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    _pg_prepared_statement_cache_size: int | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | None | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | None | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | None | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | None | UnspecifiedType = Unspecified,
                    auth: Collection[Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | None | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | None | UnspecifiedType = Unspecified,
                    cors_allow_origins: Collection[str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | None | UnspecifiedType = Unspecified,
                    default_statistics_target: int | None | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | None | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | None | UnspecifiedType = Unspecified,
                    email_providers: Collection[EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | None | UnspecifiedType = Unspecified,
                    http_max_connections: int | None | UnspecifiedType = Unspecified,
                    listen_addresses: Collection[str] | UnspecifiedType = Unspecified,
                    listen_port: int | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    query_cache_mode: str | None | UnspecifiedType = Unspecified,
                    query_cache_size: int | None | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | None | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | None | UnspecifiedType = Unspecified,
                    simple_scoping: bool | None | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | None | UnspecifiedType = Unspecified,
                    track_query_stats: str | None | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::InstanceConfig object with the matching `id`.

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
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::InstanceConfig instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::InstanceConfig instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: int | type[std_shapes.int16] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: str | type[AllowBareDDL] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auth: type[cfg.Auth] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    cors_allow_origins: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    default_statistics_target: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: str | type[sys_shapes.TransactionAccessMode] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: str | type[sys_shapes.TransactionDeferrability] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: str | type[sys_shapes.TransactionIsolation] | UnspecifiedType = Unspecified,
                    effective_cache_size: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    email_providers: type[cfg.EmailProviderConfig] | UnspecifiedType = Unspecified,
                    extensions: type[cfg.ExtensionConfig] | UnspecifiedType = Unspecified,
                    force_database_error: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    http_max_connections: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    listen_addresses: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    listen_port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    query_cache_mode: str | type[QueryCacheMode] | UnspecifiedType = Unspecified,
                    query_cache_size: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    query_execution_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    query_work_mem: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    session_idle_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    shared_buffers: ConfigMemory | type[memory] | UnspecifiedType = Unspecified,
                    simple_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    store_migration_sdl: str | type[StoreMigrationSDL] | UnspecifiedType = Unspecified,
                    track_query_stats: str | type[QueryStatsOption] | UnspecifiedType = Unspecified,
                    warn_old_scoping: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::InstanceConfig instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    _pg_prepared_statement_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_bare_ddl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_dml_in_functions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    allow_user_specified_id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    auto_rebuild_query_cache_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    cors_allow_origins: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    current_email_provider_name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_statistics_target: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_access_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_deferrable: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_transaction_isolation: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    effective_io_concurrency: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    force_database_error: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    http_max_connections: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_addresses: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    listen_port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    maintenance_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_mode: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_cache_size: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_execution_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_work_mem: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    session_idle_transaction_timeout: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    shared_buffers: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    simple_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    store_migration_sdl: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    track_query_stats: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    warn_old_scoping: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AbstractConfig.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AbstractConfig.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AbstractConfig.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AbstractConfig.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AbstractConfig.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            AbstractConfig.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            AbstractConfig.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AbstractConfig.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AbstractConfig.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AbstractConfig.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AbstractConfig.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AbstractConfig.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    InstanceConfig.__shapes__.RequiredId = InstanceConfig



#
# type cfg::JWT
#
class __JWT_base_shape__(__AuthMethod_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AuthMethod_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'JWT')
        type_name = SchemaPath.from_segments('cfg', 'JWT')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'transports': GelPointerReflection(
                    name='transports',
                    type=SchemaPath.from_segments('cfg', 'ConnectionTransport'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=True,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __AuthMethod_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::JWT',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __JWT_default_shape__(__AuthMethod_default_shape__, __JWT_base_shape__):
    class __defs__(__AuthMethod_default_shape__.__defs__):
        transports = TypeAliasType('transports', 'MultiProperty[ConnectionTransport, str]')


class __JWT_backlinks__(__AuthMethod_backlinks__):
    class __gel_reflection__(__AuthMethod_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'JWT')
        type_name = SchemaPath.from_segments('cfg', 'JWT')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AuthMethod_backlinks__.__gel_reflection__.pointers
            )


class JWT(__JWT_default_shape__, AuthMethod, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__JWT_backlinks__] = GelObjectBacklinksModelDescriptor[__JWT_backlinks__]()

    tname__: Literal["cfg::JWT"] = Field("cfg::JWT", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new cfg::JWT object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            transports: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::JWT object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::JWT instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::JWT instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::JWT instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AuthMethod.__links__):
        pass

    class __shapes__(AuthMethod.__shapes__):
        class Base(
            __JWT_default_shape__,
            AuthMethod.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new cfg::JWT object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    transports: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::JWT object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::JWT instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::JWT instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::JWT instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AuthMethod.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AuthMethod.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AuthMethod.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AuthMethod.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AuthMethod.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class PropsAsOptional(
            Base,
            AuthMethod.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class RequiredLinks(
            Base,
            AuthMethod.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AuthMethod.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AuthMethod.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AuthMethod.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AuthMethod.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AuthMethod.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    JWT.__shapes__.RequiredId = JWT



#
# type cfg::Password
#
class __Password_base_shape__(__AuthMethod_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AuthMethod_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Password')
        type_name = SchemaPath.from_segments('cfg', 'Password')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'transports': GelPointerReflection(
                    name='transports',
                    type=SchemaPath.from_segments('cfg', 'ConnectionTransport'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=True,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __AuthMethod_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::Password',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Password_default_shape__(
    __AuthMethod_default_shape__,
    __Password_base_shape__
):
    class __defs__(__AuthMethod_default_shape__.__defs__):
        transports = TypeAliasType('transports', 'MultiProperty[ConnectionTransport, str]')


class __Password_backlinks__(__AuthMethod_backlinks__):
    class __gel_reflection__(__AuthMethod_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Password')
        type_name = SchemaPath.from_segments('cfg', 'Password')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AuthMethod_backlinks__.__gel_reflection__.pointers
            )


class Password(
    __Password_default_shape__,
    AuthMethod,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Password_backlinks__] = GelObjectBacklinksModelDescriptor[__Password_backlinks__]()

    tname__: Literal["cfg::Password"] = Field("cfg::Password", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new cfg::Password object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            transports: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::Password object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::Password instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::Password instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::Password instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AuthMethod.__links__):
        pass

    class __shapes__(AuthMethod.__shapes__):
        class Base(
            __Password_default_shape__,
            AuthMethod.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new cfg::Password object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    transports: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::Password object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::Password instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::Password instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::Password instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AuthMethod.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AuthMethod.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AuthMethod.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AuthMethod.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AuthMethod.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class PropsAsOptional(
            Base,
            AuthMethod.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class RequiredLinks(
            Base,
            AuthMethod.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AuthMethod.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AuthMethod.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AuthMethod.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AuthMethod.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AuthMethod.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Password.__shapes__.RequiredId = Password



#
# type cfg::SCRAM
#
class __SCRAM_base_shape__(__AuthMethod_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AuthMethod_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'SCRAM')
        type_name = SchemaPath.from_segments('cfg', 'SCRAM')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'transports': GelPointerReflection(
                    name='transports',
                    type=SchemaPath.from_segments('cfg', 'ConnectionTransport'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=True,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __AuthMethod_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::SCRAM',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __SCRAM_default_shape__(
    __AuthMethod_default_shape__,
    __SCRAM_base_shape__
):
    class __defs__(__AuthMethod_default_shape__.__defs__):
        transports = TypeAliasType('transports', 'MultiProperty[ConnectionTransport, str]')


class __SCRAM_backlinks__(__AuthMethod_backlinks__):
    class __gel_reflection__(__AuthMethod_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'SCRAM')
        type_name = SchemaPath.from_segments('cfg', 'SCRAM')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AuthMethod_backlinks__.__gel_reflection__.pointers
            )


class SCRAM(__SCRAM_default_shape__, AuthMethod, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__SCRAM_backlinks__] = GelObjectBacklinksModelDescriptor[__SCRAM_backlinks__]()

    tname__: Literal["cfg::SCRAM"] = Field("cfg::SCRAM", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new cfg::SCRAM object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            transports: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::SCRAM object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::SCRAM instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::SCRAM instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::SCRAM instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AuthMethod.__links__):
        pass

    class __shapes__(AuthMethod.__shapes__):
        class Base(
            __SCRAM_default_shape__,
            AuthMethod.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new cfg::SCRAM object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    transports: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::SCRAM object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::SCRAM instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::SCRAM instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::SCRAM instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AuthMethod.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AuthMethod.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AuthMethod.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AuthMethod.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AuthMethod.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class PropsAsOptional(
            Base,
            AuthMethod.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class RequiredLinks(
            Base,
            AuthMethod.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AuthMethod.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AuthMethod.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AuthMethod.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AuthMethod.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AuthMethod.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    SCRAM.__shapes__.RequiredId = SCRAM



#
# type cfg::Trust
#
class __Trust_base_shape__(__AuthMethod_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AuthMethod_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Trust')
        type_name = SchemaPath.from_segments('cfg', 'Trust')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AuthMethod_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::Trust',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Trust_default_shape__(
    __AuthMethod_default_shape__,
    __Trust_base_shape__
):
    class __defs__(__AuthMethod_default_shape__.__defs__):
        pass


class __Trust_backlinks__(__AuthMethod_backlinks__):
    class __gel_reflection__(__AuthMethod_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'Trust')
        type_name = SchemaPath.from_segments('cfg', 'Trust')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AuthMethod_backlinks__.__gel_reflection__.pointers
            )


class Trust(__Trust_default_shape__, AuthMethod, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Trust_backlinks__] = GelObjectBacklinksModelDescriptor[__Trust_backlinks__]()

    tname__: Literal["cfg::Trust"] = Field("cfg::Trust", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(self, /, *, transports: Collection[str] = [],) -> None:  # type: ignore [misc, override, unused-ignore]
            """Create a new cfg::Trust object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            transports: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::Trust object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::Trust instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::Trust instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::Trust instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AuthMethod.__links__):
        pass

    class __shapes__(AuthMethod.__shapes__):
        class Base(
            __Trust_default_shape__,
            AuthMethod.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    transports: Collection[str] = [],
                ) -> None:
                    """Create a new cfg::Trust object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    transports: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::Trust object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::Trust instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::Trust instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::Trust instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AuthMethod.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AuthMethod.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AuthMethod.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AuthMethod.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AuthMethod.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            AuthMethod.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            AuthMethod.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AuthMethod.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AuthMethod.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AuthMethod.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AuthMethod.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AuthMethod.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Trust.__shapes__.RequiredId = Trust



#
# type cfg::mTLS
#
class __mTLS_base_shape__(__AuthMethod_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__AuthMethod_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'mTLS')
        type_name = SchemaPath.from_segments('cfg', 'mTLS')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'transports': GelPointerReflection(
                    name='transports',
                    type=SchemaPath.from_segments('cfg', 'ConnectionTransport'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=True,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
            }
            return (
                my_ptrs
                | __AuthMethod_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::mTLS',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __mTLS_default_shape__(
    __AuthMethod_default_shape__,
    __mTLS_base_shape__
):
    class __defs__(__AuthMethod_default_shape__.__defs__):
        transports = TypeAliasType('transports', 'MultiProperty[ConnectionTransport, str]')


class __mTLS_backlinks__(__AuthMethod_backlinks__):
    class __gel_reflection__(__AuthMethod_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('cfg', 'mTLS')
        type_name = SchemaPath.from_segments('cfg', 'mTLS')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __AuthMethod_backlinks__.__gel_reflection__.pointers
            )


class mTLS(__mTLS_default_shape__, AuthMethod, __gel_shape__="RequiredId"):
    __backlinks__: GelObjectBacklinksModelDescriptor[__mTLS_backlinks__] = GelObjectBacklinksModelDescriptor[__mTLS_backlinks__]()

    tname__: Literal["cfg::mTLS"] = Field("cfg::mTLS", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new cfg::mTLS object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            transports: Collection[str] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::mTLS object with the matching `id`.

            All keyword arguments except `id` are optional. When provided, they
            will update the corresponding fields of the existing object.

            Call `db.save()` on the returned object to persist changes in the database.
            """
            ...

        def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
            ...

    if TYPE_CHECKING:
        @classmethod
        def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
            """Update cfg::mTLS instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::mTLS instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::mTLS instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(AuthMethod.__links__):
        pass

    class __shapes__(AuthMethod.__shapes__):
        class Base(
            __mTLS_default_shape__,
            AuthMethod.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    transports: Collection[str] | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new cfg::mTLS object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    transports: Collection[str] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::mTLS object with the matching `id`.

                    All keyword arguments except `id` are optional. When provided, they
                    will update the corresponding fields of the existing object.

                    Call `db.save()` on the returned object to persist changes in the database.
                    """
                    ...

                def __init__(self, *args: Any, **kwargs: Any,) -> None:  # type: ignore [misc, override, unused-ignore]
                    ...

            if TYPE_CHECKING:
                @classmethod
                def update(cls,) -> type[Self]:  # type: ignore [misc, override, unused-ignore]
                    """Update cfg::mTLS instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::mTLS instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    transports: str | type[ConnectionTransport] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::mTLS instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    transports: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, AuthMethod.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            AuthMethod.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            AuthMethod.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            AuthMethod.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            AuthMethod.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class PropsAsOptional(
            Base,
            AuthMethod.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            transports: MultiProperty[ConnectionTransport, str]

        class RequiredLinks(
            Base,
            AuthMethod.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            AuthMethod.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            AuthMethod.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            AuthMethod.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            AuthMethod.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            AuthMethod.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    mTLS.__shapes__.RequiredId = mTLS



#
# type cfg::SMTPProviderConfig
#
class __SMTPProviderConfig_base_shape__(__EmailProviderConfig_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        __EmailProviderConfig_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('cfg', 'SMTPProviderConfig')
        type_name = SchemaPath.from_segments('cfg', 'SMTPProviderConfig')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'host': GelPointerReflection(
                    name='host',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'password': GelPointerReflection(
                    name='password',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'port': GelPointerReflection(
                    name='port',
                    type=SchemaPath.from_segments('std', 'int32'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'security': GelPointerReflection(
                    name='security',
                    type=SchemaPath.from_segments('cfg', 'SMTPSecurity'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'sender': GelPointerReflection(
                    name='sender',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'timeout_per_attempt': GelPointerReflection(
                    name='timeout_per_attempt',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'timeout_per_email': GelPointerReflection(
                    name='timeout_per_email',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=True,
                    mutable=False,
                    properties={},
                ),
                'username': GelPointerReflection(
                    name='username',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'validate_certs': GelPointerReflection(
                    name='validate_certs',
                    type=SchemaPath.from_segments('std', 'bool'),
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
                | __EmailProviderConfig_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='cfg::SMTPProviderConfig',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __SMTPProviderConfig_default_shape__(
    __EmailProviderConfig_default_shape__,
    __SMTPProviderConfig_base_shape__
):
    class __defs__(__EmailProviderConfig_default_shape__.__defs__):
        host = TypeAliasType('host', 'OptionalProperty[std_shapes.str, str]')
        password = TypeAliasType('password', 'OptionalProperty[std_shapes.str, str]')
        port = TypeAliasType('port', 'OptionalProperty[std_shapes.int32, int]')
        security = TypeAliasType('security', 'Property[SMTPSecurity, str]')
        sender = TypeAliasType('sender', 'OptionalProperty[std_shapes.str, str]')
        timeout_per_attempt = TypeAliasType('timeout_per_attempt', 'Property[std_shapes.duration, timedelta]')
        timeout_per_email = TypeAliasType('timeout_per_email', 'Property[std_shapes.duration, timedelta]')
        username = TypeAliasType('username', 'OptionalProperty[std_shapes.str, str]')
        validate_certs = TypeAliasType('validate_certs', 'Property[std_shapes.bool, bool]')


class __SMTPProviderConfig_backlinks__(__EmailProviderConfig_backlinks__):
    class __gel_reflection__(
        __EmailProviderConfig_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('cfg', 'SMTPProviderConfig')
        type_name = SchemaPath.from_segments('cfg', 'SMTPProviderConfig')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __EmailProviderConfig_backlinks__.__gel_reflection__.pointers
            )


class SMTPProviderConfig(
    __SMTPProviderConfig_default_shape__,
    EmailProviderConfig,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__SMTPProviderConfig_backlinks__] = GelObjectBacklinksModelDescriptor[__SMTPProviderConfig_backlinks__]()

    tname__: Literal["cfg::SMTPProviderConfig"] = Field("cfg::SMTPProviderConfig", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            name: str,
            host: str | None = None,
            password: str | None = None,
            port: int | None = None,
            security: str | DefaultValue = DEFAULT_VALUE,
            sender: str | None = None,
            timeout_per_attempt: timedelta | DefaultValue = DEFAULT_VALUE,
            timeout_per_email: timedelta | DefaultValue = DEFAULT_VALUE,
            username: str | None = None,
            validate_certs: bool | DefaultValue = DEFAULT_VALUE,
        ) -> None:
            """Create a new cfg::SMTPProviderConfig object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            name: str | UnspecifiedType = Unspecified,
            host: str | None | UnspecifiedType = Unspecified,
            password: str | None | UnspecifiedType = Unspecified,
            port: int | None | UnspecifiedType = Unspecified,
            security: str | UnspecifiedType = Unspecified,
            sender: str | None | UnspecifiedType = Unspecified,
            timeout_per_attempt: timedelta | UnspecifiedType = Unspecified,
            timeout_per_email: timedelta | UnspecifiedType = Unspecified,
            username: str | None | UnspecifiedType = Unspecified,
            validate_certs: bool | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing cfg::SMTPProviderConfig object with the matching `id`.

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
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            host: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            security: str | type[SMTPSecurity] | UnspecifiedType = Unspecified,
            sender: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            timeout_per_attempt: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            timeout_per_email: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            username: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            validate_certs: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update cfg::SMTPProviderConfig instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            host: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            password: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            security: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[SMTPSecurity] | UnspecifiedType = Unspecified,
            sender: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            timeout_per_attempt: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            timeout_per_email: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            username: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            validate_certs: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch cfg::SMTPProviderConfig instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            host: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
            security: str | type[SMTPSecurity] | UnspecifiedType = Unspecified,
            sender: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            timeout_per_attempt: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            timeout_per_email: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            username: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            validate_certs: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch cfg::SMTPProviderConfig instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            host: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            password: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            security: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            sender: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            timeout_per_attempt: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            timeout_per_email: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            username: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            validate_certs: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(EmailProviderConfig.__links__):
        pass

    class __shapes__(EmailProviderConfig.__shapes__):
        class Base(
            __SMTPProviderConfig_default_shape__,
            EmailProviderConfig.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    name: str,
                    host: str | None = None,
                    password: str | None = None,
                    port: int | None = None,
                    security: str | DefaultValue = DEFAULT_VALUE,
                    sender: str | None = None,
                    timeout_per_attempt: timedelta | DefaultValue = DEFAULT_VALUE,
                    timeout_per_email: timedelta | DefaultValue = DEFAULT_VALUE,
                    username: str | None = None,
                    validate_certs: bool | DefaultValue = DEFAULT_VALUE,
                ) -> None:
                    """Create a new cfg::SMTPProviderConfig object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    name: str | UnspecifiedType = Unspecified,
                    host: str | None | UnspecifiedType = Unspecified,
                    password: str | None | UnspecifiedType = Unspecified,
                    port: int | None | UnspecifiedType = Unspecified,
                    security: str | UnspecifiedType = Unspecified,
                    sender: str | None | UnspecifiedType = Unspecified,
                    timeout_per_attempt: timedelta | UnspecifiedType = Unspecified,
                    timeout_per_email: timedelta | UnspecifiedType = Unspecified,
                    username: str | None | UnspecifiedType = Unspecified,
                    validate_certs: bool | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing cfg::SMTPProviderConfig object with the matching `id`.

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
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    host: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    security: str | type[SMTPSecurity] | UnspecifiedType = Unspecified,
                    sender: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    timeout_per_attempt: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    timeout_per_email: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    username: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    validate_certs: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update cfg::SMTPProviderConfig instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    host: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    password: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    port: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    security: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[SMTPSecurity] | UnspecifiedType = Unspecified,
                    sender: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    timeout_per_attempt: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    timeout_per_email: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    username: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    validate_certs: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch cfg::SMTPProviderConfig instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    host: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    port: int | type[std_shapes.int32] | UnspecifiedType = Unspecified,
                    security: str | type[SMTPSecurity] | UnspecifiedType = Unspecified,
                    sender: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    timeout_per_attempt: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    timeout_per_email: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    username: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    validate_certs: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch cfg::SMTPProviderConfig instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    host: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    password: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    port: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    security: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    sender: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    timeout_per_attempt: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    timeout_per_email: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    username: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    validate_certs: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            EmailProviderConfig.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            EmailProviderConfig.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            EmailProviderConfig.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            EmailProviderConfig.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            security: Property[SMTPSecurity, str]
            timeout_per_attempt: Property[std_shapes.duration, timedelta]
            timeout_per_email: Property[std_shapes.duration, timedelta]
            validate_certs: Property[std_shapes.bool, bool]

        class PropsAsDeclared(
            Base,
            EmailProviderConfig.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            host: OptionalProperty[std_shapes.str, str]
            password: OptionalProperty[std_shapes.str, str]
            port: OptionalProperty[std_shapes.int32, int]
            security: Property[SMTPSecurity, str]
            sender: OptionalProperty[std_shapes.str, str]
            timeout_per_attempt: Property[std_shapes.duration, timedelta]
            timeout_per_email: Property[std_shapes.duration, timedelta]
            username: OptionalProperty[std_shapes.str, str]
            validate_certs: Property[std_shapes.bool, bool]

        class PropsAsOptional(
            Base,
            EmailProviderConfig.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            host: OptionalProperty[std_shapes.str, str]
            password: OptionalProperty[std_shapes.str, str]
            port: OptionalProperty[std_shapes.int32, int]
            security: OptionalProperty[SMTPSecurity, str]
            sender: OptionalProperty[std_shapes.str, str]
            timeout_per_attempt: OptionalProperty[std_shapes.duration, timedelta]
            timeout_per_email: OptionalProperty[std_shapes.duration, timedelta]
            username: OptionalProperty[std_shapes.str, str]
            validate_certs: OptionalProperty[std_shapes.bool, bool]

        class RequiredLinks(
            Base,
            EmailProviderConfig.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            EmailProviderConfig.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            EmailProviderConfig.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            EmailProviderConfig.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            EmailProviderConfig.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            EmailProviderConfig.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    SMTPProviderConfig.__shapes__.RequiredId = SMTPProviderConfig



from .. import sys as sys_shapes  # noqa: E402 F403
from ... import cfg as cfg_  # noqa: E402 F403


__all__ = (
    'AbstractConfig',
    'Auth',
    'AuthMethod',
    'Config',
    'ConfigObject',
    'DatabaseConfig',
    'EmailProviderConfig',
    'ExtensionConfig',
    'InstanceConfig',
    'JWT',
    'Password',
    'SCRAM',
    'SMTPProviderConfig',
    'Trust',
    '__AbstractConfig_backlinks__',
    '__AbstractConfig_base_shape__',
    '__AbstractConfig_default_shape__',
    '__AuthMethod_backlinks__',
    '__AuthMethod_base_shape__',
    '__AuthMethod_default_shape__',
    '__Auth_backlinks__',
    '__Auth_base_shape__',
    '__Auth_default_shape__',
    '__ConfigObject_backlinks__',
    '__ConfigObject_base_shape__',
    '__ConfigObject_default_shape__',
    '__Config_backlinks__',
    '__Config_base_shape__',
    '__Config_default_shape__',
    '__DatabaseConfig_backlinks__',
    '__DatabaseConfig_base_shape__',
    '__DatabaseConfig_default_shape__',
    '__EmailProviderConfig_backlinks__',
    '__EmailProviderConfig_base_shape__',
    '__EmailProviderConfig_default_shape__',
    '__ExtensionConfig_backlinks__',
    '__ExtensionConfig_base_shape__',
    '__ExtensionConfig_default_shape__',
    '__InstanceConfig_backlinks__',
    '__InstanceConfig_base_shape__',
    '__InstanceConfig_default_shape__',
    '__JWT_backlinks__',
    '__JWT_base_shape__',
    '__JWT_default_shape__',
    '__Password_backlinks__',
    '__Password_base_shape__',
    '__Password_default_shape__',
    '__SCRAM_backlinks__',
    '__SCRAM_base_shape__',
    '__SCRAM_default_shape__',
    '__SMTPProviderConfig_backlinks__',
    '__SMTPProviderConfig_base_shape__',
    '__SMTPProviderConfig_default_shape__',
    '__Trust_backlinks__',
    '__Trust_base_shape__',
    '__Trust_default_shape__',
    '__mTLS_backlinks__',
    '__mTLS_base_shape__',
    '__mTLS_default_shape__',
    'mTLS',
)
