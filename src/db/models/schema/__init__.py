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

from gel.models import pydantic
from gel.models.pydantic import (
    ComputedMultiLink,
    ComputedProperty,
    MultiProperty,
    OptionalLink,
    OptionalMultiLink,
    OptionalMultiLinkWithProps,
    OptionalProperty
)

from ..__shapes__ import schema as base_shapes, std as std_shapes




class Object(base_shapes.Object, __gel_shape__="Default"):
    """type schema::Object"""
    __gel_is_canonical__ = True

    builtin: pydantic.Property[std_shapes.bool, bool]
    computed_fields: OptionalProperty[std_shapes.array[std_shapes.str], list[str]]
    internal: pydantic.Property[std_shapes.bool, bool]
    name: pydantic.Property[std_shapes.str, str]


class TupleElement(base_shapes.TupleElement, __gel_shape__="Default"):
    """type schema::TupleElement"""
    __gel_is_canonical__ = True

    name: OptionalProperty[std_shapes.str, str]
    type: Type


class AnnotationSubject(
    base_shapes.AnnotationSubject,
    Object,
    __gel_shape__="Default"
):
    """type schema::AnnotationSubject"""
    __gel_is_canonical__ = True

    annotations: OptionalMultiLinkWithProps[AnnotationSubject.__links__.annotations, Annotation]


class Delta(base_shapes.Delta, Object, __gel_shape__="Default"):
    """type schema::Delta"""
    __gel_is_canonical__ = True

    parents: OptionalMultiLink[Delta]


class FutureBehavior(
    base_shapes.FutureBehavior,
    Object,
    __gel_shape__="Default"
):
    """type schema::FutureBehavior"""
    __gel_is_canonical__ = True



class Parameter(base_shapes.Parameter, Object, __gel_shape__="Default"):
    """type schema::Parameter"""
    __gel_is_canonical__ = True

    default: OptionalProperty[std_shapes.str, str]
    kind: pydantic.Property[base_shapes.ParameterKind, str]
    num: pydantic.Property[std_shapes.int64, int]
    type: Type
    typemod: pydantic.Property[base_shapes.TypeModifier, str]


class Source(base_shapes.Source, Object, __gel_shape__="Default"):
    """type schema::Source"""
    __gel_is_canonical__ = True

    indexes: OptionalMultiLinkWithProps[Source.__links__.indexes, Index]
    pointers: OptionalMultiLinkWithProps[Source.__links__.pointers, Pointer]


class SubclassableObject(
    base_shapes.SubclassableObject,
    Object,
    __gel_shape__="Default"
):
    """type schema::SubclassableObject"""
    __gel_is_canonical__ = True

    abstract: OptionalProperty[std_shapes.bool, bool]
    final: ComputedProperty[std_shapes.bool, bool]


class VolatilitySubject(
    base_shapes.VolatilitySubject,
    Object,
    __gel_shape__="Default"
):
    """type schema::VolatilitySubject"""
    __gel_is_canonical__ = True

    volatility: OptionalProperty[base_shapes.Volatility, str]


class Alias(base_shapes.Alias, AnnotationSubject, __gel_shape__="Default"):
    """type schema::Alias"""
    __gel_is_canonical__ = True

    expr: pydantic.Property[std_shapes.str, str]
    type: OptionalLink[Type]


