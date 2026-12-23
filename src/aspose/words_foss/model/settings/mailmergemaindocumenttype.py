# generated from process group mailmergemaindocumenttype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MailMergeMainDocumentType(IntEnum):

    NOT_A_MERGE_DOCUMENT = 0
    NotAMergeDocument = NOT_A_MERGE_DOCUMENT
    FORM_LETTERS = 1
    FormLetters = FORM_LETTERS
    MAILING_LABELS = 2
    MailingLabels = MAILING_LABELS
    ENVELOPES = 4
    Envelopes = ENVELOPES
    CATALOG = 8
    Catalog = CATALOG
    EMAIL = 16
    Email = EMAIL
    FAX = 32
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


MailMergeMainDocumentType.name = _api.names({'CATALOG': 'Catalog', 'DEFAULT': 'Default', 'EMAIL': 'Email', 'ENVELOPES': 'Envelopes', 'FAX': 'Fax', 'FORM_LETTERS': 'FormLetters', 'MAILING_LABELS': 'MailingLabels', 'NOT_A_MERGE_DOCUMENT': 'NotAMergeDocument'})
