# generated from process group sdtdatestorageformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SdtDateStorageFormat(IntEnum):

    DATE = 0
    Date = DATE
    DATE_TIME = 1
    DateTime = DATE_TIME
    TEXT = 2
    Text = TEXT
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


SdtDateStorageFormat.name = _api.names({'DATE': 'Date', 'DATE_TIME': 'DateTime', 'DEFAULT': 'Default', 'TEXT': 'Text'})
