# generated from process group documentsecurity
from __future__ import annotations
from enum import IntFlag
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DocumentSecurity(IntFlag):

    NONE = 0
    None_ = NONE
    PASSWORD_PROTECTED = 1
    PasswordProtected = PASSWORD_PROTECTED
    READ_ONLY_RECOMMENDED = 2
    ReadOnlyRecommended = READ_ONLY_RECOMMENDED
    READ_ONLY_ENFORCED = 4
    ReadOnlyEnforced = READ_ONLY_ENFORCED
    READ_ONLY_EXCEPT_ANNOTATIONS = 8
    ReadOnlyExceptAnnotations = READ_ONLY_EXCEPT_ANNOTATIONS


DocumentSecurity.name = _api.names({'NONE': 'None_', 'PASSWORD_PROTECTED': 'PasswordProtected', 'READ_ONLY_ENFORCED': 'ReadOnlyEnforced', 'READ_ONLY_EXCEPT_ANNOTATIONS': 'ReadOnlyExceptAnnotations', 'READ_ONLY_RECOMMENDED': 'ReadOnlyRecommended'})
