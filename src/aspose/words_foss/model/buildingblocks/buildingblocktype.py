# generated from process group buildingblocktype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class BuildingBlockType(IntEnum):

    NONE = 0
    None_ = NONE
    AUTOMATICALLY_REPLACE_NAME_WITH_CONTENT = 1
    AutomaticallyReplaceNameWithContent = AUTOMATICALLY_REPLACE_NAME_WITH_CONTENT
    STRUCTURED_DOCUMENT_TAG_PLACEHOLDER_TEXT = 2
    StructuredDocumentTagPlaceholderText = STRUCTURED_DOCUMENT_TAG_PLACEHOLDER_TEXT
    FORM_FIELD_HELP_TEXT = 3
    FormFieldHelpText = FORM_FIELD_HELP_TEXT
    NORMAL = 4
    Normal = NORMAL
    AUTO_CORRECT = 5
    AutoCorrect = AUTO_CORRECT
    AUTO_TEXT = 6
    AutoText = AUTO_TEXT
    ALL = 7
    All = ALL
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


BuildingBlockType.name = _api.names({'ALL': 'All', 'AUTO_CORRECT': 'AutoCorrect', 'AUTO_TEXT': 'AutoText', 'AUTOMATICALLY_REPLACE_NAME_WITH_CONTENT': 'AutomaticallyReplaceNameWithContent', 'DEFAULT': 'Default', 'FORM_FIELD_HELP_TEXT': 'FormFieldHelpText', 'NONE': 'None_', 'NORMAL': 'Normal', 'STRUCTURED_DOCUMENT_TAG_PLACEHOLDER_TEXT': 'StructuredDocumentTagPlaceholderText'})
