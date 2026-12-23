from __future__ import annotations

import abc

from skiasharp.iskreferencecounted import ISKReferenceCounted


class ISKNonVirtualReferenceCounted(ISKReferenceCounted, abc.ABC):
    """Stand-in for SkiaSharp's ``ISKNonVirtualReferenceCounted``.

    In SkiaSharp this interface marks native-object wrappers whose Skia
    reference count is managed through non-virtual (sealed) ref/unref calls
    rather than through a vtable. Python has no reference counting for Skia
    objects to begin with -- the garbage collector releases the underlying
    ``skia-python`` object once nothing references it -- so this stays an
    empty abstract base, kept only so that a class the project instantiates
    through this interface (and the ``isinstance`` checks the ported code
    makes against it) still lines up with the SkiaSharp hierarchy.
    """
