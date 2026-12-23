from __future__ import annotations
from aspose.words_foss.rw.html.reader.htmllistitembase import HtmlListItemBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.reader.htmllistlevelid import HtmlListLevelId
    from aspose.words_foss.rw.html.reader.htmlmarkertype import HtmlMarkerType
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellist import HtmlModelList
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype import HtmlModelListLevelType
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    HtmlMarkerType = _lazy_import(globals(), 'HtmlMarkerType', 'aspose.words_foss.rw.html.reader.htmlmarkertype', 'HtmlMarkerType')
    HtmlModelListLevelType = _lazy_import(globals(), 'HtmlModelListLevelType', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype', 'HtmlModelListLevelType')


class HtmlBulletListItem(HtmlListItemBase):

    def __init__(self, listLevelId: HtmlListLevelId, markerType: HtmlMarkerType, builder: DocumentBuilder, formatter: DocumentFormatter, numberFormat: str, numberStyle: NumberStyle, fontName: str) -> None:
        super().__init__(listLevelId, markerType, numberFormat)

        self.__builder: DocumentBuilder = builder
        self.__formatter: DocumentFormatter = formatter

        self.set_list_level_type(HtmlModelListLevelType.Bullet)
        self.set_number_format(numberFormat)
        self.set_number_style(self.list_level_id.list_level_number, numberStyle)

        self.__font_name: str = fontName

    def post_modify_list(self, modelList: HtmlModelList) -> None:
        model_list_level = modelList.get_list_level(self.list_level_id.list_level_number)

        if self.marker_type == HtmlMarkerType.Aw or self.marker_type == HtmlMarkerType.Html:
            model_list_level.list_level.run_pr.set_symbol_fonts(self.__font_name)
        elif self.marker_type == HtmlMarkerType.PseudoElement:
            self.__formatter.switch_to_part(HtmlElementPart.Before, False)
            self.__formatter.to_font(model_list_level.list_level.font, self.__builder.current_paragraph.paragraph_style)
            self.__formatter.switch_to_part(HtmlElementPart.Element, False)

            font_family_declaration = self.__formatter.before_pseudo_element_declarations["font-family"]
            if font_family_declaration is None:
                # HTML uses the 'Times New Roman' font by default.
                model_list_level.list_level.run_pr.set_symbol_fonts("Times New Roman")
        else:
            # At the moment of writing, there were no other HTML bullet types. We should never get here.
            pass

        font_weight_declaration = self.__formatter.element_declarations[htmlconstants.ListLabelFontWeight]
        if font_weight_declaration is not None:
            is_bold = font_weight_declaration.value.equals(CssValue.bold())
            model_list_level.list_level.font.bold = is_bold
            model_list_level.list_level.font.bold_bi = is_bold