# generated from process group buildingblockbehavior
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class BuildingBlockBehavior(IntEnum):

    CONTENT = 0
    Content = CONTENT
    PARAGRAPH = 1
    Paragraph = PARAGRAPH
    PAGE = 2
    Page = PAGE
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


BuildingBlockBehavior.name = _api.names({'CONTENT': 'Content', 'DEFAULT': 'Default', 'PAGE': 'Page', 'PARAGRAPH': 'Paragraph'})
