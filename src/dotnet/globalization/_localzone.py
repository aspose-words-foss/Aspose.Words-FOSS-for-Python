from __future__ import annotations
import time
from datetime import datetime, timedelta, timezone

from dotnet.globalization import _ticks
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _cs
else:
    _cs = _lazy_import(globals(), '_cs', 'dotnet.globalization', '_cs')

EPOCH_TICKS = _ticks.ticks(datetime(1970, 1, 1))


def whole_minutes(seconds):
    base = -time.timezone
    return (base + _cs.div(seconds - base, 60) * 60) * _ticks.PER_SECOND


def local_offset(ticks):
    try:
        return whole_minutes(_ticks.from_ticks(ticks).astimezone().utcoffset() // timedelta(seconds=1))
    except (OverflowError, ValueError):
        wall = (ticks - EPOCH_TICKS) // _ticks.PER_SECOND
        return whole_minutes(time.localtime(wall - time.localtime(wall).tm_gmtoff).tm_gmtoff)


def offset_from_utc(ticks):
    try:
        moment = _ticks.from_ticks(ticks).replace(tzinfo=timezone.utc)
        return whole_minutes(moment.astimezone().utcoffset() // timedelta(seconds=1))
    except (OverflowError, ValueError):
        return whole_minutes(time.localtime((ticks - EPOCH_TICKS) // _ticks.PER_SECOND).tm_gmtoff)


def now_ticks():
    return _ticks.ticks(datetime.now())


def utc_now_ticks():
    return _ticks.ticks(datetime.now(timezone.utc).replace(tzinfo=None))
