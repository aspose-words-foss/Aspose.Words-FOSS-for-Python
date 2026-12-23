from __future__ import annotations

import abc


class ISKSkipObjectRegistration(abc.ABC):
    """Marker interface from SkiaSharp: opts a native wrapper out of the
    reference-counted object registry Skia keeps for leak tracking. That
    registry has no counterpart in Python -- the garbage collector already
    owns the lifetime of every object here -- so this base carries no
    members. It exists solely so that a class of this package which
    implements ``SkiaSharp.ISKSkipObjectRegistration`` in C# can still be
    recognised by an ``isinstance`` check in Python.
    """

    __slots__ = ()
