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
from typing_extensions import Self

from gel.models.pydantic import (
    AnnotatedExpr,
    CastOp,
    ExprCompatible,
    ParametricTypeName,
    SchemaPath
)

from .. import std as std_shapes

if TYPE_CHECKING:

    from typing import ClassVar


class ElasticLanguage(std_shapes.anyenum):
    """
    Languages supported by ElasticSearch. Names are ISO 639-3 language
    identifiers or EdgeDB language identifers.
    """
    ara = 'ara'
    bul = 'bul'
    cat = 'cat'
    ces = 'ces'
    ckb = 'ckb'
    dan = 'dan'
    deu = 'deu'
    ell = 'ell'
    eng = 'eng'
    eus = 'eus'
    fas = 'fas'
    fin = 'fin'
    fra = 'fra'
    gle = 'gle'
    glg = 'glg'
    hin = 'hin'
    hun = 'hun'
    hye = 'hye'
    ind = 'ind'
    ita = 'ita'
    lav = 'lav'
    nld = 'nld'
    nor = 'nor'
    por = 'por'
    ron = 'ron'
    rus = 'rus'
    spa = 'spa'
    swe = 'swe'
    tha = 'tha'
    tur = 'tur'
    zho = 'zho'
    edb_Brazilian = 'edb_Brazilian'
    edb_ChineseJapaneseKorean = 'edb_ChineseJapaneseKorean'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'fts', 'ElasticLanguage')
        type_name = SchemaPath.from_segments('std', 'fts', 'ElasticLanguage')



class Language(std_shapes.anyenum):
    """
    Languages supported by PostgreSQL FTS, ElasticSearch and Apache
    Lucene. Names are ISO 639-3 language identifiers.
    """
    ara = 'ara'
    hye = 'hye'
    eus = 'eus'
    cat = 'cat'
    dan = 'dan'
    nld = 'nld'
    eng = 'eng'
    fin = 'fin'
    fra = 'fra'
    deu = 'deu'
    ell = 'ell'
    hin = 'hin'
    hun = 'hun'
    ind = 'ind'
    gle = 'gle'
    ita = 'ita'
    nor = 'nor'
    por = 'por'
    ron = 'ron'
    rus = 'rus'
    spa = 'spa'
    swe = 'swe'
    tur = 'tur'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'fts', 'Language')
        type_name = SchemaPath.from_segments('std', 'fts', 'Language')



class LuceneLanguage(std_shapes.anyenum):
    """
    Languages supported by Apache Lucene. Names are ISO 639-3 language
    identifiers or EdgeDB language identifers.
    """
    ara = 'ara'
    ben = 'ben'
    bul = 'bul'
    cat = 'cat'
    ces = 'ces'
    ckb = 'ckb'
    dan = 'dan'
    deu = 'deu'
    ell = 'ell'
    eng = 'eng'
    est = 'est'
    eus = 'eus'
    fas = 'fas'
    fin = 'fin'
    fra = 'fra'
    gle = 'gle'
    glg = 'glg'
    hin = 'hin'
    hun = 'hun'
    hye = 'hye'
    ind = 'ind'
    ita = 'ita'
    lav = 'lav'
    lit = 'lit'
    nld = 'nld'
    nor = 'nor'
    por = 'por'
    ron = 'ron'
    rus = 'rus'
    spa = 'spa'
    srp = 'srp'
    swe = 'swe'
    tha = 'tha'
    tur = 'tur'
    edb_Brazilian = 'edb_Brazilian'
    edb_ChineseJapaneseKorean = 'edb_ChineseJapaneseKorean'
    edb_Indian = 'edb_Indian'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'fts', 'LuceneLanguage')
        type_name = SchemaPath.from_segments('std', 'fts', 'LuceneLanguage')



class PGLanguage(std_shapes.anyenum):
    """
    Languages supported by PostgreSQL FTS. Names are ISO 639-3 language
    identifiers or Postgres regconfig names prefixed with `xxx_`.
    """
    xxx_simple = 'xxx_simple'
    ara = 'ara'
    hye = 'hye'
    eus = 'eus'
    cat = 'cat'
    dan = 'dan'
    nld = 'nld'
    eng = 'eng'
    fin = 'fin'
    fra = 'fra'
    deu = 'deu'
    ell = 'ell'
    hin = 'hin'
    hun = 'hun'
    ind = 'ind'
    gle = 'gle'
    ita = 'ita'
    lit = 'lit'
    npi = 'npi'
    nor = 'nor'
    por = 'por'
    ron = 'ron'
    rus = 'rus'
    srp = 'srp'
    spa = 'spa'
    swe = 'swe'
    tam = 'tam'
    tur = 'tur'
    yid = 'yid'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'fts', 'PGLanguage')
        type_name = SchemaPath.from_segments('std', 'fts', 'PGLanguage')



class Weight(std_shapes.anyenum):
    """
    Weight category. Weight values for each category can be provided in
    std::fts::search.
    """
    A = 'A'
    B = 'B'
    C = 'C'
    D = 'D'

    class __gel_reflection__(std_shapes.anyenum.__gel_reflection__):
        name = SchemaPath.from_segments('std', 'fts', 'Weight')
        type_name = SchemaPath.from_segments('std', 'fts', 'Weight')




class __document_meta__(std_shapes.__anytype_meta__):
    pass
if TYPE_CHECKING:
    class document(std_shapes.anytype, metaclass=__document_meta__):
        class __gel_reflection__:
            name = SchemaPath.from_segments('std', 'fts', 'document')
            type_name = SchemaPath.from_segments('std', 'fts', 'document')

if not TYPE_CHECKING:
    class document(std_shapes.anytype):
        __gel_type_class__: ClassVar[type] = __document_meta__

        class __gel_reflection__:
            name = SchemaPath.from_segments('std', 'fts', 'document')
            type_name = SchemaPath.from_segments('std', 'fts', 'document')





__all__ = ()
