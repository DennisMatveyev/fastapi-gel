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
from datetime import datetime, timedelta
from pydantic import Field
from typing import TYPE_CHECKING, Any, Literal
from typing_extensions import Self, TypeAliasType, overload
from uuid import UUID

from gel.models.pydantic import (
    DEFAULT_VALUE,
    AnnotatedExpr,
    Cardinality,
    CastOp,
    ComputedMultiLink,
    ComputedMultiProperty,
    ComputedProperty,
    DefaultValue,
    Direction,
    EmptyDirection,
    ExprCompatible,
    GelObjectBacklinksModelDescriptor,
    GelObjectModel,
    GelPointerReflection,
    GelSchemaMetadata,
    Global,
    LazyClassProperty,
    MultiProperty,
    OptionalComputedProperty,
    OptionalLink,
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

from .. import schema as schema_shapes, std as std_shapes

if TYPE_CHECKING:

    from ... import schema, sys


class OutputFormat(std_shapes.anyenum):
    BINARY = 'BINARY'
    JSON = 'JSON'
    JSON_ELEMENTS = 'JSON_ELEMENTS'
    NONE = 'NONE'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'OutputFormat')
        type_name = SchemaPath.from_segments('sys', 'OutputFormat')



class QueryType(std_shapes.anyenum):
    EdgeQL = 'EdgeQL'
    SQL = 'SQL'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'QueryType')
        type_name = SchemaPath.from_segments('sys', 'QueryType')



class TransactionAccessMode(std_shapes.anyenum):
    ReadOnly = 'ReadOnly'
    ReadWrite = 'ReadWrite'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'TransactionAccessMode')
        type_name = SchemaPath.from_segments('sys', 'TransactionAccessMode')



class TransactionDeferrability(std_shapes.anyenum):
    Deferrable = 'Deferrable'
    NotDeferrable = 'NotDeferrable'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'TransactionDeferrability')
        type_name = SchemaPath.from_segments('sys', 'TransactionDeferrability')



class TransactionIsolation(std_shapes.anyenum):
    RepeatableRead = 'RepeatableRead'
    Serializable = 'Serializable'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'TransactionIsolation')
        type_name = SchemaPath.from_segments('sys', 'TransactionIsolation')



class VersionStage(std_shapes.anyenum):
    dev = 'dev'
    alpha = 'alpha'
    beta = 'beta'
    rc = 'rc'
    final = 'final'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'VersionStage')
        type_name = SchemaPath.from_segments('sys', 'VersionStage')





#
# type sys::SystemObject
#
class __SystemObject_base_shape__(schema_shapes.__Object_base_shape__):
    class __gel_reflection__(
        schema_shapes.__Object_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'SystemObject')
        type_name = SchemaPath.from_segments('sys', 'SystemObject')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | schema_shapes.__Object_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::SystemObject',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __SystemObject_default_shape__(
    schema_shapes.__Object_default_shape__,
    __SystemObject_base_shape__
):
    class __defs__(schema_shapes.__Object_default_shape__.__defs__):
        pass


class __SystemObject_backlinks__(schema_shapes.__Object_backlinks__):
    class __gel_reflection__(
        schema_shapes.__Object_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'SystemObject')
        type_name = SchemaPath.from_segments('sys', 'SystemObject')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | schema_shapes.__Object_backlinks__.__gel_reflection__.pointers
            )


class SystemObject(
    __SystemObject_default_shape__,
    schema_shapes.Object,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__SystemObject_backlinks__] = GelObjectBacklinksModelDescriptor[__SystemObject_backlinks__]()

    tname__: Literal["sys::SystemObject"] = Field("sys::SystemObject", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
        ) -> None:
            """Create a new sys::SystemObject object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::SystemObject object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::SystemObject instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::SystemObject instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::SystemObject instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(schema_shapes.Object.__links__):
        pass

    class __shapes__(schema_shapes.Object.__shapes__):
        class Base(
            __SystemObject_default_shape__,
            schema_shapes.Object.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                ) -> None:
                    """Create a new sys::SystemObject object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::SystemObject object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::SystemObject instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::SystemObject instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::SystemObject instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            schema_shapes.Object.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            schema_shapes.Object.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            schema_shapes.Object.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            schema_shapes.Object.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            schema_shapes.Object.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            schema_shapes.Object.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            schema_shapes.Object.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            schema_shapes.Object.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            schema_shapes.Object.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            schema_shapes.Object.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            schema_shapes.Object.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            schema_shapes.Object.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    SystemObject.__shapes__.RequiredId = SystemObject



