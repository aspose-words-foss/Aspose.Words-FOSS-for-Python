from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_non_negative_integer
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    ElementDef = _lazy_import(globals(), 'ElementDef', 'aspose.words_foss.rw.html.css.elements.elementdef', 'ElementDef')
    parse_non_negative_integer = _lazy_import(globals(), 'parse_non_negative_integer', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_non_negative_integer')


class HtmlCellElementDef(HtmlElementDef):
    __gray_color: CssValue = CssValue.gray()
    __default_style: CssDeclarationCollection = CssDeclarationCollection(
        CssSpecifiedDeclaration("display", CssValue.table_cell()),
        # WORDSNET-14473: modern browsers do not apply the HTML 5 gray table cell
        # styles, so they are not set here.
        CssSpecifiedDeclaration("padding-top", CssValue.one_px()),
        CssSpecifiedDeclaration("padding-right", CssValue.one_px()),
        CssSpecifiedDeclaration("padding-bottom", CssValue.one_px()),
        CssSpecifiedDeclaration("padding-left", CssValue.one_px()),
        CssSpecifiedDeclaration("vertical-align", CssValue.inherit()),
    )

    def __init__(self, documentMode: CssDocumentMode) -> None:
        super().__init__()
        self.__document_mode: CssDocumentMode = documentMode

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(HtmlCellElementDef.__default_style)

        if element.get_attribute_value("hidden") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("visibility", CssValue.collapse()))

        if element.element_name == "th":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-weight", CssValue.bold()))

        # Presentational hints.

        # The "background" attribute is not supported.
        self.process_parent_table_attributes(element, cssDeclarations)
        self.process_cell_attributes(element, cssDeclarations)

    def can_be_hidden(self) -> bool:
        return False

    @staticmethod
    def get_parent_table_element(element: IElementProvider) -> IElementProvider:
        parent = element.get_parent_element()
        if (parent is not None) and (parent.element_name == "tr"):
            parent = parent.get_parent_element()
            if (parent is not None) and ((parent.element_name == "thead") or (parent.element_name == "tbody") or (parent.element_name == "tfoot")):
                parent = parent.get_parent_element()

        return parent if ((parent is not None) and (parent.element_name == "table")) else None

    def process_cell_attributes(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        ElementDef.translate_v_align_attribute_to_css(element, cssDeclarations)
        ElementDef.translate_bg_color_attribute_to_css(element, cssDeclarations)
        HtmlElementDef.translate_align_attribute_to_css(element, cssDeclarations, True)
        HtmlElementDef.translate_height_attribute_to_css(element, cssDeclarations)

        # "width" attribute
        width_value = CssValue.parse_legacy_dimension(element.get_attribute_value("width"))
        if width_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("width", width_value))

        # "nowrap" attribute
        if element.get_attribute_value("nowrap") is not None:
            if (self.__document_mode == CssDocumentMode.Quirks) and (width_value is not None) and (width_value.value_type == CssValueType.Length):
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("white-space", CssValue.normal()))
            else:
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("white-space", CssValue.nowrap()))

    @staticmethod
    def process_parent_table_attributes(element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        parent_table = HtmlCellElementDef.get_parent_table_element(element)
        if parent_table is None:
            return

        # "border" attribute
        border_value = parent_table.get_attribute_value("border")
        if (border_value is not None) and (parse_non_negative_integer(border_value) != 0):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", CssValue.one_px()))

            # WORDSNET-14473 Table with "border" attribute has gray border color by default.
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", HtmlCellElementDef.__gray_color))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", HtmlCellElementDef.__gray_color))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", HtmlCellElementDef.__gray_color))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", HtmlCellElementDef.__gray_color))

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.inset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.inset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.inset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.inset()))

        # "rules" attribute
        rules_value = parent_table.get_attribute_value("rules", "").lower()
        if rules_value in ("none", "groups", "rows"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", CssValue.one_px()))

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.none()))
        elif rules_value == "cols":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", CssValue.one_px()))

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.solid()))
        elif rules_value == "all":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", CssValue.one_px()))

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.solid()))
        # Other 'rules' attribute values are ignored.

        # "bordercolor" attribute
        bordercolor_value = CssValue.parse_legacy_color(parent_table.get_attribute_value("bordercolor"))

        if rules_value in ("none", "groups", "rows", "cols", "all"):
            if bordercolor_value is None:
                bordercolor_value = CssValue.black()

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", bordercolor_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", bordercolor_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", bordercolor_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", bordercolor_value))
        elif bordercolor_value is not None:
            # WORDSNET-27791 Although the CSS standard doesn't state this, tests show that table cells inherit
            # 'border-xxx-color' properties from their parent elements in Google Chrome.
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", CssValue.inherit()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", CssValue.inherit()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", CssValue.inherit()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", CssValue.inherit()))

        # "cellpadding" attribute
        cellpadding_value = CssValue.parse_legacy_pixel_length(parent_table.get_attribute_value("cellpadding"))
        if cellpadding_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-top", cellpadding_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-right", cellpadding_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-bottom", cellpadding_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-left", cellpadding_value))

        # "nowrap" attribute
        if element.get_attribute_value("nowrap") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("white-space", CssValue.nowrap()))