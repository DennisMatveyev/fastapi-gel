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

from datetime import datetime, timedelta
from uuid import UUID

from gel.models.pydantic import (
    AnnotatedExpr,
    ComputedMultiProperty,
    ComputedProperty,
    ExprCompatible,
    FuncCall,
    MultiProperty,
    OptionalLink,
    OptionalMultiLink,
    OptionalProperty,
    Property,
    Unspecified,
    UnspecifiedType,
    empty_set_if_none
)

from .. import schema
from ..__shapes__ import sys as base_shapes, std as std_shapes




class SystemObject(
    base_shapes.SystemObject,
    schema.Object,
    __gel_shape__="Default"
):
    """type sys::SystemObject"""
    __gel_is_canonical__ = True



class ExtensionPackage(
    base_shapes.ExtensionPackage,
    SystemObject,
    schema.AnnotationSubject,
    __gel_shape__="Default"
):
    """type sys::ExtensionPackage"""
    __gel_is_canonical__ = True

    script: Property[std_shapes.str, str]
    version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]


class ExtensionPackageMigration(
    base_shapes.ExtensionPackageMigration,
    SystemObject,
    schema.AnnotationSubject,
    __gel_shape__="Default"
):
    """type sys::ExtensionPackageMigration"""
    __gel_is_canonical__ = True

    from_version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]
    script: Property[std_shapes.str, str]
    to_version: Property[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b, tuple[int, int, str, int, list[str],]]


class ExternalObject(
    base_shapes.ExternalObject,
    SystemObject,
    __gel_shape__="Default"
):
    """type sys::ExternalObject"""
    __gel_is_canonical__ = True



class Role(
    base_shapes.Role,
    SystemObject,
    schema.InheritingObject,
    schema.AnnotationSubject,
    __gel_shape__="Default"
):
    """type sys::Role"""
    __gel_is_canonical__ = True

    all_permissions: ComputedMultiProperty[std_shapes.str, str]
    apply_access_policies_pg_default: OptionalProperty[std_shapes.bool, bool]
    branches: MultiProperty[std_shapes.str, str]
    is_superuser: ComputedProperty[std_shapes.bool, bool]
    member_of: OptionalMultiLink[Role]
    name: Property[std_shapes.str, str]
    password: OptionalProperty[std_shapes.str, str]
    permissions: MultiProperty[std_shapes.str, str]
    superuser: Property[std_shapes.bool, bool]


class Branch(
    base_shapes.Branch,
    ExternalObject,
    schema.AnnotationSubject,
    __gel_shape__="Default"
):
    """type sys::Branch"""
    __gel_is_canonical__ = True

    last_migration: OptionalProperty[std_shapes.str, str]
    name: Property[std_shapes.str, str]


class QueryStats(
    base_shapes.QueryStats,
    ExternalObject,
    __gel_shape__="Default"
):
    """type sys::QueryStats"""
    __gel_is_canonical__ = True

    branch: OptionalLink[Branch]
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
    output_format: OptionalProperty[base_shapes.OutputFormat, str]
    plans: OptionalProperty[std_shapes.int64, int]
    protocol_version: OptionalProperty[std___types__.MajorMinor_Tuple_9ed0572f1b, tuple[int, int,]]
    query: OptionalProperty[std_shapes.str, str]
    query_type: OptionalProperty[base_shapes.QueryType, str]
    rows: OptionalProperty[std_shapes.int64, int]
    stats_since: OptionalProperty[std_shapes.datetime, datetime]
    stddev_exec_time: OptionalProperty[std_shapes.duration, timedelta]
    stddev_plan_time: OptionalProperty[std_shapes.duration, timedelta]
    tag: OptionalProperty[std_shapes.str, str]
    total_exec_time: OptionalProperty[std_shapes.duration, timedelta]
    total_plan_time: OptionalProperty[std_shapes.duration, timedelta]
