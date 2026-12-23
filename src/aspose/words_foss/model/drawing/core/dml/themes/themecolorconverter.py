from __future__ import annotations
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def from_string(color: str) -> ThemeColor:
    if not stringutil.has_chars(color):
        return ThemeColor.None_
    if color == "accent1":
        return ThemeColor.Accent1
    if color == "accent2":
        return ThemeColor.Accent2
    if color == "accent3":
        return ThemeColor.Accent3
    if color == "accent4":
        return ThemeColor.Accent4
    if color == "accent5":
        return ThemeColor.Accent5
    if color == "accent6":
        return ThemeColor.Accent6
    if color == "dk1":
        return ThemeColor.Dark1
    if color == "dk2":
        return ThemeColor.Dark2
    if color in ("folHlink", "followedHyperlink"):
        return ThemeColor.FollowedHyperlink
    if color in ("hlink", "hyperlink"):
        return ThemeColor.Hyperlink
    if color in ("lt1", "light1"):
        return ThemeColor.Light1
    if color in ("lt2", "light2"):
        return ThemeColor.Light2
    if color in ("tx1", "text1"):
        return ThemeColor.Text1
    if color in ("text2", "tx2"):
        return ThemeColor.Text2
    if color in ("bg1", "background1"):
        return ThemeColor.Background1
    if color in ("bg2", "background2"):
        return ThemeColor.Background2
    return ThemeColor.Dark1


def theme_reference_to_string(color: ThemeColor) -> str:
    if color == ThemeColor.Accent1:
        return "accent1"
    if color == ThemeColor.Accent2:
        return "accent2"
    if color == ThemeColor.Accent3:
        return "accent3"
    if color == ThemeColor.Accent4:
        return "accent4"
    if color == ThemeColor.Accent5:
        return "accent5"
    if color == ThemeColor.Accent6:
        return "accent6"
    if color == ThemeColor.Background1:
        return "background1"
    if color == ThemeColor.Background2:
        return "background2"
    if color == ThemeColor.Dark1:
        return "dark1"
    if color == ThemeColor.Dark2:
        return "dark2"
    if color == ThemeColor.FollowedHyperlink:
        return "followedHyperlink"
    if color == ThemeColor.Hyperlink:
        return "hyperlink"
    if color == ThemeColor.Light1:
        return "light1"
    if color == ThemeColor.Light2:
        return "light2"
    if color == ThemeColor.Text1:
        return "text1"
    if color == ThemeColor.Text2:
        return "text2"
    raise ArgumentOutOfRangeException("color")


def to_string(color: ThemeColor) -> str:
    if color == ThemeColor.Accent1:
        return "accent1"
    if color == ThemeColor.Accent2:
        return "accent2"
    if color == ThemeColor.Accent3:
        return "accent3"
    if color == ThemeColor.Accent4:
        return "accent4"
    if color == ThemeColor.Accent5:
        return "accent5"
    if color == ThemeColor.Accent6:
        return "accent6"
    if color == ThemeColor.Dark1:
        return "dk1"
    if color == ThemeColor.Dark2:
        return "dk2"
    if color == ThemeColor.FollowedHyperlink:
        return "folHlink"
    if color == ThemeColor.Hyperlink:
        return "hlink"
    if color == ThemeColor.Light1:
        return "lt1"
    if color == ThemeColor.Light2:
        return "lt2"
    if color == ThemeColor.Text1:
        return "tx1"
    if color == ThemeColor.Text2:
        return "tx2"
    if color == ThemeColor.Background1:
        return "bg1"
    if color == ThemeColor.Background2:
        return "bg2"
    if color == ThemeColor.None_:
        return ""
    raise ArgumentOutOfRangeException("color")