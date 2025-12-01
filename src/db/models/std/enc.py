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

from typing import TYPE_CHECKING

from gel.models.pydantic import (
    AnnotatedExpr,
    DeferredImport,
    ExprCompatible,
    FuncCall,
    Unspecified,
    UnspecifiedType
)

if TYPE_CHECKING:

    class std_shapes:
        from ..__shapes__.std import bool as bool, bytes as bytes, str as str

else:

    std_shapes = DeferredImport("..__shapes__", attr="std", alias="std_shapes", package=__package__)


# function std::enc::base64_decode(data: std::str, named only alphabet: std::enc::Base64Alphabet = std::enc::Base64Alphabet.standard, named only padding: std::bool = true) -> std::bytes
def base64_decode(
    data: std_shapes.str | str | type[std_shapes.str],
    *,
    alphabet: base_shapes.Base64Alphabet | type[base_shapes.Base64Alphabet] | UnspecifiedType = Unspecified,
    padding: bool | std_shapes.bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
) -> type[std_shapes.bytes]:
    match data:
        case str():
            data = std_shapes.str(data)
    match padding:
        case bool():
            padding = std_shapes.bool(padding)
    __args__: list[ExprCompatible] = [data,]
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {"alphabet": alphabet, "padding": padding,}.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = std_shapes.bytes  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::enc::base64_decode",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )


# function std::enc::base64_encode(data: std::bytes, named only alphabet: std::enc::Base64Alphabet = std::enc::Base64Alphabet.standard, named only padding: std::bool = true) -> std::str
def base64_encode(
    data: bytes | std_shapes.bytes | type[std_shapes.bytes],
    *,
    alphabet: base_shapes.Base64Alphabet | type[base_shapes.Base64Alphabet] | UnspecifiedType = Unspecified,
    padding: bool | std_shapes.bool | type[std_shapes.bool] | UnspecifiedType = Unspecified,
) -> type[std_shapes.str]:
    match data:
        case bytes():
            data = std_shapes.bytes(data)
    match padding:
        case bool():
            padding = std_shapes.bool(padding)
    __args__: list[ExprCompatible] = [data,]
    __kwargs__: dict[str, ExprCompatible] = {
        __k__: __v__
        for __k__, __v__ in {"alphabet": alphabet, "padding": padding,}.items()
        if not isinstance(__v__, UnspecifiedType)
    }
    __rtype__ = std_shapes.str  # type: ignore [valid-type, unused-ignore]
    return AnnotatedExpr(  # type: ignore [return-value]
        __rtype__,
        FuncCall(
            fname="std::enc::base64_encode",
            args=__args__,
            kwargs=__kwargs__,
            type_=__rtype__.__gel_reflection__.type_name,
        )
    )




from ..__shapes__.std import enc as base_shapes  # noqa: E402 F403


Base64Alphabet = base_shapes.Base64Alphabet


__all__ = (
    'Base64Alphabet',
    'base64_decode',
    'base64_encode',
)
