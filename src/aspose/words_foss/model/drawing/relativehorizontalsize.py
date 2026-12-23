# generated from process group relativehorizontalsize
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class RelativeHorizontalSize(IntEnum):

    MARGIN = 0
    Margin = MARGIN
    PAGE = 1
    Page = PAGE
    LEFT_MARGIN = 2
    LeftMargin = LEFT_MARGIN
    RIGHT_MARGIN = 3
    RightMargin = RIGHT_MARGIN
    INNER_MARGIN = 4
    InnerMargin = INNER_MARGIN
    OUTER_MARGIN = 5
    OuterMargin = OUTER_MARGIN
    DEFAULT = 1
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


RelativeHorizontalSize.name = _api.names({'DEFAULT': 'Default', 'INNER_MARGIN': 'InnerMargin', 'LEFT_MARGIN': 'LeftMargin', 'MARGIN': 'Margin', 'OUTER_MARGIN': 'OuterMargin', 'PAGE': 'Page', 'RIGHT_MARGIN': 'RightMargin'})
