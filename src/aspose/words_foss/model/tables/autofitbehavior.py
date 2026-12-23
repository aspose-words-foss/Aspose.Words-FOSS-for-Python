# generated from process group autofitbehavior
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AutoFitBehavior(IntEnum):

    AUTO_FIT_TO_CONTENTS = 0
    AutoFitToContents = AUTO_FIT_TO_CONTENTS
    AUTO_FIT_TO_WINDOW = 1
    AutoFitToWindow = AUTO_FIT_TO_WINDOW
    FIXED_COLUMN_WIDTHS = 2
    FixedColumnWidths = FIXED_COLUMN_WIDTHS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AutoFitBehavior.name = _api.names({'AUTO_FIT_TO_CONTENTS': 'AutoFitToContents', 'AUTO_FIT_TO_WINDOW': 'AutoFitToWindow', 'FIXED_COLUMN_WIDTHS': 'FixedColumnWidths'})
