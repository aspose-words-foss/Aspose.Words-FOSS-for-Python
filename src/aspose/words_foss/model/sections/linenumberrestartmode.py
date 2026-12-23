# generated from process group linenumberrestartmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class LineNumberRestartMode(IntEnum):

    RESTART_PAGE = 0
    RestartPage = RESTART_PAGE
    RESTART_SECTION = 1
    RestartSection = RESTART_SECTION
    CONTINUOUS = 2
    Continuous = CONTINUOUS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


LineNumberRestartMode.name = _api.names({'CONTINUOUS': 'Continuous', 'RESTART_PAGE': 'RestartPage', 'RESTART_SECTION': 'RestartSection'})
