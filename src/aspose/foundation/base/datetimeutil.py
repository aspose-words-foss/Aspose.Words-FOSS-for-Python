import datetime
from typing import overload

from dotnet.exceptions import ArgumentOutOfRangeException

__test_mode: bool = False
UnitTestingDateTime: datetime.datetime = datetime.datetime(2006, 1, 5, 19, 9, 1)
# DateTime ticks of 1601-01-01, the Win32 (FILETIME) epoch
__win_32_epoch: int = 0x701ce1722770000


def from_file_time_utc(fileTime: int, paramName: str) -> datetime.datetime:
    if fileTime < 0:
        raise ArgumentOutOfRangeException(paramName)

    num1 = fileTime + __win_32_epoch
    # new DateTime(num1, DateTimeKind.Utc): the ticks must be within DateTime's range
    if num1 < 0 or num1 > 3155378975999999999:
        raise ArgumentOutOfRangeException(
            "ticks",
            "Ticks must be between DateTime.MinValue.Ticks and DateTime.MaxValue.Ticks.",
        )
    # datetime keeps microseconds and a tick is 100 ns: the last digit of the ticks is dropped
    return datetime.datetime(1, 1, 1) + datetime.timedelta(microseconds=num1 // 10)


def get_now() -> datetime.datetime:
    if __test_mode:
        return UnitTestingDateTime

    return datetime.datetime.now()


@overload
def set_test_mode() -> None: ...
@overload
def set_test_mode(testMode: bool, /) -> None: ...
def set_test_mode(testMode: bool = ..., /) -> None:
    global __test_mode
    if testMode is ...:
        __test_mode = True
    else:
        __test_mode = testMode


def to_file_time_utc(value: datetime.datetime, paramName: str) -> int:
    # value.Ticks: 100 ns units since 0001-01-01; datetime keeps microseconds
    ticks = (value - datetime.datetime(1, 1, 1)) // datetime.timedelta(microseconds=1) * 10
    num1 = ticks - __win_32_epoch
    if num1 < 0:
        raise ArgumentOutOfRangeException(paramName)

    return num1


def to_local_time(dateTime: datetime.datetime) -> datetime.datetime:
    if __test_mode:
        return dateTime

    # a naive value has Kind Unspecified, which DateTime.ToLocalTime takes as UTC
    try:
        return dateTime.replace(tzinfo=datetime.timezone.utc).astimezone().replace(tzinfo=None)
    except (OverflowError, ValueError):
        raise ArgumentOutOfRangeException(
            None,
            "The UTC time represented when the offset is applied must be between year 0 and 10,000.",
        ) from None


def to_universal_time(dateTime: datetime.datetime) -> datetime.datetime:
    if __test_mode:
        return dateTime

    # a naive value has Kind Unspecified, which DateTime.ToUniversalTime takes as local time
    try:
        return dateTime.astimezone(datetime.timezone.utc).replace(tzinfo=None)
    except (OverflowError, ValueError):
        raise ArgumentOutOfRangeException(
            None,
            "The UTC time represented when the offset is applied must be between year 0 and 10,000.",
        ) from None