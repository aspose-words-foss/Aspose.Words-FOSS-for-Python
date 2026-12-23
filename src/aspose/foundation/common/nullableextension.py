import decimal
from typing import overload

from aspose.foundation.common.nullablebyte import NullableByte
from aspose.foundation.common.nullablechar import NullableChar
from aspose.foundation.common.nullabledecimal import NullableDecimal
from aspose.foundation.common.nullabledouble import NullableDouble
from aspose.foundation.common.nullableint16 import NullableInt16
from aspose.foundation.common.nullableint32 import NullableInt32
from aspose.foundation.common.nullableint64 import NullableInt64
from aspose.foundation.common.nullablesbyte import NullableSByte
from aspose.foundation.common.nullablesingle import NullableSingle
from aspose.foundation.common.nullableuint16 import NullableUInt16
from aspose.foundation.common.nullableuint32 import NullableUInt32
from aspose.foundation.common.nullableuint64 import NullableUInt64


@overload
def as_nullable(value: int, /) -> NullableByte: ...
@overload
def as_nullable(value: float, /) -> NullableSingle: ...
@overload
def as_nullable(value: str, /) -> NullableChar: ...
def as_nullable(value: int | float | str, /) -> NullableByte | NullableSByte | NullableInt16 | NullableUInt16 | NullableInt32 | NullableUInt32 | NullableInt64 | NullableUInt64 | NullableSingle | NullableDouble | NullableDecimal | NullableChar:
    # The C# overloads, told apart by Python type: str is char, decimal.Decimal
    # is decimal (a float would not be), and int and float take the overloads
    # the stubs above name.
    if isinstance(value, str):
        return NullableChar(value)
    if isinstance(value, decimal.Decimal):
        return NullableDecimal(value)
    if isinstance(value, float):
        return NullableSingle(value)
    if isinstance(value, int):
        return NullableByte(value)
    raise TypeError(f"as_nullable: no overload takes {type(value).__name__}")