# generated from process group forms2olecontroltype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class Forms2OleControlType(IntEnum):

    OPTION_BUTTON = 0
    OptionButton = OPTION_BUTTON
    LABEL = 1
    Label = LABEL
    TEXTBOX = 2
    Textbox = TEXTBOX
    CHECK_BOX = 3
    CheckBox = CHECK_BOX
    TOGGLE_BUTTON = 4
    ToggleButton = TOGGLE_BUTTON
    SPIN_BUTTON = 5
    SpinButton = SPIN_BUTTON
    COMBO_BOX = 6
    ComboBox = COMBO_BOX
    FRAME = 7
    Frame = FRAME
    MULTI_PAGE = 8
    MultiPage = MULTI_PAGE
    TAB_STRIP = 9
    TabStrip = TAB_STRIP
    COMMAND_BUTTON = 10
    CommandButton = COMMAND_BUTTON
    IMAGE = 11
    Image = IMAGE
    SCROLL_BAR = 12
    ScrollBar = SCROLL_BAR
    FORM = 13
    Form = FORM
    LIST_BOX = 14
    ListBox = LIST_BOX

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


Forms2OleControlType.name = _api.names({'CHECK_BOX': 'CheckBox', 'COMBO_BOX': 'ComboBox', 'COMMAND_BUTTON': 'CommandButton', 'FORM': 'Form', 'FRAME': 'Frame', 'IMAGE': 'Image', 'LABEL': 'Label', 'LIST_BOX': 'ListBox', 'MULTI_PAGE': 'MultiPage', 'OPTION_BUTTON': 'OptionButton', 'SCROLL_BAR': 'ScrollBar', 'SPIN_BUTTON': 'SpinButton', 'TAB_STRIP': 'TabStrip', 'TEXTBOX': 'Textbox', 'TOGGLE_BUTTON': 'ToggleButton'})
