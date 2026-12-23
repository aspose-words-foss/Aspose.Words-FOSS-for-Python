from __future__ import annotations

import abc


class ISKReferenceCounted(abc.ABC):
    """Stand-in for SkiaSharp.ISKReferenceCounted.

    In SkiaSharp itself, this is the interface through which Skia reference-counts the
    native object (Ref/Unref). In Python, the native object's memory does not need to be
    counted manually — the garbage collector handles that, so the interface here
    is empty: it exists only for the type hierarchy (isinstance checks),
    as ctx.guide says.
    """