# function sys::approximate_count(type: schema::ObjectType, named only ignore_subtypes: std::bool = false) -> std::int64
def approximate_count(
    type: type[schema.ObjectType],
    *,
    ignore_subtypes: bool | std_shapes.bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
) -> type[std_shapes.int64]:
    match ignore_subtypes:
        case bool():
            ignore_subtypes = std_shapes.bool(ignore_subtypes)
    __args__: list[ExprCompatible] = [type,]
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {"ignore_subtypes": ignore_subtypes,}.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = std_shapes.int64  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::approximate_count",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::get_current_branch() -> std::str
def get_current_branch() -> type[std_shapes.str]:
    __rtype__ = std_shapes.str  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::get_current_branch",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::get_current_database() -> std::str
def get_current_database() -> type[std_shapes.str]:
    __rtype__ = std_shapes.str  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::get_current_database",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::get_instance_name() -> std::str
def get_instance_name() -> type[std_shapes.str]:
    __rtype__ = std_shapes.str  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::get_instance_name",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::get_transaction_isolation() -> sys::TransactionIsolation
def get_transaction_isolation() -> type[base_shapes.TransactionIsolation]:
    __rtype__ = base_shapes.TransactionIsolation  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::get_transaction_isolation",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::get_version() -> tuple<major:std::int64, minor:std::int64, stage:sys::VersionStage, stage_no:std::int64, local:array<std::str>>
def get_version(
    
) -> type[std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b]:
    __rtype__ = std___types__.MajorMinorStageStage_noLocal_Tuple_9ed0572f1b  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::get_version",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::get_version_as_str() -> std::str
def get_version_as_str() -> type[std_shapes.str]:
    __rtype__ = std_shapes.str  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::get_version_as_str",
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function sys::reset_query_stats(named only branch_name: optional std::str = {}, named only id: optional std::uuid = {}, named only minmax_only: optional std::bool = false) -> optional std::datetime
def reset_query_stats(
    *,
    branch_name: std_shapes.str | str | type[std_shapes.str] | None | UnspecifiedType = Unspecified,
    id: UUID | std_shapes.uuid | type[std_shapes.uuid] | None | UnspecifiedType = Unspecified,
    minmax_only: bool | std_shapes.bool | type[std_shapes.bool] | None | UnspecifiedType = Unspecified,
) -> type[std_shapes.datetime] | None:
    match branch_name:
        case str():
            branch_name = std_shapes.str(branch_name)
    match id:
        case UUID():
            id = std_shapes.uuid(id)
    match minmax_only:
        case bool():
            minmax_only = std_shapes.bool(minmax_only)
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {
            "branch_name": empty_set_if_none(branch_name, std_shapes.str),
            "id": empty_set_if_none(id, std_shapes.uuid),
            "minmax_only": empty_set_if_none(minmax_only, std_shapes.bool),
        }.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = std_shapes.datetime  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="sys::reset_query_stats",
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )




from ..std import __types__ as std___types__  # noqa: E402 F403


OutputFormat = base_shapes.OutputFormat
QueryType = base_shapes.QueryType
TransactionAccessMode = base_shapes.TransactionAccessMode
TransactionDeferrability = base_shapes.TransactionDeferrability
TransactionIsolation = base_shapes.TransactionIsolation
VersionStage = base_shapes.VersionStage
current_permissions = base_shapes.current_permissions.global_(std_shapes.array[std_shapes.str])

current_role = base_shapes.current_role.global_(std_shapes.str)



__all__ = (
    'Branch',
    'ExtensionPackage',
    'ExtensionPackageMigration',
    'ExternalObject',
    'OutputFormat',
    'QueryStats',
    'QueryType',
    'Role',
    'SystemObject',
    'TransactionAccessMode',
    'TransactionDeferrability',
    'TransactionIsolation',
    'VersionStage',
    'approximate_count',
    'get_current_branch',
    'get_current_database',
    'get_instance_name',
    'get_transaction_isolation',
    'get_version',
    'get_version_as_str',
    'reset_query_stats',
)