class CallableObject(
    base_shapes.CallableObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::CallableObject"""
    __gel_is_canonical__ = True

    params: OptionalMultiLinkWithProps[CallableObject.__links__.params, Parameter]
    return_type: OptionalLink[Type]
    return_typemod: OptionalProperty[base_shapes.TypeModifier, str]


class Extension(
    base_shapes.Extension,
    AnnotationSubject,
    Object,
    __gel_shape__="Default"
):
    """type schema::Extension"""
    __gel_is_canonical__ = True

    package: sys.ExtensionPackage


class Global(base_shapes.Global, AnnotationSubject, __gel_shape__="Default"):
    """type schema::Global"""
    __gel_is_canonical__ = True

    cardinality: OptionalProperty[base_shapes.Cardinality, str]
    default: OptionalProperty[std_shapes.str, str]
    expr: OptionalProperty[std_shapes.str, str]
    required: OptionalProperty[std_shapes.bool, bool]
    target: OptionalLink[Type]


class Migration(
    base_shapes.Migration,
    AnnotationSubject,
    Object,
    __gel_shape__="Default"
):
    """type schema::Migration"""
    __gel_is_canonical__ = True

    generated_by: OptionalProperty[base_shapes.MigrationGeneratedBy, str]
    message: OptionalProperty[std_shapes.str, str]
    parents: OptionalMultiLink[Migration]
    script: pydantic.Property[std_shapes.str, str]
    sdl: OptionalProperty[std_shapes.str, str]


class Module(
    base_shapes.Module,
    AnnotationSubject,
    Object,
    __gel_shape__="Default"
):
    """type schema::Module"""
    __gel_is_canonical__ = True



class Permission(
    base_shapes.Permission,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Permission"""
    __gel_is_canonical__ = True



class InheritingObject(
    base_shapes.InheritingObject,
    SubclassableObject,
    __gel_shape__="Default"
):
    """type schema::InheritingObject"""
    __gel_is_canonical__ = True

    ancestors: OptionalMultiLinkWithProps[InheritingObject.__links__.ancestors, InheritingObject]
    bases: OptionalMultiLinkWithProps[InheritingObject.__links__.bases, InheritingObject]
    inherited_fields: OptionalProperty[std_shapes.array[std_shapes.str], list[str]]


class Type(
    base_shapes.Type,
    SubclassableObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Type"""
    __gel_is_canonical__ = True

    expr: OptionalProperty[std_shapes.str, str]
    from_alias: OptionalProperty[std_shapes.bool, bool]


class Cast(
    base_shapes.Cast,
    AnnotationSubject,
    VolatilitySubject,
    __gel_shape__="Default"
):
    """type schema::Cast"""
    __gel_is_canonical__ = True

    allow_assignment: OptionalProperty[std_shapes.bool, bool]
    allow_implicit: OptionalProperty[std_shapes.bool, bool]
    from_type: OptionalLink[Type]
    to_type: OptionalLink[Type]


class Function(
    base_shapes.Function,
    CallableObject,
    VolatilitySubject,
    __gel_shape__="Default"
):
    """type schema::Function"""
    __gel_is_canonical__ = True

    body: OptionalProperty[std_shapes.str, str]
    language: pydantic.Property[std_shapes.str, str]
    preserves_optionality: OptionalProperty[std_shapes.bool, bool]
    required_permissions: OptionalMultiLinkWithProps[Function.__links__.required_permissions, Permission]
    used_globals: OptionalMultiLinkWithProps[Function.__links__.used_globals, Global]
    used_permissions: OptionalMultiLinkWithProps[Function.__links__.used_permissions, Permission]


class Operator(
    base_shapes.Operator,
    CallableObject,
    VolatilitySubject,
    __gel_shape__="Default"
):
    """type schema::Operator"""
    __gel_is_canonical__ = True

    abstract: OptionalProperty[std_shapes.bool, bool]
    operator_kind: OptionalProperty[base_shapes.OperatorKind, str]


class AccessPolicy(
    base_shapes.AccessPolicy,
    InheritingObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::AccessPolicy"""
    __gel_is_canonical__ = True

    access_kinds: MultiProperty[base_shapes.AccessKind, str]
    action: pydantic.Property[base_shapes.AccessPolicyAction, str]
    condition: OptionalProperty[std_shapes.str, str]
    errmessage: OptionalProperty[std_shapes.str, str]
    expr: OptionalProperty[std_shapes.str, str]
    subject: ObjectType


class Annotation(
    base_shapes.Annotation,
    InheritingObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Annotation"""
    __gel_is_canonical__ = True

    inheritable: OptionalProperty[std_shapes.bool, bool]


class ConsistencySubject(
    base_shapes.ConsistencySubject,
    InheritingObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::ConsistencySubject"""
    __gel_is_canonical__ = True

    constraints: OptionalMultiLinkWithProps[ConsistencySubject.__links__.constraints, Constraint]


class Constraint(
    base_shapes.Constraint,
    CallableObject,
    InheritingObject,
    __gel_shape__="Default"
):
    """type schema::Constraint"""
    __gel_is_canonical__ = True

    delegated: OptionalProperty[std_shapes.bool, bool]
    errmessage: OptionalProperty[std_shapes.str, str]
    except_expr: OptionalProperty[std_shapes.str, str]
    expr: OptionalProperty[std_shapes.str, str]
    finalexpr: OptionalProperty[std_shapes.str, str]
    params: OptionalMultiLinkWithProps[Constraint.__links__.params, Parameter]
    subject: OptionalLink[ConsistencySubject]
    subjectexpr: OptionalProperty[std_shapes.str, str]


class Index(
    base_shapes.Index,
    InheritingObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Index"""
    __gel_is_canonical__ = True

    active: OptionalProperty[std_shapes.bool, bool]
    build_concurrently: OptionalProperty[std_shapes.bool, bool]
    deferrability: OptionalProperty[base_shapes.IndexDeferrability, str]
    deferred: OptionalProperty[std_shapes.bool, bool]
    except_expr: OptionalProperty[std_shapes.str, str]
    expr: OptionalProperty[std_shapes.str, str]
    kwargs: OptionalProperty[std_shapes.array[std___types__.NameExpr_Tuple_9ed0572f1b], list[tuple[str, str,]]]
    params: OptionalMultiLinkWithProps[Index.__links__.params, Parameter]


class Rewrite(
    base_shapes.Rewrite,
    InheritingObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Rewrite"""
    __gel_is_canonical__ = True

    expr: pydantic.Property[std_shapes.str, str]
    kind: pydantic.Property[base_shapes.TriggerKind, str]
    subject: Pointer


class Trigger(
    base_shapes.Trigger,
    InheritingObject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Trigger"""
    __gel_is_canonical__ = True

    condition: OptionalProperty[std_shapes.str, str]
    expr: OptionalProperty[std_shapes.str, str]
    kinds: MultiProperty[base_shapes.TriggerKind, str]
    scope: pydantic.Property[base_shapes.TriggerScope, str]
    subject: ObjectType
    timing: pydantic.Property[base_shapes.TriggerTiming, str]


class PrimitiveType(base_shapes.PrimitiveType, Type, __gel_shape__="Default"):
    """type schema::PrimitiveType"""
    __gel_is_canonical__ = True



class PseudoType(
    base_shapes.PseudoType,
    InheritingObject,
    Type,
    __gel_shape__="Default"
):
    """type schema::PseudoType"""
    __gel_is_canonical__ = True



class ObjectType(
    base_shapes.ObjectType,
    Source,
    ConsistencySubject,
    InheritingObject,
    Type,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::ObjectType"""
    __gel_is_canonical__ = True

    access_policies: OptionalMultiLinkWithProps[ObjectType.__links__.access_policies, AccessPolicy]
    compound_type: ComputedProperty[std_shapes.bool, bool]
    intersection_of: OptionalMultiLink[ObjectType]
    links: ComputedMultiLink[Link]
    properties: ComputedMultiLink[Property]
    triggers: OptionalMultiLinkWithProps[ObjectType.__links__.triggers, Trigger]
    union_of: OptionalMultiLink[ObjectType]


class Pointer(
    base_shapes.Pointer,
    ConsistencySubject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::Pointer"""
    __gel_is_canonical__ = True

    cardinality: OptionalProperty[base_shapes.Cardinality, str]
    default: OptionalProperty[std_shapes.str, str]
    expr: OptionalProperty[std_shapes.str, str]
    linkful: OptionalProperty[std_shapes.bool, bool]
    protected: OptionalProperty[std_shapes.bool, bool]
    readonly: OptionalProperty[std_shapes.bool, bool]
    required: OptionalProperty[std_shapes.bool, bool]
    rewrites: OptionalMultiLinkWithProps[Pointer.__links__.rewrites, Rewrite]
    secret: OptionalProperty[std_shapes.bool, bool]
    source: OptionalLink[Source]
    splat_strategy: OptionalProperty[base_shapes.SplatStrategy, str]
    target: OptionalLink[Type]


class CollectionType(
    base_shapes.CollectionType,
    PrimitiveType,
    __gel_shape__="Default"
):
    """type schema::CollectionType"""
    __gel_is_canonical__ = True



class ScalarType(
    base_shapes.ScalarType,
    PrimitiveType,
    ConsistencySubject,
    AnnotationSubject,
    __gel_shape__="Default"
):
    """type schema::ScalarType"""
    __gel_is_canonical__ = True

    arg_values: OptionalProperty[std_shapes.array[std_shapes.str], list[str]]
    default: OptionalProperty[std_shapes.str, str]
    enum_values: OptionalProperty[std_shapes.array[std_shapes.str], list[str]]


class Link(base_shapes.Link, Pointer, Source, __gel_shape__="Default"):
    """type schema::Link"""
    __gel_is_canonical__ = True

    on_source_delete: OptionalProperty[base_shapes.SourceDeleteAction, str]
    on_target_delete: OptionalProperty[base_shapes.TargetDeleteAction, str]
    properties: ComputedMultiLink[Property]
    target: OptionalLink[ObjectType]


class Property(base_shapes.Property, Pointer, __gel_shape__="Default"):
    """type schema::Property"""
    __gel_is_canonical__ = True



class Array(base_shapes.Array, CollectionType, __gel_shape__="Default"):
    """type schema::Array"""
    __gel_is_canonical__ = True

    dimensions: OptionalProperty[std_shapes.array[std_shapes.int16], list[int]]
    element_type: Type


class MultiRange(
    base_shapes.MultiRange,
    CollectionType,
    __gel_shape__="Default"
):
    """type schema::MultiRange"""
    __gel_is_canonical__ = True

    element_type: Type


class Range(base_shapes.Range, CollectionType, __gel_shape__="Default"):
    """type schema::Range"""
    __gel_is_canonical__ = True

    element_type: Type


class Tuple(base_shapes.Tuple, CollectionType, __gel_shape__="Default"):
    """type schema::Tuple"""
    __gel_is_canonical__ = True

    element_types: OptionalMultiLinkWithProps[Tuple.__links__.element_types, TupleElement]
    named: pydantic.Property[std_shapes.bool, bool]


class ArrayExprAlias(
    base_shapes.ArrayExprAlias,
    Array,
    __gel_shape__="Default"
):
    """type schema::ArrayExprAlias"""
    __gel_is_canonical__ = True



class MultiRangeExprAlias(
    base_shapes.MultiRangeExprAlias,
    MultiRange,
    __gel_shape__="Default"
):
    """type schema::MultiRangeExprAlias"""
    __gel_is_canonical__ = True



class RangeExprAlias(
    base_shapes.RangeExprAlias,
    Range,
    __gel_shape__="Default"
):
    """type schema::RangeExprAlias"""
    __gel_is_canonical__ = True



class TupleExprAlias(
    base_shapes.TupleExprAlias,
    Tuple,
    __gel_shape__="Default"
):
    """type schema::TupleExprAlias"""
    __gel_is_canonical__ = True



from .. import sys  # noqa: E402 F403
from ..std import __types__ as std___types__  # noqa: E402 F403


AccessKind = base_shapes.AccessKind
AccessPolicyAction = base_shapes.AccessPolicyAction
Cardinality = base_shapes.Cardinality
IndexDeferrability = base_shapes.IndexDeferrability
MigrationGeneratedBy = base_shapes.MigrationGeneratedBy
OperatorKind = base_shapes.OperatorKind
ParameterKind = base_shapes.ParameterKind
RewriteKind = base_shapes.RewriteKind
SourceDeleteAction = base_shapes.SourceDeleteAction
SplatStrategy = base_shapes.SplatStrategy
TargetDeleteAction = base_shapes.TargetDeleteAction
TriggerKind = base_shapes.TriggerKind
TriggerScope = base_shapes.TriggerScope
TriggerTiming = base_shapes.TriggerTiming
TypeModifier = base_shapes.TypeModifier
Volatility = base_shapes.Volatility


__all__ = (
    'AccessKind',
    'AccessPolicy',
    'AccessPolicyAction',
    'Alias',
    'Annotation',
    'AnnotationSubject',
    'Array',
    'ArrayExprAlias',
    'CallableObject',
    'Cardinality',
    'Cast',
    'CollectionType',
    'ConsistencySubject',
    'Constraint',
    'Delta',
    'Extension',
    'Function',
    'FutureBehavior',
    'Global',
    'Index',
    'IndexDeferrability',
    'InheritingObject',
    'Link',
    'Migration',
    'MigrationGeneratedBy',
    'Module',
    'MultiRange',
    'MultiRangeExprAlias',
    'Object',
    'ObjectType',
    'Operator',
    'OperatorKind',
    'Parameter',
    'ParameterKind',
    'Permission',
    'Pointer',
    'PrimitiveType',
    'Property',
    'PseudoType',
    'Range',
    'RangeExprAlias',
    'Rewrite',
    'RewriteKind',
    'ScalarType',
    'Source',
    'SourceDeleteAction',
    'SplatStrategy',
    'SubclassableObject',
    'TargetDeleteAction',
    'Trigger',
    'TriggerKind',
    'TriggerScope',
    'TriggerTiming',
    'Tuple',
    'TupleElement',
    'TupleExprAlias',
    'Type',
    'TypeModifier',
    'Volatility',
    'VolatilitySubject',
)
