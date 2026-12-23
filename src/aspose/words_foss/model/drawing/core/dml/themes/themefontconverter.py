from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def to_string(enumValue: ThemeFontCore) -> str:
    if enumValue == ThemeFontCore.None_:
        return "None"

    if enumValue == ThemeFontCore.MajorAscii:
        return "MajorAscii"
    if enumValue == ThemeFontCore.MajorBidi:
        return "MajorBidi"
    if enumValue == ThemeFontCore.MajorEastAsia:
        return "MajorEastAsia"
    if enumValue == ThemeFontCore.MajorHAnsi:
        return "MajorHAnsi"

    if enumValue == ThemeFontCore.MinorAscii:
        return "MinorAscii"
    if enumValue == ThemeFontCore.MinorBidi:
        return "MinorBidi"
    if enumValue == ThemeFontCore.MinorEastAsia:
        return "MinorEastAsia"
    if enumValue == ThemeFontCore.MinorHAnsi:
        return "MinorHAnsi"

    if enumValue == ThemeFontCore.GroupMask:
        return "GroupMask"
    if enumValue == ThemeFontCore.Major:
        return "Major"
    if enumValue == ThemeFontCore.Minor:
        return "Minor"

    if enumValue == ThemeFontCore.RegionMask:
        return "RegionMask"
    if enumValue == ThemeFontCore.Ascii:
        return "Ascii"
    if enumValue == ThemeFontCore.Bidi:
        return "Bidi"
    if enumValue == ThemeFontCore.EastAsia:
        return "EastAsia"
    if enumValue == ThemeFontCore.HAnsi:
        return "HAnsi"

    raise ArgumentOutOfRangeException(
        "Unknown ThemeFont value, please update ThemeFontHelper.ToString()."
    )