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

from datetime import timedelta

from gel import ConfigMemory
from gel.models.pydantic import (
    AnnotatedExpr,
    ComputedMultiLink,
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

from ..__shapes__ import cfg as base_shapes, std as std_shapes




class ConfigObject(base_shapes.ConfigObject, __gel_shape__="Default"):
    """type cfg::ConfigObject"""
    __gel_is_canonical__ = True



class AbstractConfig(
    base_shapes.AbstractConfig,
    ConfigObject,
    __gel_shape__="Default"
):
    """type cfg::AbstractConfig"""
    __gel_is_canonical__ = True

    _pg_prepared_statement_cache_size: Property[std_shapes.int16, int]
    allow_bare_ddl: OptionalProperty[base_shapes.AllowBareDDL, str]
    allow_dml_in_functions: OptionalProperty[std_shapes.bool, bool]
    allow_user_specified_id: OptionalProperty[std_shapes.bool, bool]
    apply_access_policies: OptionalProperty[std_shapes.bool, bool]
    apply_access_policies_pg: OptionalProperty[std_shapes.bool, bool]
    auth: OptionalMultiLink[Auth]
    auto_rebuild_query_cache: OptionalProperty[std_shapes.bool, bool]
    auto_rebuild_query_cache_timeout: OptionalProperty[std_shapes.duration, timedelta]
    cors_allow_origins: MultiProperty[std_shapes.str, str]
    current_email_provider_name: OptionalProperty[std_shapes.str, str]
    default_statistics_target: OptionalProperty[std_shapes.int64, int]
    default_transaction_access_mode: Property[sys_shapes.TransactionAccessMode, str]
    default_transaction_deferrable: Property[sys_shapes.TransactionDeferrability, str]
    default_transaction_isolation: Property[sys_shapes.TransactionIsolation, str]
    effective_cache_size: OptionalProperty[base_shapes.memory, ConfigMemory]
    effective_io_concurrency: OptionalProperty[std_shapes.int64, int]
    email_providers: OptionalMultiLink[EmailProviderConfig]
    extensions: ComputedMultiLink[ExtensionConfig]
    force_database_error: OptionalProperty[std_shapes.str, str]
    http_max_connections: OptionalProperty[std_shapes.int64, int]
    listen_addresses: MultiProperty[std_shapes.str, str]
    listen_port: Property[std_shapes.int32, int]
    maintenance_work_mem: OptionalProperty[base_shapes.memory, ConfigMemory]
    query_cache_mode: OptionalProperty[base_shapes.QueryCacheMode, str]
    query_cache_size: OptionalProperty[std_shapes.int32, int]
    query_execution_timeout: Property[std_shapes.duration, timedelta]
    query_work_mem: OptionalProperty[base_shapes.memory, ConfigMemory]
    session_idle_timeout: Property[std_shapes.duration, timedelta]
    session_idle_transaction_timeout: Property[std_shapes.duration, timedelta]
    shared_buffers: OptionalProperty[base_shapes.memory, ConfigMemory]
    simple_scoping: OptionalProperty[std_shapes.bool, bool]
    store_migration_sdl: OptionalProperty[base_shapes.StoreMigrationSDL, str]
    track_query_stats: OptionalProperty[base_shapes.QueryStatsOption, str]
    warn_old_scoping: OptionalProperty[std_shapes.bool, bool]


class Auth(base_shapes.Auth, ConfigObject, __gel_shape__="Default"):
    """type cfg::Auth"""
    __gel_is_canonical__ = True

    comment: OptionalProperty[std_shapes.str, str]
    method: OptionalLink[AuthMethod]
    priority: Property[std_shapes.int64, int]
    user: MultiProperty[std_shapes.str, str]


class AuthMethod(
    base_shapes.AuthMethod,
    ConfigObject,
    __gel_shape__="Default"
):
    """type cfg::AuthMethod"""
    __gel_is_canonical__ = True

    transports: MultiProperty[base_shapes.ConnectionTransport, str]


class EmailProviderConfig(
    base_shapes.EmailProviderConfig,
    ConfigObject,
    __gel_shape__="Default"
):
    """type cfg::EmailProviderConfig"""
    __gel_is_canonical__ = True

    name: Property[std_shapes.str, str]


class ExtensionConfig(
    base_shapes.ExtensionConfig,
    ConfigObject,
    __gel_shape__="Default"
):
    """type cfg::ExtensionConfig"""
    __gel_is_canonical__ = True

    cfg: AbstractConfig


class Config(base_shapes.Config, AbstractConfig, __gel_shape__="Default"):
    """type cfg::Config"""
    __gel_is_canonical__ = True



class DatabaseConfig(
    base_shapes.DatabaseConfig,
    AbstractConfig,
    __gel_shape__="Default"
):
    """type cfg::DatabaseConfig"""
    __gel_is_canonical__ = True



class InstanceConfig(
    base_shapes.InstanceConfig,
    AbstractConfig,
    __gel_shape__="Default"
):
    """type cfg::InstanceConfig"""
    __gel_is_canonical__ = True



class JWT(base_shapes.JWT, AuthMethod, __gel_shape__="Default"):
    """type cfg::JWT"""
    __gel_is_canonical__ = True

    transports: MultiProperty[base_shapes.ConnectionTransport, str]


class Password(base_shapes.Password, AuthMethod, __gel_shape__="Default"):
    """type cfg::Password"""
    __gel_is_canonical__ = True

    transports: MultiProperty[base_shapes.ConnectionTransport, str]


class SCRAM(base_shapes.SCRAM, AuthMethod, __gel_shape__="Default"):
    """type cfg::SCRAM"""
    __gel_is_canonical__ = True

    transports: MultiProperty[base_shapes.ConnectionTransport, str]


class Trust(base_shapes.Trust, AuthMethod, __gel_shape__="Default"):
    """type cfg::Trust"""
    __gel_is_canonical__ = True



class mTLS(base_shapes.mTLS, AuthMethod, __gel_shape__="Default"):
    """type cfg::mTLS"""
    __gel_is_canonical__ = True

    transports: MultiProperty[base_shapes.ConnectionTransport, str]


class SMTPProviderConfig(
    base_shapes.SMTPProviderConfig,
    EmailProviderConfig,
    __gel_shape__="Default"
):
    """type cfg::SMTPProviderConfig"""
    __gel_is_canonical__ = True

    host: OptionalProperty[std_shapes.str, str]
    password: OptionalProperty[std_shapes.str, str]
    port: OptionalProperty[std_shapes.int32, int]
    security: Property[base_shapes.SMTPSecurity, str]
    sender: OptionalProperty[std_shapes.str, str]
    timeout_per_attempt: Property[std_shapes.duration, timedelta]
    timeout_per_email: Property[std_shapes.duration, timedelta]
    username: OptionalProperty[std_shapes.str, str]
    validate_certs: Property[std_shapes.bool, bool]
# function cfg::get_config_json(named only sources: optional array<std::str> = {}, named only max_source: optional std::str = {}) -> std::json
def get_config_json(
    *,
    sources: std_shapes.array[std_shapes.str] | type[std_shapes.array[std_shapes.str]] | None | UnspecifiedType = Unspecified,
    max_source: std_shapes.str | str | type[std_shapes.str] | None | UnspecifiedType = Unspecified,
) -> type[std_shapes.json]:
    match max_source:
        case str():
            max_source = std_shapes.str(max_source)
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {
            "sources": empty_set_if_none(sources, std_shapes.array[std_shapes.str]),
            "max_source": empty_set_if_none(max_source, std_shapes.str),
        }.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = std_shapes.json  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="cfg::get_config_json",
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )




from ..__shapes__ import sys as sys_shapes  # noqa: E402 F403


AllowBareDDL = base_shapes.AllowBareDDL
ConnectionTransport = base_shapes.ConnectionTransport
QueryCacheMode = base_shapes.QueryCacheMode
QueryStatsOption = base_shapes.QueryStatsOption
SMTPSecurity = base_shapes.SMTPSecurity
StoreMigrationSDL = base_shapes.StoreMigrationSDL
memory = base_shapes.memory


__all__ = (
    'AbstractConfig',
    'AllowBareDDL',
    'Auth',
    'AuthMethod',
    'Config',
    'ConfigObject',
    'ConnectionTransport',
    'DatabaseConfig',
    'EmailProviderConfig',
    'ExtensionConfig',
    'InstanceConfig',
    'JWT',
    'Password',
    'QueryCacheMode',
    'QueryStatsOption',
    'SCRAM',
    'SMTPProviderConfig',
    'SMTPSecurity',
    'StoreMigrationSDL',
    'Trust',
    'get_config_json',
    'mTLS',
    'memory',
)
