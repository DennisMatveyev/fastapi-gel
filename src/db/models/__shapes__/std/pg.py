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

from gel.models.pydantic import ExprCompatible, ParametricTypeName, SchemaPath

from .. import std as std_shapes

if TYPE_CHECKING:

    from typing import ClassVar



class __date_meta__(std_shapes.__anydiscrete_meta__):
    pass
if TYPE_CHECKING:
    class date(std_shapes.anydiscrete, metaclass=__date_meta__):
        class __gel_reflection__(std_shapes.anydiscrete.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'date')
            type_name = SchemaPath.from_segments('std', 'pg', 'date')

if not TYPE_CHECKING:
    class date(std_shapes.anydiscrete):
        __gel_type_class__: ClassVar[type] = __date_meta__

        class __gel_reflection__(std_shapes.anydiscrete.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'date')
            type_name = SchemaPath.from_segments('std', 'pg', 'date')




class __interval_meta__(std_shapes.__anycontiguous_meta__):
    pass
if TYPE_CHECKING:
    class interval(std_shapes.anycontiguous, metaclass=__interval_meta__):
        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'interval')
            type_name = SchemaPath.from_segments('std', 'pg', 'interval')

if not TYPE_CHECKING:
    class interval(std_shapes.anycontiguous):
        __gel_type_class__: ClassVar[type] = __interval_meta__

        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'interval')
            type_name = SchemaPath.from_segments('std', 'pg', 'interval')




class __json_meta__(std_shapes.__anyscalar_meta__):
    pass
if TYPE_CHECKING:
    class json(std_shapes.anyscalar, metaclass=__json_meta__):
        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'json')
            type_name = SchemaPath.from_segments('std', 'pg', 'json')

if not TYPE_CHECKING:
    class json(std_shapes.anyscalar):
        __gel_type_class__: ClassVar[type] = __json_meta__

        class __gel_reflection__(std_shapes.anyscalar.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'json')
            type_name = SchemaPath.from_segments('std', 'pg', 'json')




class __timestamp_meta__(std_shapes.__anycontiguous_meta__):
    pass
if TYPE_CHECKING:
    class timestamp(std_shapes.anycontiguous, metaclass=__timestamp_meta__):
        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'timestamp')
            type_name = SchemaPath.from_segments('std', 'pg', 'timestamp')

if not TYPE_CHECKING:
    class timestamp(std_shapes.anycontiguous):
        __gel_type_class__: ClassVar[type] = __timestamp_meta__

        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'timestamp')
            type_name = SchemaPath.from_segments('std', 'pg', 'timestamp')




class __timestamptz_meta__(std_shapes.__anycontiguous_meta__):
    pass
if TYPE_CHECKING:
    class timestamptz(
        std_shapes.anycontiguous,
        metaclass=__timestamptz_meta__
    ):
        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'timestamptz')
            type_name = SchemaPath.from_segments('std', 'pg', 'timestamptz')

if not TYPE_CHECKING:
    class timestamptz(std_shapes.anycontiguous):
        __gel_type_class__: ClassVar[type] = __timestamptz_meta__

        class __gel_reflection__(std_shapes.anycontiguous.__gel_reflection__):
            name = SchemaPath.from_segments('std', 'pg', 'timestamptz')
            type_name = SchemaPath.from_segments('std', 'pg', 'timestamptz')





__all__ = ()
