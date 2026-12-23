from __future__ import annotations

from skiasharp.isknonvirtualreferencecounted import ISKNonVirtualReferenceCounted
from skiasharp.skobject import SKObject


class SKData(SKObject):
    """An immutable block of bytes in memory — a wrapper over skia.Data (SkiaSharp.SKData).

    In C#, SKData implements both SKObject and ISKNonVirtualReferenceCounted. Both
    interfaces are empty ABC markers without a single method (see guide), and
    ISKReferenceCounted already arrives through SKObject's inheritance chain.
    Inheriting ISKNonVirtualReferenceCounted the usual way is not possible here:
    together with the SKObject base, this gives the class two incompatible requirements on
    the order of the same ancestors, and Python refuses to build the MRO
    (`TypeError: Cannot create a consistent method resolution order`).

    Since the interface has no members that need to be inherited, it is enough
    to register SKData as its virtual subclass: `isinstance(data,
    ISKNonVirtualReferenceCounted)` is still true, but the interface itself does not
    take part in the class's linearization, and no conflict arises.

    A custom `__init__` is needed here: `SKObject` is an empty base without an overridden
    constructor, and attempting to pass `_native` through `super().__init__(_native=...)`
    eventually hits `object.__init__()`, which does not accept keyword
    arguments (`TypeError: object.__init__() takes exactly one
    argument`). So `_native` is stored directly in its own
    constructor, as in the package's other wrapper classes (for example, in
    SKDynamicMemoryWStream).
    """

    def __init__(self, *, _native=None):
        self._native = _native

    @staticmethod
    def create(stream) -> "SKData":
        """SKData.Create(System.IO.Stream): reads the whole stream into a new SKData.

        `stream` — any object with `.read()` that returns bytes (the counterpart of .NET Stream).
        """
        import skia

        raw = stream.read()
        native = skia.Data.MakeWithCopy(raw)
        return SKData(_native=native)

    def to_array(self) -> bytes:
        """SKData.ToArray(): a copy of the stored bytes."""
        native = self.native
        if native is None:
            raise ValueError("SKData is disposed")
        return native.bytes()


ISKNonVirtualReferenceCounted.register(SKData)
