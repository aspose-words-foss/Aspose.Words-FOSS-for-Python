# generated from process group sdttype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SdtType(IntEnum):

    NONE = 0
    None_ = NONE
    BIBLIOGRAPHY = 1
    Bibliography = BIBLIOGRAPHY
    CITATION = 2
    Citation = CITATION
    EQUATION = 3
    Equation = EQUATION
    DROP_DOWN_LIST = 4
    DropDownList = DROP_DOWN_LIST
    COMBO_BOX = 5
    ComboBox = COMBO_BOX
    DATE = 6
    Date = DATE
    BUILDING_BLOCK_GALLERY = 7
    BuildingBlockGallery = BUILDING_BLOCK_GALLERY
    DOC_PART_OBJ = 8
    DocPartObj = DOC_PART_OBJ
    GROUP = 9
    Group = GROUP
    PICTURE = 10
    Picture = PICTURE
    RICH_TEXT = 11
    RichText = RICH_TEXT
    PLAIN_TEXT = 12
    PlainText = PLAIN_TEXT
    CHECKBOX = 13
    Checkbox = CHECKBOX
    REPEATING_SECTION = 14
    RepeatingSection = REPEATING_SECTION
    REPEATING_SECTION_ITEM = 15
    RepeatingSectionItem = REPEATING_SECTION_ITEM
    ENTITY_PICKER = 16
    EntityPicker = ENTITY_PICKER

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SdtType.name = _api.names({'BIBLIOGRAPHY': 'Bibliography', 'BUILDING_BLOCK_GALLERY': 'BuildingBlockGallery', 'CHECKBOX': 'Checkbox', 'CITATION': 'Citation', 'COMBO_BOX': 'ComboBox', 'DATE': 'Date', 'DOC_PART_OBJ': 'DocPartObj', 'DROP_DOWN_LIST': 'DropDownList', 'ENTITY_PICKER': 'EntityPicker', 'EQUATION': 'Equation', 'GROUP': 'Group', 'NONE': 'None_', 'PICTURE': 'Picture', 'PLAIN_TEXT': 'PlainText', 'REPEATING_SECTION': 'RepeatingSection', 'REPEATING_SECTION_ITEM': 'RepeatingSectionItem', 'RICH_TEXT': 'RichText'})
