from __future__ import annotations
import sys
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.htmlelementcategorizer import HtmlElementCategorizer
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssFunctionValue = _lazy_import(globals(), 'CssFunctionValue', 'aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue', 'CssFunctionValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    HtmlElementCategorizer = _lazy_import(globals(), 'HtmlElementCategorizer', 'aspose.words_foss.rw.html.css.htmlelementcategorizer', 'HtmlElementCategorizer')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class HtmlReader_partial_part_2:
    def contains_meaningful_text(self, textNode: HtmlTextNode) -> bool:
        if (
            self._HtmlReader__style_resolver.is_preformatted()
            or self._HtmlReader__style_resolver.is_preformatted_with_wrap()
        ):
            return True
        newlinesAreWhitespaces = not self._HtmlReader__style_resolver.is_preformatted_with_line()
        return htmlutil.contains_anything_but_whitespaces(textNode.text, newlinesAreWhitespaces)

    def handle_list(self, isStart: bool) -> None:
        from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader

        if isStart:
            self.create_list_reader_if_needed()

            self.current_list_reader.begin_level(
                self._HtmlReader__style_resolver.current_element.element_name
            )

            if HtmlReader.is_implicit_list_display_type(
                self._HtmlReader__style_resolver.element_display_type
            ):
                return

            # WORDSNET-12225 Html to Docx conversion issue with display : inline style.
            # In case a list contains inline elements they must fit a separate paragraph.
            self._HtmlReader__paragraph_arranger.end_para()
        else:
            # Its presence should be guaranteed by parser
            self.current_list_reader.end_level()

    def handle_math_ml(self, element: HtmlElementNode) -> None:

        if self._HtmlReader__style_resolver.is_displayed_as_block() or (
            self._HtmlReader__style_resolver.element_display_type == CssDisplayType.RunIn
        ):
            self._HtmlReader__paragraph_arranger.is_para_start_needed = True

        self._HtmlReader__paragraph_arranger.start_para_if_needed()

    def handle_textarea(self, isStart: bool) -> None:

        self._HtmlReader__paragraph_arranger.start_para_if_needed()

        if isStart:
            shape = Shape(self._HtmlReader__builder.document, ShapeType.TextBox)
            shape.wrap_type = WrapType.Inline

            # Approximately taken default padding value.
            defaultTextareaPadding = 2.0
            paddingTop = self._HtmlReader__style_resolver.element_declarations.get_length("padding-top")
            shape.text_box.internal_margin_top = (
                paddingTop if not mathutil.is_min_value(paddingTop) else defaultTextareaPadding
            )
            paddingRight = self._HtmlReader__style_resolver.element_declarations.get_length("padding-right")
            shape.text_box.internal_margin_right = (
                paddingRight if not mathutil.is_min_value(paddingRight) else defaultTextareaPadding
            )
            paddingBottom = self._HtmlReader__style_resolver.element_declarations.get_length("padding-bottom")
            shape.text_box.internal_margin_bottom = (
                paddingBottom if not mathutil.is_min_value(paddingBottom) else defaultTextareaPadding
            )
            paddingLeft = self._HtmlReader__style_resolver.element_declarations.get_length("padding-left")
            shape.text_box.internal_margin_left = (
                paddingLeft if not mathutil.is_min_value(paddingLeft) else defaultTextareaPadding
            )

            # Different browsers have different default size for textarea window.
            # So these are approximately taken values.
            defaultTextareaWidth = 144.0
            defaultTextareaHeight = 28.0
            width = self._HtmlReader__style_resolver.element_declarations.get_length("width")
            shape.width = (
                width if not mathutil.are_equal(width, -sys.float_info.max) else defaultTextareaWidth
            )
            height = self._HtmlReader__style_resolver.element_declarations.get_length("height")
            shape.height = (
                height if not mathutil.are_equal(height, -sys.float_info.max) else defaultTextareaHeight
            )

            # WORDSNET-14876 Remove border from textarea if "border:none" or "border:hidden" style is specified.
            if (
                self.is_border_explicitly_hidden("border-top-style")
                and self.is_border_explicitly_hidden("border-right-style")
                and self.is_border_explicitly_hidden("border-bottom-style")
                and self.is_border_explicitly_hidden("border-left-style")
            ):
                shape.stroked = False

            para = Paragraph(self._HtmlReader__builder.document)
            shape.append_child(para)

            self._HtmlReader__builder.insert_node(shape)
            self._HtmlReader__paragraph_arranger.remember_current_paragraph_and_move_to(para)
        else:
            self._HtmlReader__paragraph_arranger.restore_current_paragraph_if_needed()

    def has_css_counter(self) -> bool:
        declaration = self._HtmlReader__style_resolver.before_pseudo_element_declarations["content"]
        if declaration is None:
            return False

        value = declaration.value.first_value

        if not isinstance(value, CssFunctionValue):
            return False

        funcValue = value
        return (funcValue.name == "counter") or (funcValue.name == "counters")

    def is_block_element(self) -> bool:
        elementName = self._HtmlReader__style_resolver.current_element.element_name
        displayType = self._HtmlReader__style_resolver.element_display_type

        if displayType == CssDisplayType.None_:
            return HtmlElementCategorizer.is_block_element_by_default(elementName)
        if displayType in (
            CssDisplayType.Block,
            CssDisplayType.ListItem,
            CssDisplayType.RunIn,
            # Some tables 'display' values outside table context behave as block-level elements.
            CssDisplayType.TableCaption,
            CssDisplayType.TableHeaderGroup,
            CssDisplayType.TableFooterGroup,
            CssDisplayType.TableRowGroup,
            CssDisplayType.TableRow,
        ):
            return True
        return False

    @staticmethod
    def is_body_element(elementProvider: IElementProvider) -> bool:
        return (elementProvider is not None) and (elementProvider.element_name == "body")

    @staticmethod
    def is_implicit_list_display_type(displayType: CssDisplayType) -> bool:
        return (
            (displayType == CssDisplayType.Inline)
            or (displayType == CssDisplayType.TableHeaderGroup)
            or (displayType == CssDisplayType.TableFooterGroup)
            or (displayType == CssDisplayType.TableRow)
            or (displayType == CssDisplayType.TableRowGroup)
            or (displayType == CssDisplayType.InlineBlock)
        )

    @overload
    def is_inline_element(self) -> bool: ...
    @overload
    def is_inline_element(self, node: HtmlElementNode, /) -> bool: ...
    def is_inline_element(self, node: HtmlElementNode = ..., /) -> bool:
        if node is ...:
            elementName = self._HtmlReader__style_resolver.current_element.element_name
            displayType = self._HtmlReader__style_resolver.element_display_type

            if displayType == CssDisplayType.None_:
                return not HtmlElementCategorizer.is_block_element_by_default(elementName)
            if displayType in (
                CssDisplayType.Inline,
                CssDisplayType.InlineBlock,
                # Element with 'table-cell' display value outside table context has the same behavior as 'inline'.
                CssDisplayType.TableCell,
            ):
                return True
            return False

        return not self._HtmlReader__element_categorizer.is_block_level_element(
            node, self._HtmlReader__css_rules
        )

    def is_list_item_element(self) -> bool:
        from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader

        elementName = self._HtmlReader__style_resolver.current_element.element_name

        if htmlutil.is_paragraph_or_heading_element(elementName):
            importBehaviorDeclaration = self._HtmlReader__style_resolver.element_declarations[
                htmlconstants.Import
            ]
            if (
                importBehaviorDeclaration is not None
                and importBehaviorDeclaration.value.equals(CssValue.list_item())
            ):
                return True

        if self._HtmlReader__style_resolver.element_display_type == CssDisplayType.ListItem:
            parentNode = self._HtmlReader__style_resolver.current_element.get_parent_element()

            # This is list-item:
            # If it is inside list.
            isInsideList = (self.current_list_reader is not None) and (
                self.current_list_reader.current_level_number > -1
            )

            # If 'li' is inside 'body' and outside list (list will be created).
            isLiOutsideList = (
                (elementName == "li")
                and (
                    (self.current_list_reader is None)
                    or (self.current_list_reader.current_level_number == -1)
                )
                and HtmlReader.is_body_element(parentNode)
            )

            # If it is "display: list-item" element in any block-level element exclude "body".
            isListItemInsideBlock = (
                (elementName != "li")
                and self._HtmlReader__style_resolver.parent_element_is_block_level()
                and not HtmlReader.is_body_element(parentNode)
            )

            # WORDSNET-22044 If a list item is inside a list with any CSS display type.
            isListItemInsideList = (elementName == "li") and (
                self._HtmlReader__style_resolver.current_element.get_parent_element().element_name == "ol"
                or self._HtmlReader__style_resolver.current_element.get_parent_element().element_name == "ul"
            )

            return isInsideList or isLiOutsideList or isListItemInsideBlock or isListItemInsideList

        # If it is block-level <li> which has css counter.
        return (elementName == "li") and self.is_block_element() and self.has_css_counter()

    def is_table_column_or_column_group_element(self) -> bool:
        return (
            self._HtmlReader__style_resolver.element_display_type == CssDisplayType.TableColumn
        ) or (
            self._HtmlReader__style_resolver.element_display_type == CssDisplayType.TableColumnGroup
        )