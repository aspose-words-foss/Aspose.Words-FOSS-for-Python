from dotnet.exceptions import InvalidOperationException
from aspose.foundation.base.nullablebool import NullableBool


def as_nullable(value: bool) -> NullableBool:
    return NullableBool.True_ if value else NullableBool.False_


def get_value(value: NullableBool) -> bool:
    if has_value(value):
        return value == NullableBool.True_
    raise InvalidOperationException()


def get_value_or_default(value: NullableBool, defaultValue: bool) -> bool:
    return get_value(value) if has_value(value) else defaultValue


def has_value(value: NullableBool) -> bool:
    return value != NullableBool.NotDefined