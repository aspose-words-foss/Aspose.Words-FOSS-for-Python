from __future__ import annotations

from skiasharp.skobject import SKObject


class SKWStream(SKObject):
    """Python stand-in for SkiaSharp.SKWStream.

    In the C# library this is an abstract base for types that write into a
    native Skia stream. It adds no members of its own beyond what SKObject
    provides; nothing in ctx.uses touches SKWStream directly. It exists only
    so that a concrete writer such as SKDynamicMemoryWStream has the right
    class to derive from, keeping isinstance checks the project makes valid.
    """
