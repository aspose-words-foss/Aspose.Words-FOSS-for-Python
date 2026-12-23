from __future__ import annotations
from typing import cast

from aspose.foundation.base.language import Language
from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase_partial_part_1 import NrxRunPrWriterBase_partial_part_1
from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase_partial_part_2 import NrxRunPrWriterBase_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.text.fareastlayout import FarEastLayout
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.nrx.nrxrunenum import combine_brackets_to_xml
    from aspose.words_foss.model.nrx.nrxrunenum import theme_font_to_xml
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    combine_brackets_to_xml = _lazy_import(globals(), 'combine_brackets_to_xml', 'aspose.words_foss.model.nrx.nrxrunenum', 'combine_brackets_to_xml')
    theme_font_to_xml = _lazy_import(globals(), 'theme_font_to_xml', 'aspose.words_foss.model.nrx.nrxrunenum', 'theme_font_to_xml')


class NrxRunPrWriterBase(NrxRunPrWriterBase_partial_part_1, NrxRunPrWriterBase_partial_part_2):
    @staticmethod
    def bool_ex_to_bool(value: object, attrSource: IRunAttrSource, key: int) -> object:
        return cast(AttrBoolEx, value).resolve_fetch_inherited_run_attr_with_null(attrSource, key)

    @staticmethod
    def get_font_name_or_null(fontName: ComplexFontName) -> str:
        if (fontName is not None) and not fontName.is_theme_font:
            return fontName.name
        return None

    @staticmethod
    def get_lang(locale: int, isDocx: bool) -> str:
        if isDocx and (Language.LanguageNotSet == Language(locale)):
            return "x-none"
        return localeconverter.locale_to_docx_tag(locale) if isDocx else localeconverter.locale_to_wml_tag(locale)

    @staticmethod
    def get_theme_name_or_null(fontName: ComplexFontName) -> str:
        if (fontName is not None) and fontName.is_theme_font:
            return theme_font_to_xml(fontName.theme_font_core)
        return None

    @staticmethod
    def write_far_east_layout(builder: NrxXmlBuilder, feLayout: FarEastLayout, isDocx: bool) -> None:
        builder.write_element_with_attributes(
            "w:eastAsianLayout" if isDocx else "w:asianLayout",
            "w:id", feLayout.far_east_layout_id,
            "w:vert", feLayout.vertical,
            "w:vertCompress" if isDocx else "w:vert-compress", feLayout.vertical_compress,
            "w:combine", feLayout.combine,
            "w:combineBrackets" if isDocx else "w:combine-brackets", combine_brackets_to_xml(feLayout.combine_brackets),
        )