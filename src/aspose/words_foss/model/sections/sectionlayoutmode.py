# generated from process group sectionlayoutmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SectionLayoutMode(IntEnum):

    DEFAULT = 0
    Default = DEFAULT
    GRID = 1
    Grid = GRID
    LINE_GRID = 2
    LineGrid = LINE_GRID
    SNAP_TO_CHARS = 3
    SnapToChars = SNAP_TO_CHARS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SectionLayoutMode.name = _api.names({'DEFAULT': 'Default', 'GRID': 'Grid', 'LINE_GRID': 'LineGrid', 'SNAP_TO_CHARS': 'SnapToChars'})
