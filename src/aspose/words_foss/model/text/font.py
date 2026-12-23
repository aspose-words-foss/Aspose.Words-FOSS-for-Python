from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.text.font_partial_part_1 import Font_partial_part_1
from aspose.words_foss.model.text.font_partial_part_2 import Font_partial_part_2
from aspose.words_foss.model.text.font_partial_part_3 import Font_partial_part_3
from aspose.words_foss.model.text.font_partial_part_4 import Font_partial_part_4
from aspose.words_foss.model.text.font_partial_part_5 import Font_partial_part_5
from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss.model.drawing.core.ifillable import IFillable
from aspose.words_foss.model.formatting.ishadingattrsource import IShadingAttrSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from aspose.words_foss.model.drawing.fill import Fill
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.texturealignment import TextureAlignment
    from aspose.words_foss.model.themes.theme import Theme
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Fill = _lazy_import(globals(), 'Fill', 'aspose.words_foss.model.drawing.fill', 'Fill')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    TextureAlignment = _lazy_import(globals(), 'TextureAlignment', 'aspose.words_foss.model.drawing.texturealignment', 'TextureAlignment')

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.stylecollection import StyleCollection


class Font(Font_partial_part_1, Font_partial_part_2, Font_partial_part_3, Font_partial_part_4, Font_partial_part_5, IBorderAttrSource, IShadingAttrSource, IFillable):
    __small_caps_size_factor: float = 0.8
    __subscript_size_factor: float = 0.62
    __error_preset_textured: str = "Preset texture cannot be applied to Font."
    __error_texture_alignment: str = "TextureAlignment cannot be applied to Font."
    __error_patterned: str = "Pattern cannot be applied to Font."
    __invalid_action: str = "Object doesn't support this action."

    def __init__(self, parent: IRunAttrSource, doc: DocumentBase) -> None:
        self.__parent: IRunAttrSource = parent
        self.__doc: DocumentBase = doc
        self.__fill: Fill | None = None

    @property
    def all_caps(self) -> bool:
        return self.get_bool(fontattr.AllCaps)

    @all_caps.setter
    def all_caps(self, value: bool) -> None:
        self.set_bool(fontattr.AllCaps, value)

    @property
    def bidi(self) -> bool:
        return self.get_bool(fontattr.Bidi)

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.set_bool(fontattr.Bidi, value)

    @property
    def bold(self) -> bool:
        return self.get_bool(fontattr.Bold)

    @bold.setter
    def bold(self, value: bool) -> None:
        self.set_bool(fontattr.Bold, value)

    @property
    def bold_bi(self) -> bool:
        return self.get_bool(fontattr.BoldBi)

    @bold_bi.setter
    def bold_bi(self, value: bool) -> None:
        self.set_bool(fontattr.BoldBi, value)

    def clear_formatting(self) -> None:
        self.__parent.clear_run_attrs()

    @property
    def complex_script(self) -> bool:
        return self.get_bool(fontattr.ComplexScript)

    @complex_script.setter
    def complex_script(self, value: bool) -> None:
        self.set_bool(fontattr.ComplexScript, value)

    @property
    def double_strike_through(self) -> bool:
        return self.get_bool(fontattr.DoubleStrikeThrough)

    @double_strike_through.setter
    def double_strike_through(self, value: bool) -> None:
        self.set_bool(fontattr.DoubleStrikeThrough, value)

    @property
    def emboss(self) -> bool:
        return self.get_bool(fontattr.Emboss)

    @emboss.setter
    def emboss(self, value: bool) -> None:
        self.set_bool(fontattr.Emboss, value)

    @property
    def engrave(self) -> bool:
        return self.get_bool(fontattr.Engrave)

    @engrave.setter
    def engrave(self, value: bool) -> None:
        self.set_bool(fontattr.Engrave, value)

    def fetch_inherited_border_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_run_attr(key)

    def fetch_inherited_shading_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_run_attr(key)

    @property
    def fill(self) -> Fill:
        if self.__fill is None:
            self.__fill = Fill(self)
        return self.__fill

    @property
    def fillable_theme_provider(self) -> IThemeProvider:
        return self.theme

    @property
    def font_provider(self) -> DocumentFontProvider:
        return self.__doc.font_provider if self.__doc is not None else None

    def get_bool(self, key: int) -> bool:
        from aspose.words_foss.model.text import inlinehelper
        return inlinehelper.get_bool(self.__parent, key)

    def get_pattern_type(self) -> PatternType:
        raise InvalidOperationException(self.__error_patterned)

    def get_preset_texture(self) -> PresetTexture:
        raise InvalidOperationException(self.__error_preset_textured)

    @property
    def has_character_category_hint(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper
        return inlinehelper.has_character_category_hint(self.__parent)

    @property
    def hidden(self) -> bool:
        return self.get_bool(fontattr.Hidden)

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.set_bool(fontattr.Hidden, value)

    @property
    def italic(self) -> bool:
        return self.get_bool(fontattr.Italic)

    @italic.setter
    def italic(self, value: bool) -> None:
        self.set_bool(fontattr.Italic, value)

    @property
    def italic_bi(self) -> bool:
        return self.get_bool(fontattr.ItalicBi)

    @italic_bi.setter
    def italic_bi(self, value: bool) -> None:
        self.set_bool(fontattr.ItalicBi, value)

    @overload
    @staticmethod
    def make_font() -> Font: ...
    @overload
    @staticmethod
    def make_font(parent: IRunAttrSource, /) -> Font: ...
    @overload
    @staticmethod
    def make_font(parent: IRunAttrSource, doc: DocumentBase, /) -> Font: ...
    @staticmethod
    def make_font(parent: IRunAttrSource = ..., doc: DocumentBase = ..., /) -> Font:
        if parent is ...:
            parent = RunPr()
            doc = None
        if doc is ...:
            doc = None
        if parent is None:
            raise ArgumentNullException("parent")
        return Font(parent, doc)

    @property
    def no_proofing(self) -> bool:
        return self.get_bool(fontattr.NoProofing)

    @no_proofing.setter
    def no_proofing(self, value: bool) -> None:
        self.set_bool(fontattr.NoProofing, value)

    @property
    def outline(self) -> bool:
        return self.get_bool(fontattr.Outline)

    @outline.setter
    def outline(self, value: bool) -> None:
        self.set_bool(fontattr.Outline, value)

    @property
    def parent(self) -> IRunAttrSource:
        return self.__parent

    def patterned(self, patternType: PatternType) -> None:
        raise InvalidOperationException(self.__error_patterned)

    def preset_textured(self, presetTexture: PresetTexture) -> None:
        raise InvalidOperationException(self.__error_preset_textured)

    def set_bool(self, key: int, value: bool) -> None:
        self.__parent.set_run_attr(key, AttrBoolEx.from_bool(value))

    def set_border_attr(self, key: int, value: object) -> None:
        self.__parent.set_run_attr(key, value)

    @property
    def shadow(self) -> bool:
        return self.get_bool(fontattr.Shadow)

    @shadow.setter
    def shadow(self, value: bool) -> None:
        self.set_bool(fontattr.Shadow, value)

    @property
    def small_caps(self) -> bool:
        return self.get_bool(fontattr.SmallCaps)

    @small_caps.setter
    def small_caps(self, value: bool) -> None:
        self.set_bool(fontattr.SmallCaps, value)

    @property
    def snap_to_grid(self) -> bool:
        return self.get_bool(fontattr.SnapToGrid)

    @snap_to_grid.setter
    def snap_to_grid(self, value: bool) -> None:
        self.set_bool(fontattr.SnapToGrid, value)

    @property
    def strike_through(self) -> bool:
        return self.get_bool(fontattr.StrikeThrough)

    @strike_through.setter
    def strike_through(self, value: bool) -> None:
        self.set_bool(fontattr.StrikeThrough, value)

    @property
    def styles(self) -> "StyleCollection":
        return self.__doc.styles if self.__doc is not None else None

    @property
    def texture_alignment(self) -> TextureAlignment:
        return TextureAlignment.None_

    @texture_alignment.setter
    def texture_alignment(self, value: TextureAlignment) -> None:
        raise InvalidOperationException(self.__error_texture_alignment)

    @property
    def theme(self) -> Theme:
        return self.__doc.get_theme_internal() if self.__doc is not None else None