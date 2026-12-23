from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_non_negative_integer
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ElementDef = _lazy_import(globals(), 'ElementDef', 'aspose.words_foss.rw.html.css.elements.elementdef', 'ElementDef')
    parse_non_negative_integer = _lazy_import(globals(), 'parse_non_negative_integer', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_non_negative_integer')


class HtmlTableElementDef(HtmlElementDef):
    __default_style: CssDeclarationCollection

    def __init__(self, documentMode: CssDocumentMode) -> None:
        super().__init__()
        self.__document_mode: CssDocumentMode = documentMode

    @classmethod
    def _static_init(cls) -> None:
        cls.__default_style = CssDeclarationCollection(
            CssSpecifiedDeclaration("padding-top", CssValue.one_px()),
            CssSpecifiedDeclaration("padding-right", CssValue.one_px()),
            CssSpecifiedDeclaration("padding-bottom", CssValue.one_px()),
            CssSpecifiedDeclaration("padding-left", CssValue.one_px()),
            CssSpecifiedDeclaration("display", CssValue.table()),
            CssSpecifiedDeclaration("border-spacing", CssLengthValue(2.0, CssUnit.Px)),
            CssSpecifiedDeclaration("border-collapse", CssValue.separate()),
            CssSpecifiedDeclaration("border-top-color", CssValue.gray()),
            CssSpecifiedDeclaration("border-right-color", CssValue.gray()),
            CssSpecifiedDeclaration("border-bottom-color", CssValue.gray()),
            CssSpecifiedDeclaration("border-left-color", CssValue.gray()),
        )

    @overload
    def apply_overridable_font_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_overridable_font_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if self.__document_mode == CssDocumentMode.Quirks:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-weight", CssValue.initial()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-style", CssValue.initial()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-variant", CssValue.initial()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-size", CssValue.initial()))

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(HtmlTableElementDef.__default_style)

        # Presentational hints.

        # The "background" attribute is not supported.

        # "align" attribute
        align_value = element.get_attribute_value("align", "").lower()
        if align_value == "left":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.left()))
        elif align_value == "right":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.right()))
        elif align_value == "center":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", CssValue.auto()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", CssValue.auto()))
        # Other 'align' attribute values are ignored.

        # "rules" attribute
        rules_value = element.get_attribute_value("rules", "").lower()
        if rules_value in ("none", "groups", "rows", "cols", "all"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-collapse", CssValue.collapse()))

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", CssValue.black()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", CssValue.black()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", CssValue.black()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", CssValue.black()))
        # Other 'rules' attribute values are ignored.

        # "border" attribute
        border_value = element.get_attribute_value("border")
        if border_value is not None and parse_non_negative_integer(border_value) != 0:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.outset()))
        if border_value is not None:
            border_width_value = CssValue.parse_legacy_pixel_length(border_value)
            if border_width_value is None:
                border_width_value = CssValue.one_px()

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", border_width_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", border_width_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", border_width_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", border_width_value))

        # "frame" attribute
        frame_value = element.get_attribute_value("frame", "").lower()
        if frame_value == "void":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.hidden()))
        elif frame_value == "above":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.hidden()))
        elif frame_value == "below":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.hidden()))
        elif frame_value == "hsides":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.hidden()))
        elif frame_value == "lhs":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.outset()))
        elif frame_value == "rhs":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.hidden()))
        elif frame_value == "vsides":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.hidden()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.outset()))
        elif frame_value in ("box", "border"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.outset()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.outset()))
        # Other 'frame' attribute values are ignored.

        if frame_value in ("void", "above", "below", "hsides", "lhs", "rhs", "vsides", "box", "border"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", CssValue.black()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", CssValue.black()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", CssValue.black()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", CssValue.black()))
        # Other 'frame' attribute values are ignored.

        # "cellpadding" attribute
        cellpadding_value = CssValue.parse_legacy_pixel_length(element.get_attribute_value("cellpadding"))
        if cellpadding_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-top", cellpadding_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-right", cellpadding_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-bottom", cellpadding_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("padding-left", cellpadding_value))

        # "cellspacing" attribute
        cellspacing_value = CssValue.parse_legacy_pixel_length(element.get_attribute_value("cellspacing"))
        if cellspacing_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-spacing", cellspacing_value))

        # "hspace" attribute
        hspace_value = CssValue.parse_legacy_dimension(element.get_attribute_value("hspace"))
        if hspace_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", hspace_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", hspace_value))

        # "vspace" attribute
        vspace_value = CssValue.parse_legacy_dimension(element.get_attribute_value("vspace"))
        if vspace_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-top", vspace_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-bottom", vspace_value))

        HtmlElementDef.translate_height_attribute_to_css(element, cssDeclarations)
        HtmlElementDef.translate_width_attribute_to_css(element, cssDeclarations)
        ElementDef.translate_bg_color_attribute_to_css(element, cssDeclarations)

        # "bordercolor" attribute
        bordercolor_value = CssValue.parse_legacy_color(element.get_attribute_value("bordercolor"))
        if bordercolor_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", bordercolor_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", bordercolor_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", bordercolor_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", bordercolor_value))

        if self.__document_mode == CssDocumentMode.Quirks:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("line-height", CssValue.initial()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("white-space", CssValue.initial()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("text-align", CssValue.initial()))


HtmlTableElementDef._static_init()