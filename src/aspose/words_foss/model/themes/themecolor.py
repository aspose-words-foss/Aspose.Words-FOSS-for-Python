# generated from process group themecolor
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ThemeColor(IntEnum):

    NONE = -1
    None_ = NONE
    DARK1 = 0
    Dark1 = DARK1
    LIGHT1 = 1
    Light1 = LIGHT1
    DARK2 = 2
    Dark2 = DARK2
    LIGHT2 = 3
    Light2 = LIGHT2
    ACCENT1 = 4
    Accent1 = ACCENT1
    ACCENT2 = 5
    Accent2 = ACCENT2
    ACCENT3 = 6
    Accent3 = ACCENT3
    ACCENT4 = 7
    Accent4 = ACCENT4
    ACCENT5 = 8
    Accent5 = ACCENT5
    ACCENT6 = 9
    Accent6 = ACCENT6
    HYPERLINK = 10
    Hyperlink = HYPERLINK
    FOLLOWED_HYPERLINK = 11
    FollowedHyperlink = FOLLOWED_HYPERLINK
    TEXT1 = 12
    Text1 = TEXT1
    TEXT2 = 13
    Text2 = TEXT2
    BACKGROUND1 = 14
    Background1 = BACKGROUND1
    BACKGROUND2 = 15
    Background2 = BACKGROUND2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ThemeColor.name = _api.names({'ACCENT1': 'Accent1', 'ACCENT2': 'Accent2', 'ACCENT3': 'Accent3', 'ACCENT4': 'Accent4', 'ACCENT5': 'Accent5', 'ACCENT6': 'Accent6', 'BACKGROUND1': 'Background1', 'BACKGROUND2': 'Background2', 'DARK1': 'Dark1', 'DARK2': 'Dark2', 'FOLLOWED_HYPERLINK': 'FollowedHyperlink', 'HYPERLINK': 'Hyperlink', 'LIGHT1': 'Light1', 'LIGHT2': 'Light2', 'NONE': 'None_', 'TEXT1': 'Text1', 'TEXT2': 'Text2'})