#
# type sys::ExtensionPackage
#
class __ExtensionPackage_base_shape__(
    __SystemObject_base_shape__,
    schema_shapes.__AnnotationSubject_base_shape__
):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        __SystemObject_base_shape__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'ExtensionPackage')
        type_name = SchemaPath.from_segments('sys', 'ExtensionPackage')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'script': GelPointerReflection(
                    name='script',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'version': GelPointerReflection(
                    name='version',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int64'), 'minor': SchemaPath.from_segments('std', 'int64'), 'stage': SchemaPath.from_segments('sys', 'VersionStage'), 'stage_no': SchemaPath.from_segments('std', 'int64'), 'local': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'str')])}),
                    kind=PointerKind('Property'),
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
                | __SystemObject_base_shape__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::ExtensionPackage',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __ExtensionPackage_default_shape__(
    __SystemObject_default_shape__,
    schema_shapes.__AnnotationSubject_default_shape__,
    __ExtensionPackage_base_shape__
):
    class __defs__(
        __SystemObject_default_shape__.__defs__,
        schema_shapes.__AnnotationSubject_default_shape__.__defs__
    ):
        script = TypeAliasType('script', 'Property[std_shapes.str, str]')
        version = TypeAliasType('version', 'Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]')


class __ExtensionPackage_backlinks__(
    __SystemObject_backlinks__,
    schema_shapes.__AnnotationSubject_backlinks__
):
    class __gel_reflection__(
        __SystemObject_backlinks__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'ExtensionPackage')
        type_name = SchemaPath.from_segments('sys', 'ExtensionPackage')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'package': GelPointerReflection(
                    name='package',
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
                | __SystemObject_backlinks__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__.pointers
            )

    package: ComputedMultiLink[std_shapes.BaseObject]

class ExtensionPackage(
    __ExtensionPackage_default_shape__,
    SystemObject,
    schema_shapes.AnnotationSubject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__ExtensionPackage_backlinks__] = GelObjectBacklinksModelDescriptor[__ExtensionPackage_backlinks__]()

    tname__: Literal["sys::ExtensionPackage"] = Field("sys::ExtensionPackage", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
            annotations: Collection[schema_shapes.Annotation] = [],
            script: str,
            version: tuple[int, int, str, int, list[str],],
        ) -> None:
            """Create a new sys::ExtensionPackage object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
            annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
            script: str | UnspecifiedType = Unspecified,
            version: tuple[int, int, str, int, list[str],] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::ExtensionPackage object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::ExtensionPackage instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
            script: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::ExtensionPackage instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::ExtensionPackage instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            script: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(
        SystemObject.__links__,
        schema_shapes.AnnotationSubject.__links__
    ):
        pass

    class __shapes__(
        SystemObject.__shapes__,
        schema_shapes.AnnotationSubject.__shapes__
    ):
        class Base(
            __ExtensionPackage_default_shape__,
            SystemObject.__shapes__.Base,
            schema_shapes.AnnotationSubject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                    annotations: Collection[schema_shapes.Annotation] = [],
                    script: str,
                    version: tuple[int, int, str, int, list[str],],
                ) -> None:
                    """Create a new sys::ExtensionPackage object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                    annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
                    script: str | UnspecifiedType = Unspecified,
                    version: tuple[int, int, str, int, list[str],] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::ExtensionPackage object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::ExtensionPackage instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
                    script: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::ExtensionPackage instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::ExtensionPackage instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    script: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            SystemObject.__shapes__.NoId,
            schema_shapes.AnnotationSubject.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            SystemObject.__shapes__.OptionalId,
            schema_shapes.AnnotationSubject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            SystemObject.__shapes__.RequiredId,
            schema_shapes.AnnotationSubject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            SystemObject.__shapes__.RequiredProps,
            schema_shapes.AnnotationSubject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            script: Property[std_shapes.str, str]
            version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]

        class PropsAsDeclared(
            Base,
            SystemObject.__shapes__.PropsAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            script: Property[std_shapes.str, str]
            version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]

        class PropsAsOptional(
            Base,
            SystemObject.__shapes__.PropsAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            script: OptionalProperty[std_shapes.str, str]
            version: OptionalProperty[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]

        class RequiredLinks(
            Base,
            SystemObject.__shapes__.RequiredLinks,
            schema_shapes.AnnotationSubject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            SystemObject.__shapes__.LinksAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            SystemObject.__shapes__.LinksAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            SystemObject.__shapes__.Create,
            schema_shapes.AnnotationSubject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            SystemObject.__shapes__.Read,
            schema_shapes.AnnotationSubject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            SystemObject.__shapes__.Update,
            schema_shapes.AnnotationSubject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    ExtensionPackage.__shapes__.RequiredId = ExtensionPackage



#
# type sys::ExtensionPackageMigration
#
class __ExtensionPackageMigration_base_shape__(
    __SystemObject_base_shape__,
    schema_shapes.__AnnotationSubject_base_shape__
):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        __SystemObject_base_shape__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'ExtensionPackageMigration')
        type_name = SchemaPath.from_segments('sys', 'ExtensionPackageMigration')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'from_version': GelPointerReflection(
                    name='from_version',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int64'), 'minor': SchemaPath.from_segments('std', 'int64'), 'stage': SchemaPath.from_segments('sys', 'VersionStage'), 'stage_no': SchemaPath.from_segments('std', 'int64'), 'local': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'str')])}),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'script': GelPointerReflection(
                    name='script',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'to_version': GelPointerReflection(
                    name='to_version',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int64'), 'minor': SchemaPath.from_segments('std', 'int64'), 'stage': SchemaPath.from_segments('sys', 'VersionStage'), 'stage_no': SchemaPath.from_segments('std', 'int64'), 'local': ParametricTypeName(SchemaPath.from_segments('std', 'array'), [SchemaPath.from_segments('std', 'str')])}),
                    kind=PointerKind('Property'),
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
                | __SystemObject_base_shape__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::ExtensionPackageMigration',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __ExtensionPackageMigration_default_shape__(
    __SystemObject_default_shape__,
    schema_shapes.__AnnotationSubject_default_shape__,
    __ExtensionPackageMigration_base_shape__
):
    class __defs__(
        __SystemObject_default_shape__.__defs__,
        schema_shapes.__AnnotationSubject_default_shape__.__defs__
    ):
        from_version = TypeAliasType('from_version', 'Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]')
        script = TypeAliasType('script', 'Property[std_shapes.str, str]')
        to_version = TypeAliasType('to_version', 'Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]')


class __ExtensionPackageMigration_backlinks__(
    __SystemObject_backlinks__,
    schema_shapes.__AnnotationSubject_backlinks__
):
    class __gel_reflection__(
        __SystemObject_backlinks__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'ExtensionPackageMigration')
        type_name = SchemaPath.from_segments('sys', 'ExtensionPackageMigration')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __SystemObject_backlinks__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__.pointers
            )


class ExtensionPackageMigration(
    __ExtensionPackageMigration_default_shape__,
    SystemObject,
    schema_shapes.AnnotationSubject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__ExtensionPackageMigration_backlinks__] = GelObjectBacklinksModelDescriptor[__ExtensionPackageMigration_backlinks__]()

    tname__: Literal["sys::ExtensionPackageMigration"] = Field("sys::ExtensionPackageMigration", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
            annotations: Collection[schema_shapes.Annotation] = [],
            from_version: tuple[int, int, str, int, list[str],],
            script: str,
            to_version: tuple[int, int, str, int, list[str],],
        ) -> None:
            """Create a new sys::ExtensionPackageMigration object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
            annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
            from_version: tuple[int, int, str, int, list[str],] | UnspecifiedType = Unspecified,
            script: str | UnspecifiedType = Unspecified,
            to_version: tuple[int, int, str, int, list[str],] | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::ExtensionPackageMigration object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            from_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            to_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::ExtensionPackageMigration instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
            from_version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            script: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            to_version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::ExtensionPackageMigration instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            from_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            to_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::ExtensionPackageMigration instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            script: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(
        SystemObject.__links__,
        schema_shapes.AnnotationSubject.__links__
    ):
        pass

    class __shapes__(
        SystemObject.__shapes__,
        schema_shapes.AnnotationSubject.__shapes__
    ):
        class Base(
            __ExtensionPackageMigration_default_shape__,
            SystemObject.__shapes__.Base,
            schema_shapes.AnnotationSubject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                    annotations: Collection[schema_shapes.Annotation] = [],
                    from_version: tuple[int, int, str, int, list[str],],
                    script: str,
                    to_version: tuple[int, int, str, int, list[str],],
                ) -> None:
                    """Create a new sys::ExtensionPackageMigration object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                    annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
                    from_version: tuple[int, int, str, int, list[str],] | UnspecifiedType = Unspecified,
                    script: str | UnspecifiedType = Unspecified,
                    to_version: tuple[int, int, str, int, list[str],] | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::ExtensionPackageMigration object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    from_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    to_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::ExtensionPackageMigration instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
                    from_version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    script: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    to_version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::ExtensionPackageMigration instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    from_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    script: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    to_version: type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::ExtensionPackageMigration instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    script: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            SystemObject.__shapes__.NoId,
            schema_shapes.AnnotationSubject.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            SystemObject.__shapes__.OptionalId,
            schema_shapes.AnnotationSubject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            SystemObject.__shapes__.RequiredId,
            schema_shapes.AnnotationSubject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            SystemObject.__shapes__.RequiredProps,
            schema_shapes.AnnotationSubject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            from_version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]
            script: Property[std_shapes.str, str]
            to_version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]

        class PropsAsDeclared(
            Base,
            SystemObject.__shapes__.PropsAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            from_version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]
            script: Property[std_shapes.str, str]
            to_version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]

        class PropsAsOptional(
            Base,
            SystemObject.__shapes__.PropsAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            from_version: OptionalProperty[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]
            script: OptionalProperty[std_shapes.str, str]
            to_version: OptionalProperty[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]

        class RequiredLinks(
            Base,
            SystemObject.__shapes__.RequiredLinks,
            schema_shapes.AnnotationSubject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            SystemObject.__shapes__.LinksAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            SystemObject.__shapes__.LinksAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            SystemObject.__shapes__.Create,
            schema_shapes.AnnotationSubject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            SystemObject.__shapes__.Read,
            schema_shapes.AnnotationSubject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            SystemObject.__shapes__.Update,
            schema_shapes.AnnotationSubject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    ExtensionPackageMigration.__shapes__.RequiredId = ExtensionPackageMigration



#
# type sys::ExternalObject
#
class __ExternalObject_base_shape__(__SystemObject_base_shape__):
    class __gel_reflection__(__SystemObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'ExternalObject')
        type_name = SchemaPath.from_segments('sys', 'ExternalObject')
        abstract = True
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __SystemObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::ExternalObject',
                builtin=True,
                internal=False,
                abstract=True,
                final=False,
                compound_type=False,
            )

class __ExternalObject_default_shape__(
    __SystemObject_default_shape__,
    __ExternalObject_base_shape__
):
    class __defs__(__SystemObject_default_shape__.__defs__):
        pass


class __ExternalObject_backlinks__(__SystemObject_backlinks__):
    class __gel_reflection__(__SystemObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'ExternalObject')
        type_name = SchemaPath.from_segments('sys', 'ExternalObject')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __SystemObject_backlinks__.__gel_reflection__.pointers
            )


