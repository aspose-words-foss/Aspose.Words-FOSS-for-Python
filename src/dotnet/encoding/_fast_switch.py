"""The fast-path switch for modules that aspose.foundation imports."""
from __future__ import annotations

_flags = None


def enabled() -> bool:
    """``aspose.foundation._fast_paths.ENABLED``, bound on first use."""
    global _flags
    if _flags is None:
        from aspose.foundation import _fast_paths
        _flags = _fast_paths
    return _flags.ENABLED
