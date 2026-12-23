# generated from process group protectiontype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ProtectionType(IntEnum):

    ALLOW_ONLY_COMMENTS = 1
    AllowOnlyComments = ALLOW_ONLY_COMMENTS
    ALLOW_ONLY_FORM_FIELDS = 2
    AllowOnlyFormFields = ALLOW_ONLY_FORM_FIELDS
    ALLOW_ONLY_REVISIONS = 0
    AllowOnlyRevisions = ALLOW_ONLY_REVISIONS
    READ_ONLY = 3
    ReadOnly = READ_ONLY
    NO_PROTECTION = -1
    NoProtection = NO_PROTECTION

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ProtectionType.name = _api.names({'ALLOW_ONLY_COMMENTS': 'AllowOnlyComments', 'ALLOW_ONLY_FORM_FIELDS': 'AllowOnlyFormFields', 'ALLOW_ONLY_REVISIONS': 'AllowOnlyRevisions', 'NO_PROTECTION': 'NoProtection', 'READ_ONLY': 'ReadOnly'})