class ExternalObject(
    __ExternalObject_default_shape__,
    SystemObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__ExternalObject_backlinks__] = GelObjectBacklinksModelDescriptor[__ExternalObject_backlinks__]()

    tname__: Literal["sys::ExternalObject"] = Field("sys::ExternalObject", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
        ) -> None:
            """Create a new sys::ExternalObject object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::ExternalObject object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::ExternalObject instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::ExternalObject instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::ExternalObject instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(SystemObject.__links__):
        pass

    class __shapes__(SystemObject.__shapes__):
        class Base(
            __ExternalObject_default_shape__,
            SystemObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                ) -> None:
                    """Create a new sys::ExternalObject object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::ExternalObject object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::ExternalObject instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::ExternalObject instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::ExternalObject instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, SystemObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            SystemObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            SystemObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            SystemObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            SystemObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            pass

        class PropsAsOptional(
            Base,
            SystemObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            pass

        class RequiredLinks(
            Base,
            SystemObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            SystemObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            SystemObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            SystemObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            SystemObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            SystemObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    ExternalObject.__shapes__.RequiredId = ExternalObject



#
# type sys::Role
#
class __Role_base_shape__(
    __SystemObject_base_shape__,
    schema_shapes.__InheritingObject_base_shape__,
    schema_shapes.__AnnotationSubject_base_shape__
):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        __SystemObject_base_shape__.__gel_reflection__,
        schema_shapes.__InheritingObject_base_shape__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'Role')
        type_name = SchemaPath.from_segments('sys', 'Role')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'all_permissions': GelPointerReflection(
                    name='all_permissions',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=True,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'apply_access_policies_pg_default': GelPointerReflection(
                    name='apply_access_policies_pg_default',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'branches': GelPointerReflection(
                    name='branches',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'is_superuser': GelPointerReflection(
                    name='is_superuser',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('One'),
                    computed=True,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'member_of': GelPointerReflection(
                    name='member_of',
                    type=SchemaPath.from_segments('sys', 'Role'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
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
                'permissions': GelPointerReflection(
                    name='permissions',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('Many'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'superuser': GelPointerReflection(
                    name='superuser',
                    type=SchemaPath.from_segments('std', 'bool'),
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
                | __SystemObject_base_shape__.__gel_reflection__.pointers
                | schema_shapes.__InheritingObject_base_shape__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::Role',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Role_default_shape__(
    __SystemObject_default_shape__,
    schema_shapes.__InheritingObject_default_shape__,
    schema_shapes.__AnnotationSubject_default_shape__,
    __Role_base_shape__
):
    class __defs__(
        __SystemObject_default_shape__.__defs__,
        schema_shapes.__InheritingObject_default_shape__.__defs__,
        schema_shapes.__AnnotationSubject_default_shape__.__defs__
    ):
        all_permissions = TypeAliasType('all_permissions', 'ComputedMultiProperty[std_shapes.str, str]')
        apply_access_policies_pg_default = TypeAliasType('apply_access_policies_pg_default', 'OptionalProperty[std_shapes.bool, bool]')
        branches = TypeAliasType('branches', 'MultiProperty[std_shapes.str, str]')
        is_superuser = TypeAliasType('is_superuser', 'ComputedProperty[std_shapes.bool, bool]')
        member_of = TypeAliasType('member_of', 'OptionalMultiLink[Role]')
        name = TypeAliasType('name', 'Property[std_shapes.str, str]')
        password = TypeAliasType('password', 'OptionalProperty[std_shapes.str, str]')
        permissions = TypeAliasType('permissions', 'MultiProperty[std_shapes.str, str]')
        superuser = TypeAliasType('superuser', 'Property[std_shapes.bool, bool]')


class __Role_backlinks__(
    __SystemObject_backlinks__,
    schema_shapes.__InheritingObject_backlinks__,
    schema_shapes.__AnnotationSubject_backlinks__
):
    class __gel_reflection__(
        __SystemObject_backlinks__.__gel_reflection__,
        schema_shapes.__InheritingObject_backlinks__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'Role')
        type_name = SchemaPath.from_segments('sys', 'Role')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'member_of': GelPointerReflection(
                    name='member_of',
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
                | __SystemObject_backlinks__.__gel_reflection__.pointers
                | schema_shapes.__InheritingObject_backlinks__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__.pointers
            )

    member_of: ComputedMultiLink[std_shapes.BaseObject]

class Role(
    __Role_default_shape__,
    SystemObject,
    schema_shapes.InheritingObject,
    schema_shapes.AnnotationSubject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Role_backlinks__] = GelObjectBacklinksModelDescriptor[__Role_backlinks__]()

    tname__: Literal["sys::Role"] = Field("sys::Role", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
            annotations: Collection[schema_shapes.Annotation] = [],
            abstract: bool | None | DefaultValue = DEFAULT_VALUE,
            ancestors: Collection[schema_shapes.InheritingObject] = [],
            bases: Collection[schema_shapes.InheritingObject] = [],
            inherited_fields: list[str] | None = None,
            apply_access_policies_pg_default: bool | None = None,
            branches: Collection[str] = [],
            member_of: Collection[Role] = [],
            password: str | None = None,
            permissions: Collection[str] = [],
            superuser: bool,
        ) -> None:
            """Create a new sys::Role object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
            annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
            abstract: bool | None | UnspecifiedType = Unspecified,
            ancestors: Collection[schema_shapes.InheritingObject] | UnspecifiedType = Unspecified,
            bases: Collection[schema_shapes.InheritingObject] | UnspecifiedType = Unspecified,
            inherited_fields: list[str] | None | UnspecifiedType = Unspecified,
            apply_access_policies_pg_default: bool | None | UnspecifiedType = Unspecified,
            branches: Collection[str] | UnspecifiedType = Unspecified,
            member_of: Collection[Role] | UnspecifiedType = Unspecified,
            password: str | None | UnspecifiedType = Unspecified,
            permissions: Collection[str] | UnspecifiedType = Unspecified,
            superuser: bool | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::Role object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            abstract: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            ancestors: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
            bases: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
            inherited_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            apply_access_policies_pg_default: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            branches: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            member_of: type[sys.Role] | UnspecifiedType = Unspecified,
            password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            permissions: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            superuser: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::Role instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
            abstract: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            final: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            ancestors: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.InheritingObject] | UnspecifiedType = Unspecified,
            bases: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.InheritingObject] | UnspecifiedType = Unspecified,
            inherited_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            all_permissions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg_default: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            branches: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            is_superuser: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            member_of: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[sys.Role] | UnspecifiedType = Unspecified,
            password: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            permissions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            superuser: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::Role instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            abstract: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            final: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            ancestors: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
            bases: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
            inherited_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            all_permissions: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg_default: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            branches: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            is_superuser: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            member_of: type[sys.Role] | UnspecifiedType = Unspecified,
            password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            permissions: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            superuser: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::Role instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            abstract: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            final: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            all_permissions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            apply_access_policies_pg_default: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            branches: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            is_superuser: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            password: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            permissions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            superuser: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(
        SystemObject.__links__,
        schema_shapes.InheritingObject.__links__,
        schema_shapes.AnnotationSubject.__links__
    ):
        pass

    class __shapes__(
        SystemObject.__shapes__,
        schema_shapes.InheritingObject.__shapes__,
        schema_shapes.AnnotationSubject.__shapes__
    ):
        class Base(
            __Role_default_shape__,
            SystemObject.__shapes__.Base,
            schema_shapes.InheritingObject.__shapes__.Base,
            schema_shapes.AnnotationSubject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                    annotations: Collection[schema_shapes.Annotation] = [],
                    abstract: bool | None | DefaultValue = DEFAULT_VALUE,
                    ancestors: Collection[schema_shapes.InheritingObject] = [],
                    bases: Collection[schema_shapes.InheritingObject] = [],
                    inherited_fields: list[str] | None = None,
                    apply_access_policies_pg_default: bool | None = None,
                    branches: Collection[str] = [],
                    member_of: Collection[Role] = [],
                    password: str | None = None,
                    permissions: Collection[str] = [],
                    superuser: bool,
                ) -> None:
                    """Create a new sys::Role object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                    annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
                    abstract: bool | None | UnspecifiedType = Unspecified,
                    ancestors: Collection[schema_shapes.InheritingObject] | UnspecifiedType = Unspecified,
                    bases: Collection[schema_shapes.InheritingObject] | UnspecifiedType = Unspecified,
                    inherited_fields: list[str] | None | UnspecifiedType = Unspecified,
                    apply_access_policies_pg_default: bool | None | UnspecifiedType = Unspecified,
                    branches: Collection[str] | UnspecifiedType = Unspecified,
                    member_of: Collection[Role] | UnspecifiedType = Unspecified,
                    password: str | None | UnspecifiedType = Unspecified,
                    permissions: Collection[str] | UnspecifiedType = Unspecified,
                    superuser: bool | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::Role object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    abstract: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    ancestors: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
                    bases: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
                    inherited_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg_default: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    branches: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    member_of: type[sys.Role] | UnspecifiedType = Unspecified,
                    password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    permissions: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    superuser: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::Role instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
                    abstract: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    final: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    ancestors: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.InheritingObject] | UnspecifiedType = Unspecified,
                    bases: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.InheritingObject] | UnspecifiedType = Unspecified,
                    inherited_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    all_permissions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg_default: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    branches: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    is_superuser: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    member_of: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[sys.Role] | UnspecifiedType = Unspecified,
                    password: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    permissions: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    superuser: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::Role instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    abstract: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    final: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    ancestors: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
                    bases: type[schema.InheritingObject] | UnspecifiedType = Unspecified,
                    inherited_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    all_permissions: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg_default: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    branches: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    is_superuser: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    member_of: type[sys.Role] | UnspecifiedType = Unspecified,
                    password: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    permissions: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    superuser: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::Role instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    abstract: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    final: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    all_permissions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    apply_access_policies_pg_default: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    branches: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    is_superuser: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    password: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    permissions: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    superuser: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            SystemObject.__shapes__.NoId,
            schema_shapes.InheritingObject.__shapes__.NoId,
            schema_shapes.AnnotationSubject.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            SystemObject.__shapes__.OptionalId,
            schema_shapes.InheritingObject.__shapes__.OptionalId,
            schema_shapes.AnnotationSubject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            SystemObject.__shapes__.RequiredId,
            schema_shapes.InheritingObject.__shapes__.RequiredId,
            schema_shapes.AnnotationSubject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            SystemObject.__shapes__.RequiredProps,
            schema_shapes.InheritingObject.__shapes__.RequiredProps,
            schema_shapes.AnnotationSubject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            is_superuser: ComputedProperty[std_shapes.bool, bool]
            name: Property[std_shapes.str, str]
            superuser: Property[std_shapes.bool, bool]

        class PropsAsDeclared(
            Base,
            SystemObject.__shapes__.PropsAsDeclared,
            schema_shapes.InheritingObject.__shapes__.PropsAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            all_permissions: ComputedMultiProperty[std_shapes.str, str]
            apply_access_policies_pg_default: OptionalProperty[std_shapes.bool, bool]
            branches: MultiProperty[std_shapes.str, str]
            is_superuser: ComputedProperty[std_shapes.bool, bool]
            name: Property[std_shapes.str, str]
            password: OptionalProperty[std_shapes.str, str]
            permissions: MultiProperty[std_shapes.str, str]
            superuser: Property[std_shapes.bool, bool]

        class PropsAsOptional(
            Base,
            SystemObject.__shapes__.PropsAsOptional,
            schema_shapes.InheritingObject.__shapes__.PropsAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            all_permissions: ComputedMultiProperty[std_shapes.str, str]
            apply_access_policies_pg_default: OptionalProperty[std_shapes.bool, bool]
            branches: MultiProperty[std_shapes.str, str]
            is_superuser: OptionalComputedProperty[std_shapes.bool, bool]
            name: OptionalProperty[std_shapes.str, str]
            password: OptionalProperty[std_shapes.str, str]
            permissions: MultiProperty[std_shapes.str, str]
            superuser: OptionalProperty[std_shapes.bool, bool]

        class RequiredLinks(
            Base,
            SystemObject.__shapes__.RequiredLinks,
            schema_shapes.InheritingObject.__shapes__.RequiredLinks,
            schema_shapes.AnnotationSubject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            SystemObject.__shapes__.LinksAsDeclared,
            schema_shapes.InheritingObject.__shapes__.LinksAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            member_of: OptionalMultiLink[sys_.Role]

        class LinksAsOptional(
            Base,
            SystemObject.__shapes__.LinksAsOptional,
            schema_shapes.InheritingObject.__shapes__.LinksAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            member_of: OptionalMultiLink[sys_.Role]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            SystemObject.__shapes__.Create,
            schema_shapes.InheritingObject.__shapes__.Create,
            schema_shapes.AnnotationSubject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            SystemObject.__shapes__.Read,
            schema_shapes.InheritingObject.__shapes__.Read,
            schema_shapes.AnnotationSubject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            SystemObject.__shapes__.Update,
            schema_shapes.InheritingObject.__shapes__.Update,
            schema_shapes.AnnotationSubject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Role.__shapes__.RequiredId = Role



#
# type sys::Branch
#
class __Branch_base_shape__(
    __ExternalObject_base_shape__,
    schema_shapes.__AnnotationSubject_base_shape__
):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(
        __ExternalObject_base_shape__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'Branch')
        type_name = SchemaPath.from_segments('sys', 'Branch')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'last_migration': GelPointerReflection(
                    name='last_migration',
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
                | __ExternalObject_base_shape__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::Branch',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __Branch_default_shape__(
    __ExternalObject_default_shape__,
    schema_shapes.__AnnotationSubject_default_shape__,
    __Branch_base_shape__
):
    class __defs__(
        __ExternalObject_default_shape__.__defs__,
        schema_shapes.__AnnotationSubject_default_shape__.__defs__
    ):
        last_migration = TypeAliasType('last_migration', 'OptionalProperty[std_shapes.str, str]')
        name = TypeAliasType('name', 'Property[std_shapes.str, str]')


class __Branch_backlinks__(
    __ExternalObject_backlinks__,
    schema_shapes.__AnnotationSubject_backlinks__
):
    class __gel_reflection__(
        __ExternalObject_backlinks__.__gel_reflection__,
        schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__
    ):
        name = SchemaPath.from_segments('sys', 'Branch')
        type_name = SchemaPath.from_segments('sys', 'Branch')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'branch': GelPointerReflection(
                    name='branch',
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
                | __ExternalObject_backlinks__.__gel_reflection__.pointers
                | schema_shapes.__AnnotationSubject_backlinks__.__gel_reflection__.pointers
            )

    branch: ComputedMultiLink[std_shapes.BaseObject]

class Branch(
    __Branch_default_shape__,
    ExternalObject,
    schema_shapes.AnnotationSubject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__Branch_backlinks__] = GelObjectBacklinksModelDescriptor[__Branch_backlinks__]()

    tname__: Literal["sys::Branch"] = Field("sys::Branch", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
            annotations: Collection[schema_shapes.Annotation] = [],
            last_migration: str | None = None,
        ) -> None:
            """Create a new sys::Branch object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
            annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
            last_migration: str | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::Branch object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            last_migration: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::Branch instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
            last_migration: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::Branch instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
            last_migration: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::Branch instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            last_migration: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(
        ExternalObject.__links__,
        schema_shapes.AnnotationSubject.__links__
    ):
        pass

    class __shapes__(
        ExternalObject.__shapes__,
        schema_shapes.AnnotationSubject.__shapes__
    ):
        class Base(
            __Branch_default_shape__,
            ExternalObject.__shapes__.Base,
            schema_shapes.AnnotationSubject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                    annotations: Collection[schema_shapes.Annotation] = [],
                    last_migration: str | None = None,
                ) -> None:
                    """Create a new sys::Branch object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                    annotations: Collection[schema_shapes.Annotation] | UnspecifiedType = Unspecified,
                    last_migration: str | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::Branch object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    last_migration: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::Branch instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[schema.Annotation] | UnspecifiedType = Unspecified,
                    last_migration: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::Branch instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    annotations: type[schema.Annotation] | UnspecifiedType = Unspecified,
                    last_migration: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::Branch instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    last_migration: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(
            Base,
            ExternalObject.__shapes__.NoId,
            schema_shapes.AnnotationSubject.__shapes__.NoId,
            __gel_shape__="NoId"
        ):
            pass
        class OptionalId(
            Base,
            ExternalObject.__shapes__.OptionalId,
            schema_shapes.AnnotationSubject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ExternalObject.__shapes__.RequiredId,
            schema_shapes.AnnotationSubject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ExternalObject.__shapes__.RequiredProps,
            schema_shapes.AnnotationSubject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            name: Property[std_shapes.str, str]

        class PropsAsDeclared(
            Base,
            ExternalObject.__shapes__.PropsAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            last_migration: OptionalProperty[std_shapes.str, str]
            name: Property[std_shapes.str, str]

        class PropsAsOptional(
            Base,
            ExternalObject.__shapes__.PropsAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            last_migration: OptionalProperty[std_shapes.str, str]
            name: OptionalProperty[std_shapes.str, str]

        class RequiredLinks(
            Base,
            ExternalObject.__shapes__.RequiredLinks,
            schema_shapes.AnnotationSubject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            ExternalObject.__shapes__.LinksAsDeclared,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            pass

        class LinksAsOptional(
            Base,
            ExternalObject.__shapes__.LinksAsOptional,
            schema_shapes.AnnotationSubject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            pass

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ExternalObject.__shapes__.Create,
            schema_shapes.AnnotationSubject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ExternalObject.__shapes__.Read,
            schema_shapes.AnnotationSubject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ExternalObject.__shapes__.Update,
            schema_shapes.AnnotationSubject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    Branch.__shapes__.RequiredId = Branch



#
# type sys::QueryStats
#
class __QueryStats_base_shape__(__ExternalObject_base_shape__):
    if TYPE_CHECKING:
        def __gel_not_abstract__(self,) -> None:
            ...
    class __gel_reflection__(__ExternalObject_base_shape__.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'QueryStats')
        type_name = SchemaPath.from_segments('sys', 'QueryStats')
        abstract = False
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {
                'branch': GelPointerReflection(
                    name='branch',
                    type=SchemaPath.from_segments('sys', 'Branch'),
                    kind=PointerKind('Link'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=True,
                    properties={},
                ),
                'calls': GelPointerReflection(
                    name='calls',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'compilation_config': GelPointerReflection(
                    name='compilation_config',
                    type=SchemaPath.from_segments('std', 'json'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'default_namespace': GelPointerReflection(
                    name='default_namespace',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'expect_one': GelPointerReflection(
                    name='expect_one',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'implicit_limit': GelPointerReflection(
                    name='implicit_limit',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'inline_objectids': GelPointerReflection(
                    name='inline_objectids',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'inline_typeids': GelPointerReflection(
                    name='inline_typeids',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'inline_typenames': GelPointerReflection(
                    name='inline_typenames',
                    type=SchemaPath.from_segments('std', 'bool'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'max_exec_time': GelPointerReflection(
                    name='max_exec_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'max_plan_time': GelPointerReflection(
                    name='max_plan_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'mean_exec_time': GelPointerReflection(
                    name='mean_exec_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'mean_plan_time': GelPointerReflection(
                    name='mean_plan_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'min_exec_time': GelPointerReflection(
                    name='min_exec_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'min_plan_time': GelPointerReflection(
                    name='min_plan_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'minmax_stats_since': GelPointerReflection(
                    name='minmax_stats_since',
                    type=SchemaPath.from_segments('std', 'datetime'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'namespace_aliases': GelPointerReflection(
                    name='namespace_aliases',
                    type=SchemaPath.from_segments('std', 'json'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'output_format': GelPointerReflection(
                    name='output_format',
                    type=SchemaPath.from_segments('sys', 'OutputFormat'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'plans': GelPointerReflection(
                    name='plans',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'protocol_version': GelPointerReflection(
                    name='protocol_version',
                    type=ParametricTypeName(SchemaPath.from_segments('std', 'tuple'), {'major': SchemaPath.from_segments('std', 'int16'), 'minor': SchemaPath.from_segments('std', 'int16')}),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'query': GelPointerReflection(
                    name='query',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'query_type': GelPointerReflection(
                    name='query_type',
                    type=SchemaPath.from_segments('sys', 'QueryType'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'rows': GelPointerReflection(
                    name='rows',
                    type=SchemaPath.from_segments('std', 'int64'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'stats_since': GelPointerReflection(
                    name='stats_since',
                    type=SchemaPath.from_segments('std', 'datetime'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'stddev_exec_time': GelPointerReflection(
                    name='stddev_exec_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'stddev_plan_time': GelPointerReflection(
                    name='stddev_plan_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'tag': GelPointerReflection(
                    name='tag',
                    type=SchemaPath.from_segments('std', 'str'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'total_exec_time': GelPointerReflection(
                    name='total_exec_time',
                    type=SchemaPath.from_segments('std', 'duration'),
                    kind=PointerKind('Property'),
                    cardinality=Cardinality('AtMostOne'),
                    computed=False,
                    readonly=False,
                    has_default=False,
                    mutable=False,
                    properties={},
                ),
                'total_plan_time': GelPointerReflection(
                    name='total_plan_time',
                    type=SchemaPath.from_segments('std', 'duration'),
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
                | __ExternalObject_base_shape__.__gel_reflection__.pointers
            )

        @LazyClassProperty["schema.ObjectType"]
        @classmethod
        def object(cls,) -> schema.ObjectType:
            from ... import schema
            return schema.ObjectType(
                # Dummy id, for stability/portability
                id=UUID(int=0),
                name='sys::QueryStats',
                builtin=True,
                internal=False,
                abstract=False,
                final=False,
                compound_type=False,
            )

class __QueryStats_default_shape__(
    __ExternalObject_default_shape__,
    __QueryStats_base_shape__
):
    class __defs__(__ExternalObject_default_shape__.__defs__):
        branch = TypeAliasType('branch', 'OptionalLink[Branch]')
        calls = TypeAliasType('calls', 'OptionalProperty[std_shapes.int64, int]')
        compilation_config = TypeAliasType('compilation_config', 'OptionalProperty[std_shapes.json, str]')
        default_namespace = TypeAliasType('default_namespace', 'OptionalProperty[std_shapes.str, str]')
        expect_one = TypeAliasType('expect_one', 'OptionalProperty[std_shapes.bool, bool]')
        implicit_limit = TypeAliasType('implicit_limit', 'OptionalProperty[std_shapes.int64, int]')
        inline_objectids = TypeAliasType('inline_objectids', 'OptionalProperty[std_shapes.bool, bool]')
        inline_typeids = TypeAliasType('inline_typeids', 'OptionalProperty[std_shapes.bool, bool]')
        inline_typenames = TypeAliasType('inline_typenames', 'OptionalProperty[std_shapes.bool, bool]')
        max_exec_time = TypeAliasType('max_exec_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        max_plan_time = TypeAliasType('max_plan_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        mean_exec_time = TypeAliasType('mean_exec_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        mean_plan_time = TypeAliasType('mean_plan_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        min_exec_time = TypeAliasType('min_exec_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        min_plan_time = TypeAliasType('min_plan_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        minmax_stats_since = TypeAliasType('minmax_stats_since', 'OptionalProperty[std_shapes.datetime, datetime]')
        namespace_aliases = TypeAliasType('namespace_aliases', 'OptionalProperty[std_shapes.json, str]')
        output_format = TypeAliasType('output_format', 'OptionalProperty[OutputFormat, str]')
        plans = TypeAliasType('plans', 'OptionalProperty[std_shapes.int64, int]')
        protocol_version = TypeAliasType('protocol_version', 'OptionalProperty[std___types__.MajorMinor_Tuple_9ed0572f1b, tuple[int, int,]]')
        query = TypeAliasType('query', 'OptionalProperty[std_shapes.str, str]')
        query_type = TypeAliasType('query_type', 'OptionalProperty[QueryType, str]')
        rows = TypeAliasType('rows', 'OptionalProperty[std_shapes.int64, int]')
        stats_since = TypeAliasType('stats_since', 'OptionalProperty[std_shapes.datetime, datetime]')
        stddev_exec_time = TypeAliasType('stddev_exec_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        stddev_plan_time = TypeAliasType('stddev_plan_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        tag = TypeAliasType('tag', 'OptionalProperty[std_shapes.str, str]')
        total_exec_time = TypeAliasType('total_exec_time', 'OptionalProperty[std_shapes.duration, timedelta]')
        total_plan_time = TypeAliasType('total_plan_time', 'OptionalProperty[std_shapes.duration, timedelta]')


class __QueryStats_backlinks__(__ExternalObject_backlinks__):
    class __gel_reflection__(__ExternalObject_backlinks__.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'QueryStats')
        type_name = SchemaPath.from_segments('sys', 'QueryStats')
        @LazyClassProperty["dict[str, GelPointerReflection]"]
        @classmethod
        def pointers(cls,) -> dict[str, GelPointerReflection]:
            my_ptrs: dict[str, GelPointerReflection] = {}
            return (
                my_ptrs
                | __ExternalObject_backlinks__.__gel_reflection__.pointers
            )


class QueryStats(
    __QueryStats_default_shape__,
    ExternalObject,
    __gel_shape__="RequiredId"
):
    __backlinks__: GelObjectBacklinksModelDescriptor[__QueryStats_backlinks__] = GelObjectBacklinksModelDescriptor[__QueryStats_backlinks__]()

    tname__: Literal["sys::QueryStats"] = Field("sys::QueryStats", alias="__tname__")

    if TYPE_CHECKING:
        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            *,
            builtin: bool | DefaultValue = DEFAULT_VALUE,
            computed_fields: list[str] | None = None,
            internal: bool | DefaultValue = DEFAULT_VALUE,
            name: str,
            branch: Branch | None = None,
            calls: int | None = None,
            compilation_config: str | None = None,
            default_namespace: str | None = None,
            expect_one: bool | None = None,
            implicit_limit: int | None = None,
            inline_objectids: bool | None = None,
            inline_typeids: bool | None = None,
            inline_typenames: bool | None = None,
            max_exec_time: timedelta | None = None,
            max_plan_time: timedelta | None = None,
            mean_exec_time: timedelta | None = None,
            mean_plan_time: timedelta | None = None,
            min_exec_time: timedelta | None = None,
            min_plan_time: timedelta | None = None,
            minmax_stats_since: datetime | None = None,
            namespace_aliases: str | None = None,
            output_format: str | None = None,
            plans: int | None = None,
            protocol_version: tuple[int, int,] | None = None,
            query: str | None = None,
            query_type: str | None = None,
            rows: int | None = None,
            stats_since: datetime | None = None,
            stddev_exec_time: timedelta | None = None,
            stddev_plan_time: timedelta | None = None,
            tag: str | None = None,
            total_exec_time: timedelta | None = None,
            total_plan_time: timedelta | None = None,
        ) -> None:
            """Create a new sys::QueryStats object from keyword arguments.

            Call `db.save()` on the returned object to persist it in the database.
            """
            ...

        @overload  # type: ignore [misc, override, unused-ignore]
        def __init__(  # type: ignore [misc, override, unused-ignore]
            self,
            /,
            id: UUID,
            *,
            builtin: bool | UnspecifiedType = Unspecified,
            computed_fields: list[str] | None | UnspecifiedType = Unspecified,
            internal: bool | UnspecifiedType = Unspecified,
            name: str | UnspecifiedType = Unspecified,
            branch: Branch | None | UnspecifiedType = Unspecified,
            calls: int | None | UnspecifiedType = Unspecified,
            compilation_config: str | None | UnspecifiedType = Unspecified,
            default_namespace: str | None | UnspecifiedType = Unspecified,
            expect_one: bool | None | UnspecifiedType = Unspecified,
            implicit_limit: int | None | UnspecifiedType = Unspecified,
            inline_objectids: bool | None | UnspecifiedType = Unspecified,
            inline_typeids: bool | None | UnspecifiedType = Unspecified,
            inline_typenames: bool | None | UnspecifiedType = Unspecified,
            max_exec_time: timedelta | None | UnspecifiedType = Unspecified,
            max_plan_time: timedelta | None | UnspecifiedType = Unspecified,
            mean_exec_time: timedelta | None | UnspecifiedType = Unspecified,
            mean_plan_time: timedelta | None | UnspecifiedType = Unspecified,
            min_exec_time: timedelta | None | UnspecifiedType = Unspecified,
            min_plan_time: timedelta | None | UnspecifiedType = Unspecified,
            minmax_stats_since: datetime | None | UnspecifiedType = Unspecified,
            namespace_aliases: str | None | UnspecifiedType = Unspecified,
            output_format: str | None | UnspecifiedType = Unspecified,
            plans: int | None | UnspecifiedType = Unspecified,
            protocol_version: tuple[int, int,] | None | UnspecifiedType = Unspecified,
            query: str | None | UnspecifiedType = Unspecified,
            query_type: str | None | UnspecifiedType = Unspecified,
            rows: int | None | UnspecifiedType = Unspecified,
            stats_since: datetime | None | UnspecifiedType = Unspecified,
            stddev_exec_time: timedelta | None | UnspecifiedType = Unspecified,
            stddev_plan_time: timedelta | None | UnspecifiedType = Unspecified,
            tag: str | None | UnspecifiedType = Unspecified,
            total_exec_time: timedelta | None | UnspecifiedType = Unspecified,
            total_plan_time: timedelta | None | UnspecifiedType = Unspecified,
        ) -> None:
            """Update an existing sys::QueryStats object with the matching `id`.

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
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            branch: type[sys.Branch] | UnspecifiedType = Unspecified,
            calls: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            compilation_config: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
            default_namespace: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            expect_one: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            implicit_limit: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            inline_objectids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            inline_typeids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            inline_typenames: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            max_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            max_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            mean_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            mean_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            min_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            min_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            minmax_stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            namespace_aliases: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
            output_format: str | type[OutputFormat] | UnspecifiedType = Unspecified,
            plans: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            protocol_version: type[std___types__.MajorMinor_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            query: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            query_type: str | type[QueryType] | UnspecifiedType = Unspecified,
            rows: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            stddev_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            stddev_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            tag: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            total_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            total_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Update sys::QueryStats instances in the database.
            """
            ...

        @classmethod
        def select(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: PathAlias | Literal["*", "**"],
            id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            branch: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[sys.Branch] | UnspecifiedType = Unspecified,
            calls: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            compilation_config: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.json] | UnspecifiedType = Unspecified,
            default_namespace: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            expect_one: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            implicit_limit: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            inline_objectids: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            inline_typeids: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            inline_typenames: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            max_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            max_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            mean_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            mean_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            min_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            min_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            minmax_stats_since: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            namespace_aliases: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.json] | UnspecifiedType = Unspecified,
            output_format: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[OutputFormat] | UnspecifiedType = Unspecified,
            plans: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            protocol_version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinor_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            query: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            query_type: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryType] | UnspecifiedType = Unspecified,
            rows: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            stats_since: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            stddev_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            stddev_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            tag: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            total_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            total_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
        ) -> type[Self]:
            """Fetch sys::QueryStats instances from the database.
            """
            ...

        @classmethod
        def filter(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], type[std_shapes.bool]],
            id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
            builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
            internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            branch: type[sys.Branch] | UnspecifiedType = Unspecified,
            calls: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            compilation_config: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
            default_namespace: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            expect_one: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            implicit_limit: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            inline_objectids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            inline_typeids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            inline_typenames: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
            max_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            max_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            mean_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            mean_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            min_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            min_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            minmax_stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            namespace_aliases: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
            output_format: str | type[OutputFormat] | UnspecifiedType = Unspecified,
            plans: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            protocol_version: type[std___types__.MajorMinor_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
            query: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            query_type: str | type[QueryType] | UnspecifiedType = Unspecified,
            rows: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
            stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
            stddev_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            stddev_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            tag: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
            total_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
            total_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Fetch sys::QueryStats instances from the database.
            """
            ...

        @classmethod
        def order_by(  # type: ignore [misc, override, unused-ignore]
            cls,
            /,
            *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
            id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            calls: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            compilation_config: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            default_namespace: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            expect_one: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            implicit_limit: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            inline_objectids: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            inline_typeids: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            inline_typenames: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            max_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            max_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            mean_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            mean_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            min_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            min_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            minmax_stats_since: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            namespace_aliases: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            output_format: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            plans: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            query_type: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            rows: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            stats_since: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            stddev_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            stddev_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            tag: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            total_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
            total_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
        ) -> type[Self]:
            """Specify the sort order for the selection"""
            ...


    class __links__(ExternalObject.__links__):
        pass

    class __shapes__(ExternalObject.__shapes__):
        class Base(
            __QueryStats_default_shape__,
            ExternalObject.__shapes__.Base,
            GelObjectModel,
            __gel_shape__="Base"
        ):
            if TYPE_CHECKING:
                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    *,
                    builtin: bool | DefaultValue = DEFAULT_VALUE,
                    computed_fields: list[str] | None = None,
                    internal: bool | DefaultValue = DEFAULT_VALUE,
                    name: str,
                    branch: Branch | None = None,
                    calls: int | None = None,
                    compilation_config: str | None = None,
                    default_namespace: str | None = None,
                    expect_one: bool | None = None,
                    implicit_limit: int | None = None,
                    inline_objectids: bool | None = None,
                    inline_typeids: bool | None = None,
                    inline_typenames: bool | None = None,
                    max_exec_time: timedelta | None = None,
                    max_plan_time: timedelta | None = None,
                    mean_exec_time: timedelta | None = None,
                    mean_plan_time: timedelta | None = None,
                    min_exec_time: timedelta | None = None,
                    min_plan_time: timedelta | None = None,
                    minmax_stats_since: datetime | None = None,
                    namespace_aliases: str | None = None,
                    output_format: str | None = None,
                    plans: int | None = None,
                    protocol_version: tuple[int, int,] | None = None,
                    query: str | None = None,
                    query_type: str | None = None,
                    rows: int | None = None,
                    stats_since: datetime | None = None,
                    stddev_exec_time: timedelta | None = None,
                    stddev_plan_time: timedelta | None = None,
                    tag: str | None = None,
                    total_exec_time: timedelta | None = None,
                    total_plan_time: timedelta | None = None,
                ) -> None:
                    """Create a new sys::QueryStats object from keyword arguments.

                    Call `db.save()` on the returned object to persist it in the database.
                    """
                    ...

                @overload  # type: ignore [misc, override, unused-ignore]
                def __init__(  # type: ignore [misc, override, unused-ignore]
                    self,
                    /,
                    id: UUID,
                    *,
                    builtin: bool | UnspecifiedType = Unspecified,
                    computed_fields: list[str] | None | UnspecifiedType = Unspecified,
                    internal: bool | UnspecifiedType = Unspecified,
                    name: str | UnspecifiedType = Unspecified,
                    branch: Branch | None | UnspecifiedType = Unspecified,
                    calls: int | None | UnspecifiedType = Unspecified,
                    compilation_config: str | None | UnspecifiedType = Unspecified,
                    default_namespace: str | None | UnspecifiedType = Unspecified,
                    expect_one: bool | None | UnspecifiedType = Unspecified,
                    implicit_limit: int | None | UnspecifiedType = Unspecified,
                    inline_objectids: bool | None | UnspecifiedType = Unspecified,
                    inline_typeids: bool | None | UnspecifiedType = Unspecified,
                    inline_typenames: bool | None | UnspecifiedType = Unspecified,
                    max_exec_time: timedelta | None | UnspecifiedType = Unspecified,
                    max_plan_time: timedelta | None | UnspecifiedType = Unspecified,
                    mean_exec_time: timedelta | None | UnspecifiedType = Unspecified,
                    mean_plan_time: timedelta | None | UnspecifiedType = Unspecified,
                    min_exec_time: timedelta | None | UnspecifiedType = Unspecified,
                    min_plan_time: timedelta | None | UnspecifiedType = Unspecified,
                    minmax_stats_since: datetime | None | UnspecifiedType = Unspecified,
                    namespace_aliases: str | None | UnspecifiedType = Unspecified,
                    output_format: str | None | UnspecifiedType = Unspecified,
                    plans: int | None | UnspecifiedType = Unspecified,
                    protocol_version: tuple[int, int,] | None | UnspecifiedType = Unspecified,
                    query: str | None | UnspecifiedType = Unspecified,
                    query_type: str | None | UnspecifiedType = Unspecified,
                    rows: int | None | UnspecifiedType = Unspecified,
                    stats_since: datetime | None | UnspecifiedType = Unspecified,
                    stddev_exec_time: timedelta | None | UnspecifiedType = Unspecified,
                    stddev_plan_time: timedelta | None | UnspecifiedType = Unspecified,
                    tag: str | None | UnspecifiedType = Unspecified,
                    total_exec_time: timedelta | None | UnspecifiedType = Unspecified,
                    total_plan_time: timedelta | None | UnspecifiedType = Unspecified,
                ) -> None:
                    """Update an existing sys::QueryStats object with the matching `id`.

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
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    branch: type[sys.Branch] | UnspecifiedType = Unspecified,
                    calls: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    compilation_config: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
                    default_namespace: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    expect_one: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    implicit_limit: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    inline_objectids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    inline_typeids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    inline_typenames: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    max_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    max_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    mean_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    mean_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    min_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    min_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    minmax_stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    namespace_aliases: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
                    output_format: str | type[OutputFormat] | UnspecifiedType = Unspecified,
                    plans: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    protocol_version: type[std___types__.MajorMinor_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    query: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    query_type: str | type[QueryType] | UnspecifiedType = Unspecified,
                    rows: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    stddev_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    stddev_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    tag: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    total_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    total_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Update sys::QueryStats instances in the database.
                    """
                    ...

                @classmethod
                def select(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: PathAlias | Literal["*", "**"],
                    id: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    branch: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[sys.Branch] | UnspecifiedType = Unspecified,
                    calls: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    compilation_config: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.json] | UnspecifiedType = Unspecified,
                    default_namespace: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    expect_one: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    implicit_limit: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    inline_objectids: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    inline_typeids: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    inline_typenames: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    max_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    max_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    mean_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    mean_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    min_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    min_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    minmax_stats_since: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    namespace_aliases: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.json] | UnspecifiedType = Unspecified,
                    output_format: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[OutputFormat] | UnspecifiedType = Unspecified,
                    plans: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    protocol_version: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | type[std___types__.MajorMinor_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    query: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    query_type: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[QueryType] | UnspecifiedType = Unspecified,
                    rows: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    stats_since: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    stddev_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    stddev_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    tag: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    total_exec_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    total_plan_time: bool | Callable[[type[Self]], ExprCompatible] | ExprCompatible | timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    **computed: Callable[[type[Self]], ExprCompatible] | ExprCompatible | PyConstType,
                ) -> type[Self]:
                    """Fetch sys::QueryStats instances from the database.
                    """
                    ...

                @classmethod
                def filter(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], type[std_shapes.bool]],
                    id: UUID | type[std_shapes.uuid] | UnspecifiedType = Unspecified,
                    builtin: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    computed_fields: type[std_shapes.array[std_shapes.str]] | UnspecifiedType = Unspecified,
                    internal: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    name: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    branch: type[sys.Branch] | UnspecifiedType = Unspecified,
                    calls: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    compilation_config: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
                    default_namespace: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    expect_one: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    implicit_limit: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    inline_objectids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    inline_typeids: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    inline_typenames: bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
                    max_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    max_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    mean_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    mean_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    min_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    min_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    minmax_stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    namespace_aliases: str | type[std_shapes.json] | UnspecifiedType = Unspecified,
                    output_format: str | type[OutputFormat] | UnspecifiedType = Unspecified,
                    plans: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    protocol_version: type[std___types__.MajorMinor_Tuple_9ed0572f1b] | UnspecifiedType = Unspecified,
                    query: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    query_type: str | type[QueryType] | UnspecifiedType = Unspecified,
                    rows: int | type[std_shapes.int64] | UnspecifiedType = Unspecified,
                    stats_since: datetime | type[std_shapes.datetime] | UnspecifiedType = Unspecified,
                    stddev_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    stddev_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    tag: str | type[std_shapes.str] | UnspecifiedType = Unspecified,
                    total_exec_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                    total_plan_time: timedelta | type[std_shapes.duration] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Fetch sys::QueryStats instances from the database.
                    """
                    ...

                @classmethod
                def order_by(  # type: ignore [misc, override, unused-ignore]
                    cls,
                    /,
                    *exprs: Callable[[type[Self]], ExprCompatible] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str] | tuple[Callable[[type[Self]], ExprCompatible], Direction | str, EmptyDirection | str],
                    id: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    builtin: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    internal: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    name: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    calls: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    compilation_config: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    default_namespace: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    expect_one: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    implicit_limit: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    inline_objectids: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    inline_typeids: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    inline_typenames: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    max_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    max_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    mean_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    mean_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    min_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    min_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    minmax_stats_since: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    namespace_aliases: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    output_format: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    plans: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    query_type: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    rows: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    stats_since: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    stddev_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    stddev_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    tag: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    total_exec_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                    total_plan_time: Direction | str | str | bool | tuple[Direction | str, EmptyDirection | str] | UnspecifiedType = Unspecified,
                ) -> type[Self]:
                    """Specify the sort order for the selection"""
                    ...

        class NoId(Base, ExternalObject.__shapes__.NoId, __gel_shape__="NoId"):
            pass
        class OptionalId(
            Base,
            ExternalObject.__shapes__.OptionalId,
            __gel_shape__="OptionalId"
        ):
            pass
        class RequiredId(
            Base,
            ExternalObject.__shapes__.RequiredId,
            __gel_shape__="RequiredId"
        ):
            pass
        class RequiredProps(
            Base,
            ExternalObject.__shapes__.RequiredProps,
            __gel_shape__="RequiredProps"
        ):
            pass

        class PropsAsDeclared(
            Base,
            ExternalObject.__shapes__.PropsAsDeclared,
            __gel_shape__="PropsAsDeclared"
        ):
            calls: OptionalProperty[std_shapes.int64, int]
            compilation_config: OptionalProperty[std_shapes.json, str]
            default_namespace: OptionalProperty[std_shapes.str, str]
            expect_one: OptionalProperty[std_shapes.bool, bool]
            implicit_limit: OptionalProperty[std_shapes.int64, int]
            inline_objectids: OptionalProperty[std_shapes.bool, bool]
            inline_typeids: OptionalProperty[std_shapes.bool, bool]
            inline_typenames: OptionalProperty[std_shapes.bool, bool]
            max_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            max_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            mean_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            mean_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            min_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            min_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            minmax_stats_since: OptionalProperty[std_shapes.datetime, datetime]
            namespace_aliases: OptionalProperty[std_shapes.json, str]
            output_format: OptionalProperty[OutputFormat, str]
            plans: OptionalProperty[std_shapes.int64, int]
            protocol_version: OptionalProperty[std___types__.MajorMinor_Tuple_9ed0572f1b, tuple[int, int,]]
            query: OptionalProperty[std_shapes.str, str]
            query_type: OptionalProperty[QueryType, str]
            rows: OptionalProperty[std_shapes.int64, int]
            stats_since: OptionalProperty[std_shapes.datetime, datetime]
            stddev_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            stddev_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            tag: OptionalProperty[std_shapes.str, str]
            total_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            total_plan_time: OptionalProperty[std_shapes.duration, timedelta]

        class PropsAsOptional(
            Base,
            ExternalObject.__shapes__.PropsAsOptional,
            __gel_shape__="PropsAsOptional"
        ):
            calls: OptionalProperty[std_shapes.int64, int]
            compilation_config: OptionalProperty[std_shapes.json, str]
            default_namespace: OptionalProperty[std_shapes.str, str]
            expect_one: OptionalProperty[std_shapes.bool, bool]
            implicit_limit: OptionalProperty[std_shapes.int64, int]
            inline_objectids: OptionalProperty[std_shapes.bool, bool]
            inline_typeids: OptionalProperty[std_shapes.bool, bool]
            inline_typenames: OptionalProperty[std_shapes.bool, bool]
            max_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            max_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            mean_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            mean_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            min_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            min_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            minmax_stats_since: OptionalProperty[std_shapes.datetime, datetime]
            namespace_aliases: OptionalProperty[std_shapes.json, str]
            output_format: OptionalProperty[OutputFormat, str]
            plans: OptionalProperty[std_shapes.int64, int]
            protocol_version: OptionalProperty[std___types__.MajorMinor_Tuple_9ed0572f1b, tuple[int, int,]]
            query: OptionalProperty[std_shapes.str, str]
            query_type: OptionalProperty[QueryType, str]
            rows: OptionalProperty[std_shapes.int64, int]
            stats_since: OptionalProperty[std_shapes.datetime, datetime]
            stddev_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            stddev_plan_time: OptionalProperty[std_shapes.duration, timedelta]
            tag: OptionalProperty[std_shapes.str, str]
            total_exec_time: OptionalProperty[std_shapes.duration, timedelta]
            total_plan_time: OptionalProperty[std_shapes.duration, timedelta]

        class RequiredLinks(
            Base,
            ExternalObject.__shapes__.RequiredLinks,
            __gel_shape__="RequiredLinks"
        ):
            pass

        class LinksAsDeclared(
            Base,
            ExternalObject.__shapes__.LinksAsDeclared,
            __gel_shape__="LinksAsDeclared"
        ):
            branch: OptionalLink[sys_.Branch]

        class LinksAsOptional(
            Base,
            ExternalObject.__shapes__.LinksAsOptional,
            __gel_shape__="LinksAsOptional"
        ):
            branch: OptionalLink[sys_.Branch]

        class Create(
            NoId,
            PropsAsDeclared,
            LinksAsDeclared,
            ExternalObject.__shapes__.Create,
            __gel_shape__="Create"
        ):
            pass
        class Read(
            RequiredId,
            PropsAsDeclared,
            ExternalObject.__shapes__.Read,
            __gel_shape__="Read"
        ):
            pass
        class Update(
            OptionalId,
            PropsAsOptional,
            ExternalObject.__shapes__.Update,
            __gel_shape__="Update"
        ):
            pass


if not TYPE_CHECKING:
    QueryStats.__shapes__.RequiredId = QueryStats

class current_permissions(Global):
    class __gel_reflection__(GelSchemaMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'current_permissions')
class current_role(Global):
    class __gel_reflection__(GelSchemaMetadata.__gel_reflection__):
        name = SchemaPath.from_segments('sys', 'current_role')


from ... import sys as sys_  # noqa: E402 F403
from ...std import __types__ as std___types__  # noqa: E402 F403


__all__ = (
    'Branch',
    'ExtensionPackage',
    'ExtensionPackageMigration',
    'ExternalObject',
    'QueryStats',
    'Role',
    'SystemObject',
    '__Branch_backlinks__',
    '__Branch_base_shape__',
    '__Branch_default_shape__',
    '__ExtensionPackageMigration_backlinks__',
    '__ExtensionPackageMigration_base_shape__',
    '__ExtensionPackageMigration_default_shape__',
    '__ExtensionPackage_backlinks__',
    '__ExtensionPackage_base_shape__',
    '__ExtensionPackage_default_shape__',
    '__ExternalObject_backlinks__',
    '__ExternalObject_base_shape__',
    '__ExternalObject_default_shape__',
    '__QueryStats_backlinks__',
    '__QueryStats_base_shape__',
    '__QueryStats_default_shape__',
    '__Role_backlinks__',
    '__Role_base_shape__',
    '__Role_default_shape__',
    '__SystemObject_backlinks__',
    '__SystemObject_base_shape__',
    '__SystemObject_default_shape__',
)
