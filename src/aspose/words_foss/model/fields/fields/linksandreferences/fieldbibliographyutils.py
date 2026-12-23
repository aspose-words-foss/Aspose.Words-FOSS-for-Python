from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.common import nullableextension
    from aspose.foundation.common import systempal
    from aspose.foundation.common.nullableint32 import NullableInt32
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    nullableextension = _lazy_import(globals(), 'nullableextension', 'aspose.foundation.common', 'nullableextension')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    NullableInt32 = _lazy_import(globals(), 'NullableInt32', 'aspose.foundation.common.nullableint32', 'NullableInt32')


def get_current_culture_lcid() -> int:
    return systempal.get_current_culture().LCID


def get_effective_lcid(value: str) -> int:
    lcid = try_parse_lcid(value)
    if lcid.has_value:
        return lcid.value

    culture = systempal.try_get_culture(value)
    if culture is not None:
        return culture.LCID

    return get_current_culture_lcid()


def try_parse_lcid(value: str) -> NullableInt32:
    if not value:
        return NullableInt32.Null

    result = formatterpal.parse_nullable_int(value)
    if not result.has_value:
        return NullableInt32.Null

    if result.value < 0:
        return NullableInt32.Null

    # same as unchecked((ushort)result.Value)
    lcid = result.value % 65536
    if lcid == 0:
        return NullableInt32.Null

    return nullableextension.as_nullable(lcid)