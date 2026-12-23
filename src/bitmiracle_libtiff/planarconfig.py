from __future__ import annotations

from enum import IntEnum


class PlanarConfig(IntEnum):
    """Storage organization of the pixel data (TIFF tag PLANARCONFIG)."""

    CONTIG = 1
    SEPARATE = 2
