# generated from process group mailmergecheckerrors
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MailMergeCheckErrors(IntEnum):

    SIMULATE = 1
    Simulate = SIMULATE
    PAUSE_ON_ERROR = 2
    PauseOnError = PAUSE_ON_ERROR
    COLLECT_ERRORS = 3
    CollectErrors = COLLECT_ERRORS
    DEFAULT = 2
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MailMergeCheckErrors.name = _api.names({'COLLECT_ERRORS': 'CollectErrors', 'DEFAULT': 'Default', 'PAUSE_ON_ERROR': 'PauseOnError', 'SIMULATE': 'Simulate'})
