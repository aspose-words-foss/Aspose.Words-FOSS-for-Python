# generated from process group resourceloadingaction
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ResourceLoadingAction(IntEnum):

    DEFAULT = 0
    Default = DEFAULT
    SKIP = 1
    Skip = SKIP
    USER_PROVIDED = 2
    UserProvided = USER_PROVIDED

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ResourceLoadingAction.name = _api.names({'DEFAULT': 'Default', 'SKIP': 'Skip', 'USER_PROVIDED': 'UserProvided'})
