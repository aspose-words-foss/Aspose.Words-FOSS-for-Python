# generated from process group footnotenumberingrule
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FootnoteNumberingRule(IntEnum):

    CONTINUOUS = 0
    Continuous = CONTINUOUS
    RESTART_SECTION = 1
    RestartSection = RESTART_SECTION
    RESTART_PAGE = 2
    RestartPage = RESTART_PAGE
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FootnoteNumberingRule.name = _api.names({'CONTINUOUS': 'Continuous', 'DEFAULT': 'Default', 'RESTART_PAGE': 'RestartPage', 'RESTART_SECTION': 'RestartSection'})
