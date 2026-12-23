# generated from process group relativeverticalsize
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class RelativeVerticalSize(IntEnum):

    MARGIN = 0
    Margin = MARGIN
    PAGE = 1
    Page = PAGE
    TOP_MARGIN = 2
    TopMargin = TOP_MARGIN
    BOTTOM_MARGIN = 3
    BottomMargin = BOTTOM_MARGIN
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


RelativeVerticalSize.name = _api.names({'BOTTOM_MARGIN': 'BottomMargin', 'DEFAULT': 'Default', 'INNER_MARGIN': 'InnerMargin', 'MARGIN': 'Margin', 'OUTER_MARGIN': 'OuterMargin', 'PAGE': 'Page', 'TOP_MARGIN': 'TopMargin'})
