from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.themes.theme import Theme

__type_face_minor_ascii: str = "+mn-lt"
__type_face_minor_east_asia: str = "+mn-ea"
__type_face_minor_bidi: str = "+mn-cs"
__type_face_major_ascii: str = "+mj-lt"
__type_face_major_east_asia: str = "+mj-ea"
__type_face_major_bidi: str = "+mj-cs"
__default_type_face: str = "Calibri"


def get_type_face(typeFace: str, theme: Theme) -> str:
    if theme is None:
        # WORDSNET-19779 If theme is not specified, and latin typeface is "+mn-lt", MS Word uses "Calibri"
        # as default typeface.
        typeFace = __default_type_face if typeFace == __type_face_minor_ascii else typeFace
        return typeFace

    theme_provider: IThemeProvider = theme

    if typeFace == __type_face_minor_ascii:
        return theme_provider.get_font_name(ThemeFontCore.MinorAscii)
    if typeFace == __type_face_minor_east_asia:
        return theme_provider.get_font_name(ThemeFontCore.MinorEastAsia)
    if typeFace == __type_face_minor_bidi:
        return theme_provider.get_font_name(ThemeFontCore.MinorBidi)
    if typeFace == __type_face_major_ascii:
        return theme_provider.get_font_name(ThemeFontCore.MajorAscii)
    if typeFace == __type_face_major_east_asia:
        return theme_provider.get_font_name(ThemeFontCore.MajorEastAsia)
    if typeFace == __type_face_major_bidi:
        return theme_provider.get_font_name(ThemeFontCore.MajorBidi)
    return typeFace