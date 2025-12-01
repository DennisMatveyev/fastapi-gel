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

from typing import TYPE_CHECKING, TypeVar

from gel.models.pydantic import (
    AnnotatedExpr,
    BaseAlias,
    DeferredImport,
    ExprCompatible,
    FuncCall,
    Unspecified,
    UnspecifiedType,
    empty_set_if_none
)

from ..__shapes__ import std as std_shapes

if TYPE_CHECKING:

    class std___types__:
        from .__types__ import (
            ObjectScore_Tuple_9ed0572f1b as ObjectScore_Tuple_9ed0572f1b
        )

else:

    std___types__ = DeferredImport(".", attr="__types__", alias="std___types__", package=__package__)


_T_anyobject = TypeVar("_T_anyobject", bound='std_shapes.anyobject')


# function std::fts::search(object: anyobject, query: std::str, named only language: std::str = <std::str>std::fts::Language.eng, named only weights: optional array<std::float64> = {}) -> optional tuple<object:anyobject, score:std::float32>
def search(
    object: type[_T_anyobject],
    query: std_shapes.str | str | type[std_shapes.str],
    *,
    language: std_shapes.str | str | type[std_shapes.str] | UnspecifiedType = Unspecified,
    weights: std_shapes.array[std_shapes.float64] | type[std_shapes.array[std_shapes.float64]] | None | UnspecifiedType = Unspecified,
) -> type[std___types__.ObjectScore_Tuple_9ed0572f1b] | None:
    match query:
        case str():
            query = std_shapes.str(query)
    match language:
        case str():
            language = std_shapes.str(language)
    __anyobject__: type[std_shapes.anytype]
    __t__ = object.__gel_origin__ if isinstance(object, BaseAlias) else object
    __anyobject__ = __t__  # type: ignore [assignment, misc, unused-ignore]
    __args__: list[ExprCompatible] = [object, query,]
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {
            "language": language,
            "weights": empty_set_if_none(weights, std_shapes.array[std_shapes.float64]),
        }.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = std___types__.ObjectScore_Tuple_9ed0572f1b  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::fts::search",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::fts::with_options(text: std::str, named only language: std::anyenum, named only weight_category: optional std::fts::Weight = std::fts::Weight.A) -> std::fts::document
def with_options(
    text: std_shapes.str | str | type[std_shapes.str],
    *,
    language: std_shapes.anyenum | type[std_shapes.anyenum],
    weight_category: base_shapes.Weight | type[base_shapes.Weight] | None | UnspecifiedType = Unspecified,
) -> type[base_shapes.document]:
    match text:
        case str():
            text = std_shapes.str(text)
    __args__: list[ExprCompatible] = [text,]
    __kwargs__: dict[str, ExprCompatible] = {
        **{"language": language,},
        **{
            __k__: __v__
            for __k__, __v__ in {
                "weight_category": empty_set_if_none(weight_category, base_shapes.Weight),
            }.items()
            if not isinstance(__v__, UnspecifiedType)
        },
    }
    __rtype__ = base_shapes.document  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::fts::with_options",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )




from ..__shapes__.std import fts as base_shapes  # noqa: E402 F403


ElasticLanguage = base_shapes.ElasticLanguage
Language = base_shapes.Language
LuceneLanguage = base_shapes.LuceneLanguage
PGLanguage = base_shapes.PGLanguage
Weight = base_shapes.Weight
document = base_shapes.document


__all__ = (
    'ElasticLanguage',
    'Language',
    'LuceneLanguage',
    'PGLanguage',
    'Weight',
    'document',
    'search',
    'with_options',
)
