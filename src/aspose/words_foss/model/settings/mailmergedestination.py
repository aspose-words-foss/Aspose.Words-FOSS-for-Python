# generated from process group mailmergedestination
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MailMergeDestination(IntEnum):

    NEW_DOCUMENT = 0
    NewDocument = NEW_DOCUMENT
    PRINTER = 1
    Printer = PRINTER
    EMAIL = 2
    Email = EMAIL
    FAX = 4
    Fax = FAX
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


MailMergeDestination.name = _api.names({'DEFAULT': 'Default', 'EMAIL': 'Email', 'FAX': 'Fax', 'NEW_DOCUMENT': 'NewDocument', 'PRINTER': 'Printer'})
