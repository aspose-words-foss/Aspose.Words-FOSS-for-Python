from __future__ import annotations
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.rw.html.css.boxmodel.cssboxmodel_partial_part_1 import CssBoxModel_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.elements import htmldefaultverticalmargins
    from aspose.words_foss.rw.html.css.boxmodel.cssbox import CssBox
    from aspose.words_foss.rw.html.css.boxmodel.cssboxformattingcontext import CssBoxFormattingContext
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmargin import CssBoxMargin
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing import CssBoxMarginCollapsing
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginindividualpropertydefbase import CssMarginIndividualPropertyDefBase
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingindividualpropertydefbase import CssPaddingIndividualPropertyDefBase
    from aspose.words_foss.rw.html.css.rules.values.csspercentagevalue import CssPercentageValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    htmldefaultverticalmargins = _lazy_import(globals(), 'htmldefaultverticalmargins', 'aspose.words_foss.rw.html.css.elements', 'htmldefaultverticalmargins')
    CssBox = _lazy_import(globals(), 'CssBox', 'aspose.words_foss.rw.html.css.boxmodel.cssbox', 'CssBox')
    CssBoxFormattingContext = _lazy_import(globals(), 'CssBoxFormattingContext', 'aspose.words_foss.rw.html.css.boxmodel.cssboxformattingcontext', 'CssBoxFormattingContext')
    CssBoxMargin = _lazy_import(globals(), 'CssBoxMargin', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmargin', 'CssBoxMargin')
    CssBoxMarginCollapsing = _lazy_import(globals(), 'CssBoxMarginCollapsing', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing', 'CssBoxMarginCollapsing')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')
    CssMarginIndividualPropertyDefBase = _lazy_import(globals(), 'CssMarginIndividualPropertyDefBase', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginindividualpropertydefbase', 'CssMarginIndividualPropertyDefBase')
    CssPaddingIndividualPropertyDefBase = _lazy_import(globals(), 'CssPaddingIndividualPropertyDefBase', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingindividualpropertydefbase', 'CssPaddingIndividualPropertyDefBase')
    CssPercentageValue = _lazy_import(globals(), 'CssPercentageValue', 'aspose.words_foss.rw.html.css.rules.values.csspercentagevalue', 'CssPercentageValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class CssBoxModel(CssBoxModel_partial_part_1):
    def __init__(self, documentMode: CssDocumentMode, applyDefaultVerticalMargins: bool, applyFormattingAsMsWord: bool) -> None:
        # Field initializers.
        self.__boxes = []
        self.__contexts = []
        self.__recalculation_needed = False
        self.__left = CssLength.ZeroDefault
        self.__right = CssLength.ZeroDefault
        self.__top = CssLength.ZeroDefault
        self.__bottom = CssLength.ZeroDefault

        self.__document_mode = documentMode
        self.__apply_default_vertical_margins = applyDefaultVerticalMargins
        self.__apply_formatting_as_ms_word = applyFormattingAsMsWord
        # An imaginary root box containing the whole document.
        root_box = CssBox()
        self.__boxes.append(root_box)
        # Root formatting context.
        self.__contexts.append(CssBoxFormattingContext(root_box, True))

    @staticmethod
    def compute_border_line_width(cssDeclarations: CssDeclarationCollection, borderPropertyPrefix: str) -> float:

        border_style_property_name = borderPropertyPrefix + "-style"
        border_style_declaration = cssDeclarations[border_style_property_name]
        if border_style_declaration is not None and not border_style_declaration.value.equals(CssValue.none()):
            border_width_declaration = cssDeclarations[borderPropertyPrefix + "-width"]
            if border_width_declaration is not None:
                return cssutil.get_border_line_width(border_width_declaration.value)
        return 0.0

    def compute_caption_box(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollection) -> CssBox:
        left_length = CssLength(self.compute_table_cell_margin("margin-left", cssDeclarations), True)
        left = CssBoxMargin.create(left_length, CssBoxMarginCollapsing.Separate, False)

        right_length = CssLength(self.compute_table_cell_margin("margin-right", cssDeclarations), True)
        right = CssBoxMargin.create(right_length, CssBoxMarginCollapsing.Separate, False)

        top_value = self.compute_table_cell_margin("margin-top", cssDeclarations)
        top_length = CssLength(top_value, not mathutil.is_zero(top_value))
        top = CssBoxMargin.create(top_length, CssBoxMarginCollapsing.Separate, True)

        bottom_value = self.compute_table_cell_margin("margin-bottom", cssDeclarations)
        bottom_length = CssLength(bottom_value, not mathutil.is_zero(bottom_value))
        bottom = CssBoxMargin.create(bottom_length, CssBoxMarginCollapsing.Separate, True)

        return CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box, True,
                      self.current_box.is_inside_table_cell, True)

    @staticmethod
    def compute_display_table_cell_box(element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollection) -> CssBox:
        left_value = CssLength(
            CssBoxModel.compute_horizontal_margin("padding-left", "border-left-width", cssDeclarations),
            CssBoxModel.has_custom_value("padding-left", cssDeclarations))

        right_value = CssLength(
            CssBoxModel.compute_horizontal_margin("padding-right", "border-right-width", cssDeclarations),
            CssBoxModel.has_custom_value("padding-right", cssDeclarations))

        left = CssBoxMargin.create(left_value, CssBoxMarginCollapsing.Add, False)
        right = CssBoxMargin.create(right_value, CssBoxMarginCollapsing.Add, False)
        top = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Separate, False)
        bottom = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Separate, True)

        return CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box,
                      True, True, True)

    @overload
    @staticmethod
    def compute_horizontal_margin(marginPropertyName: str, paddingPropertyName: str, borderPropertyPrefix: str, cssDeclarations: CssDeclarationCollection, /) -> float: ...
    @overload
    @staticmethod
    def compute_horizontal_margin(paddingPropertyName: str, borderWidthPropertyName: str, cssDeclarations: CssDeclarationCollection, /) -> float: ...
    @staticmethod
    def compute_horizontal_margin(marginPropertyName: str, paddingPropertyName: str, borderPropertyPrefix: str | CssDeclarationCollection, cssDeclarations: CssDeclarationCollection = ..., /) -> float:
        if cssDeclarations is ...:
            # Three-argument form: (paddingPropertyName, borderWidthPropertyName, cssDeclarations).
            return (CssBoxModel.compute_padding(borderPropertyPrefix, marginPropertyName)
                    + CssBoxModel.compute_border_line_width(borderPropertyPrefix, paddingPropertyName))
        return (CssBoxModel.compute_margin(cssDeclarations, marginPropertyName)
                + CssBoxModel.compute_padding(cssDeclarations, paddingPropertyName)
                + CssBoxModel.compute_border_line_width(cssDeclarations, borderPropertyPrefix))

    def compute_inline_box(self, element: IHtmlElementProvider) -> CssBox:
        left = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Add, False)
        right = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Add, False)
        top = CssBoxMargin.create(CssLength.ZeroDefault, self.current_box.child_top_margin_collapsing, False)
        bottom = CssBoxMargin.create(CssLength.ZeroDefault, self.current_box.child_bottom_margin_collapsing, False)

        return CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box, True,
                      self.current_box.is_inside_table_cell, True)

    def compute_inline_list_box(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollection, displayType: CssDisplayType) -> CssBox:
        left = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Add, False)
        right = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Add, False)

        top_value = (CssLength(self.compute_vertical_margin("margin-top", element, cssDeclarations),
                               self.is_custom_vertical_margin("margin-top", cssDeclarations))
                     if displayType == CssDisplayType.Inline
                     else CssLength.ZeroDefault)

        top = CssBoxMargin.create(top_value, self.current_box.child_top_margin_collapsing, False)
        bottom = CssBoxMargin.create(CssLength.ZeroDefault, self.current_box.child_bottom_margin_collapsing, False)

        return CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box, True,
                      self.current_box.is_inside_table_cell, True)

    @staticmethod
    def compute_margin(cssDeclarations: CssDeclarationCollection, marginPropertyName: str) -> float:

        margin_declaration = cssDeclarations[marginPropertyName]
        if margin_declaration is not None:
            return CssMarginIndividualPropertyDefBase.get_indent(margin_declaration.value)
        return 0.0

    @staticmethod
    def compute_padding(cssDeclarations: CssDeclarationCollection, paddingPropertyName: str) -> float:

        padding_declaration = cssDeclarations[paddingPropertyName]
        if padding_declaration is not None:
            return CssPaddingIndividualPropertyDefBase.get_padding(padding_declaration.value)
        return 0.0

    def compute_table_box(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollection) -> CssBox:
        left_length = CssLength(self.compute_table_cell_margin("margin-left", cssDeclarations), True)
        left = CssBoxMargin.create(left_length, CssBoxMarginCollapsing.Add, False)

        right_length = CssLength(self.compute_table_cell_margin("margin-right", cssDeclarations), True)
        right = CssBoxMargin.create(right_length, CssBoxMarginCollapsing.Add, False)

        top_value = self.compute_table_cell_margin("margin-top", cssDeclarations)
        top_length = CssLength(top_value, not mathutil.is_zero(top_value))
        top = CssBoxMargin.create(top_length, self.current_box.child_top_margin_collapsing, True)

        bottom_value = self.compute_table_cell_margin("margin-bottom", cssDeclarations)
        bottom_length = CssLength(bottom_value, not mathutil.is_zero(bottom_value))
        bottom = CssBoxMargin.create(bottom_length, self.current_box.child_bottom_margin_collapsing, True)

        return CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box, True,
                      self.current_box.is_inside_table_cell, False)

    def compute_table_cell_box(self, element: IHtmlElementProvider) -> CssBox:
        zero_collapse_default = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Separate, True)
        zero_keep_default = CssBoxMargin.create(CssLength.ZeroDefault, CssBoxMarginCollapsing.Separate, False)

        left = zero_keep_default
        right = zero_keep_default
        bottom = zero_collapse_default

        # Default vertical margins of an element inside a table cell collapse to zero when the element's box is the
        # first or the last box of the cell.
        top = (zero_collapse_default
               if (self.__document_mode == CssDocumentMode.Quirks) or not element.is_element_contains_text
               else zero_keep_default)

        return CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box,
                      True, True, True)

    @staticmethod
    def compute_table_cell_margin(marginPropertyName: str, cssDeclarations: CssDeclarationCollection) -> float:
        margin_declaration = cssDeclarations[marginPropertyName]
        if margin_declaration is not None:
            return CssMarginIndividualPropertyDefBase.get_indent(margin_declaration.value)
        return 0.0

    def compute_usual_box(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollection) -> CssBox:
        left_value = CssLength(
            self.compute_horizontal_margin("margin-left", "padding-left", "border-left", cssDeclarations),
            self.is_custom_horizontal_margin("margin-left", "padding-left", cssDeclarations))

        right_value = CssLength(
            self.compute_horizontal_margin("margin-right", "padding-right", "border-right", cssDeclarations),
            self.is_custom_horizontal_margin("margin-right", "padding-right", cssDeclarations))

        top_value = CssLength(
            self.compute_vertical_margin("margin-top", element, cssDeclarations),
            self.is_custom_vertical_margin("margin-top", cssDeclarations))

        bottom_value = CssLength(
            self.compute_vertical_margin("margin-bottom", element, cssDeclarations),
            self.is_custom_vertical_margin("margin-bottom", cssDeclarations))

        # WORDSNET-18824 Collapse margins of an empty block with the top margin of the block right after the empty one.
        empty_block_margin_before = self.current_context.empty_block_margin_before
        if empty_block_margin_before is not None and empty_block_margin_before.value > top_value.value:
            top_value = empty_block_margin_before

        # Margin collapsing quirk. In quirks mode, the last paragraph element in a table cell has zero bottom margin.
        if (self.current_box.is_inside_table_cell
                and not bottom_value.is_custom
                and not mathutil.is_zero(bottom_value.value)
                and element.is_element_contains_text):
            if (not self.has_bottom_margin_quirk_when_last_in_cell(element)
                    or self.__document_mode != CssDocumentMode.Quirks
                    or self.current_box.child_bottom_margin_collapsing == CssBoxMarginCollapsing.Separate):
                bottom_value = CssLength(bottom_value.value, True)

        border_top_style_declaration = cssDeclarations["border-top-style"]
        has_top_border = (border_top_style_declaration is not None
                          and not border_top_style_declaration.value.equals(CssValue.none())
                          and not border_top_style_declaration.value.equals(CssValue.hidden()))

        border_bottom_style_declaration = cssDeclarations["border-bottom-style"]
        has_bottom_border = (border_bottom_style_declaration is not None
                             and not border_bottom_style_declaration.value.equals(CssValue.none())
                             and not border_bottom_style_declaration.value.equals(CssValue.hidden()))

        left = CssBoxMargin.create(left_value, CssBoxMarginCollapsing.Add, False)
        right = CssBoxMargin.create(right_value, CssBoxMarginCollapsing.Add, False)

        top = CssBoxMargin.create(top_value, self.current_box.child_top_margin_collapsing, False)
        bottom = CssBoxMargin.create(bottom_value, self.current_box.child_bottom_margin_collapsing, False)

        box = CssBox(left, right, top, bottom, element.starts_with_implicit_box, element.ends_with_implicit_box,
                     not has_bottom_border, self.current_box.is_inside_table_cell, True)
        if has_top_border:
            box.child_top_margin_collapsing = CssBoxMarginCollapsing.Add
        if has_bottom_border:
            box.child_bottom_margin_collapsing = CssBoxMarginCollapsing.Add

        return box

    def compute_vertical_margin(self, marginPropertyName: str, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollection) -> float:
        margin_declaration = cssDeclarations[marginPropertyName]
        if margin_declaration is not None:
            return CssMarginIndividualPropertyDefBase.get_indent(margin_declaration.value)

        default_margin_value = self.get_default_vertical_margins(element)
        # Relative values refer to the 'font-size' of the element; in MS Word they refer to a fixed font size.
        font_size = (cssutil.DefaultFontSize
                     if self.__apply_formatting_as_ms_word
                     else cssutil.compute_font_size(cssDeclarations))
        return default_margin_value * font_size

    @property
    def current_box(self) -> CssBox:
        return self.__boxes[-1]

    @property
    def current_context(self) -> CssBoxFormattingContext:
        return self.__contexts[-1]

    def get_default_vertical_margins(self, element: IHtmlElementProvider) -> float:
        if not self.__apply_default_vertical_margins:
            return 0.0

        return htmldefaultverticalmargins.get_margins(element)

    @staticmethod
    def has_bottom_margin_quirk_when_last_in_cell(element: IHtmlElementProvider) -> bool:
        return (element.element_name == "p"
                or element.element_name == "pre"
                or element.element_name == "listing"
                or element.element_name == "xmp"
                or element.element_name == "plaintext")

    @staticmethod
    def has_custom_value(property: str, declarations: CssDeclarationCollection) -> bool:
        declaration = declarations[property]
        # Values that come from the User Agent stylesheet are also considered default.
        return declaration is not None and not declarations.is_user_agent(property)

    @staticmethod
    def is_custom_horizontal_margin(marginProperty: str, paddingProperty: str, cssDeclarations: CssDeclarationCollection) -> bool:
        return (CssBoxModel.has_custom_value(marginProperty, cssDeclarations)
                or CssBoxModel.has_custom_value(paddingProperty, cssDeclarations))

    @staticmethod
    def is_custom_vertical_margin(marginPropertyName: str, cssDeclarations: CssDeclarationCollection) -> bool:
        return cssDeclarations[marginPropertyName] is not None

    @staticmethod
    def is_floating_table(elementName: str, displayType: CssDisplayType, cssDeclarations: CssDeclarationCollection) -> bool:
        if elementName != "table" or displayType != CssDisplayType.Table:
            return False

        float_declaration = cssDeclarations["float"]
        if float_declaration is None:
            return False

        float_value = float_declaration.value
        return float_value.equals(CssValue.left()) or float_value.equals(CssValue.right())

    @staticmethod
    def is_full_width_box(cssDeclarations: CssDeclarationCollection) -> bool:
        width_declaration = cssDeclarations["width"]
        return width_declaration is not None and width_declaration.value.equals(CssPercentageValue(100.0))