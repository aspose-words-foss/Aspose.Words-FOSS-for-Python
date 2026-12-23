# generated from process group importformatmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ImportFormatMode(IntEnum):

    USE_DESTINATION_STYLES = 0
    UseDestinationStyles = USE_DESTINATION_STYLES
    KEEP_SOURCE_FORMATTING = 1
    KeepSourceFormatting = KEEP_SOURCE_FORMATTING
    KEEP_DIFFERENT_STYLES = 2
    KeepDifferentStyles = KEEP_DIFFERENT_STYLES

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ImportFormatMode.name = _api.names({'KEEP_DIFFERENT_STYLES': 'KeepDifferentStyles', 'KEEP_SOURCE_FORMATTING': 'KeepSourceFormatting', 'USE_DESTINATION_STYLES': 'UseDestinationStyles'})
