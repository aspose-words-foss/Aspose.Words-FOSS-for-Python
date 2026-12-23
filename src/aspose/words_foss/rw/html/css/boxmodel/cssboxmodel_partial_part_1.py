from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.boxmodel.cssbox import CssBox
    from aspose.words_foss.rw.html.css.boxmodel.cssboxformattingcontext import CssBoxFormattingContext
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing import CssBoxMarginCollapsing
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmarginmanualcollapsing import CssBoxMarginManualCollapsing
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmarginside import CssBoxMarginSide
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.rw.html.cssmargins import CssMargins
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssBox = _lazy_import(globals(), 'CssBox', 'aspose.words_foss.rw.html.css.boxmodel.cssbox', 'CssBox')
    CssBoxFormattingContext = _lazy_import(globals(), 'CssBoxFormattingContext', 'aspose.words_foss.rw.html.css.boxmodel.cssboxformattingcontext', 'CssBoxFormattingContext')
    CssBoxMarginCollapsing = _lazy_import(globals(), 'CssBoxMarginCollapsing', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing', 'CssBoxMarginCollapsing')
    CssBoxMarginManualCollapsing = _lazy_import(globals(), 'CssBoxMarginManualCollapsing', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmarginmanualcollapsing', 'CssBoxMarginManualCollapsing')
    CssBoxMarginSide = _lazy_import(globals(), 'CssBoxMarginSide', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmarginside', 'CssBoxMarginSide')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')
    CssMargins = _lazy_import(globals(), 'CssMargins', 'aspose.words_foss.rw.html.cssmargins', 'CssMargins')


class CssBoxModel_partial_part_1:

    @property
    def bottom(self) -> CssLength:
        self.recalculate_if_needed()
        return self._CssBoxModel__bottom

    def calculate_current_margin_value(self, side: CssBoxMarginSide, isNegativeResultAllowed: bool) -> CssLength:
        return self.calculate_margin_value(0, side, isNegativeResultAllowed)

    def calculate_margin_value(self, depth: int, side: CssBoxMarginSide, isNegativeResultAllowed: bool) -> CssLength:
        sum_margin = 0.0
        max_positive_collapsed_margin = 0.0
        min_negative_collapsed_margin = 0.0
        only_default_margins_collapsed = True
        is_custom = False

        # At the top level, adjacent bottom margins of elements are collapsed to zero if they all have default values.
        zero_default_collapsed_margins = side == CssBoxMarginSide.Top

        # Process boxes from innermost to outermost.
        current_depth = -1
        for box in reversed(self._CssBoxModel__boxes):
            current_depth += 1
            if current_depth < depth:
                # Skip inner elements we are not interested in.
                continue

            margin = box.get_margin(side)

            if margin.length.is_custom:
                if not mathutil.is_zero(margin.length.value):
                    only_default_margins_collapsed = False
                is_custom = True

            if margin.length.value > 0 and margin.length.value > max_positive_collapsed_margin:
                max_positive_collapsed_margin = margin.length.value
            elif margin.length.value < 0 and margin.length.value < min_negative_collapsed_margin:
                min_negative_collapsed_margin = margin.length.value

            if margin.collapsing_with_parent_margin == CssBoxMarginCollapsing.Separate:
                # Stop margin calculation.
                zero_default_collapsed_margins = margin.zero_default_collapsed_margins
                break

            if margin.collapsing_with_parent_margin != CssBoxMarginCollapsing.Collapse:
                # Restart collapsed margin calculation if the current margin does not collapse with the margin of its child.
                sum_margin += max_positive_collapsed_margin + min_negative_collapsed_margin
                max_positive_collapsed_margin = 0.0
                min_negative_collapsed_margin = 0.0
                only_default_margins_collapsed = True

        # Some quirks require default vertical margins to collapse to zero at root element level.
        if zero_default_collapsed_margins and only_default_margins_collapsed:
            max_positive_collapsed_margin = 0.0
            min_negative_collapsed_margin = 0.0

        value = sum_margin + max_positive_collapsed_margin + min_negative_collapsed_margin
        if (not isNegativeResultAllowed) and value < 0:
            value = 0.0
        return CssLength(value, is_custom)

    def calculate_parent_margin_value(self, side: CssBoxMarginSide, isNegativeResultAllowed: bool) -> CssLength:
        # Note that only horizontal margins of an ancestor element can be recalculated at an arbitrary moment. This method
        # will return invalid results for vertical margins of ancestor boxes, because vertical margins may collapse.
        return self.calculate_margin_value(1, side, isNegativeResultAllowed)

    def has_custom_parent_left(self) -> bool:
        parent_left = self.calculate_parent_margin_value(CssBoxMarginSide.Left, True)
        return parent_left.is_custom

    def has_custom_parent_right(self) -> bool:
        parent_right = self.calculate_parent_margin_value(CssBoxMarginSide.Right, True)
        return parent_right.is_custom

    @staticmethod
    def is_block(displayType: CssDisplayType) -> bool:
        if displayType in (
            CssDisplayType.Inline,
            CssDisplayType.TableHeaderGroup,
            CssDisplayType.TableRowGroup,
            CssDisplayType.TableRow,
            CssDisplayType.TableCell,
            CssDisplayType.TableFooterGroup,
        ):
            return False
        if displayType in (
            CssDisplayType.Block,
            CssDisplayType.InlineBlock,
            CssDisplayType.ListItem,
            CssDisplayType.RunIn,
            CssDisplayType.Table,
            CssDisplayType.InlineTable,
            CssDisplayType.TableCaption,
            CssDisplayType.TableColumnGroup,
            CssDisplayType.TableColumn,
            CssDisplayType.None_,
        ):
            return True
        return False

    @property
    def left(self) -> CssLength:
        self.recalculate_if_needed()
        return self._CssBoxModel__left

    @property
    def margins(self) -> CssMargins:
        margins = CssMargins(self.top.value, self.right.value, self.bottom.value, self.left.value)
        margins.use_top = self.top.is_custom
        margins.use_right = self.right.is_custom
        margins.use_bottom = self.bottom.is_custom
        margins.use_left = self.left.is_custom
        return margins

    def pop(self) -> None:

        # The current formatting context closes when its root box is removed from the model.
        if self.current_context.root_box is self.current_box:
            closed_context_is_full_width_box = self.current_context.is_full_width_box
            self._CssBoxModel__contexts.pop()

            # There always exists a formatting context. At least the root context is never removed from the stack.

            # WORDSNET-11202 A full-width floating box cannot have other boxes on its sides. A box after a full-width
            # floating box is pushed below the floating box, and the floating box occupies its top margin.
            # Here we assume it is big enough to occupy the whole top margin of the next box and to reduce
            # its top margin value to zero.
            self.current_context.current_box_top_margin_manual_collapsing = (
                CssBoxMarginManualCollapsing.Zero
                if closed_context_is_full_width_box
                else CssBoxMarginManualCollapsing.Collapse
            )
        else:
            self.current_context.current_box_top_margin_manual_collapsing = (
                CssBoxMarginManualCollapsing.Separate
            )

        self.current_context.previous_box_bottom_margin = self.current_context.current_box_bottom_margin

        # WORDSNET-18824 Margins of an empty block are now collapsed with the top margin of the block right after
        # the empty one.
        if self.current_box.is_empty_block:
            # The calling code doesn't always recalculate margins of empty blocks, because they are normally ignored.
            # Let's make sure we know the margins of this empty block.
            self.recalculate_if_needed()

            empty_block_margin = CssLength(
                max(self._CssBoxModel__top.value, self._CssBoxModel__bottom.value),
                self._CssBoxModel__top.is_custom or self._CssBoxModel__bottom.is_custom,
            )

            # Margins of consequent empty blocks are collapsed too.
            if self.current_context.empty_block_margin_before is None:
                self.current_context.empty_block_margin_before = empty_block_margin
            else:
                self.current_context.empty_block_margin_before = CssLength(
                    max(
                        self.current_context.empty_block_margin_before.value,
                        empty_block_margin.value,
                    ),
                    self.current_context.empty_block_margin_before.is_custom
                    or empty_block_margin.is_custom,
                )

        self._CssBoxModel__boxes.pop()
        self._CssBoxModel__recalculation_needed = True

    def push(
        self,
        element: IHtmlElementProvider,
        cssDeclarations: CssDeclarationCollection,
        displayType: CssDisplayType,
        parentDisplayType: CssDisplayType,
        createsHtmlBlock: bool,
    ) -> None:
        from aspose.words_foss.rw.html.css.boxmodel.cssboxmodel import CssBoxModel


        if self.current_box.starts_with_implicit_box:
            self.current_box.child_top_margin_collapsing = CssBoxMarginCollapsing.Separate
        if element.element_name == "body":
            self.current_box.child_top_margin_collapsing = CssBoxMarginCollapsing.Collapse
        if element.is_last_child_box and (not self.current_box.ends_with_implicit_box):
            self.current_box.child_bottom_margin_collapsing = (
                CssBoxMarginCollapsing.Collapse
                if self.current_box.bottom_margin_is_collapsible
                else CssBoxMarginCollapsing.Add
            )

        name = element.element_name

        if name == "td" or name == "th":
            # Table cells start AW model analogs of HTML boxes.
            child_box = self.compute_table_cell_box(element)
        elif displayType == CssDisplayType.TableCell:
            child_box = CssBoxModel.compute_display_table_cell_box(element, cssDeclarations)
        elif name == "table":
            # Tables in AW model are similar to HTML boxes.
            child_box = self.compute_table_box(element, cssDeclarations)
        elif name == "caption":
            # Captions are imported as table cells, so they start boxes too.
            child_box = self.compute_caption_box(element, cssDeclarations)
        # WORDSNET-22044 A box of the list depends on display type.
        elif name == "ul" or name == "ol":
            # For the following values of display type browser generates box without bottom margin
            # and without top margin for `inline` display type.
            is_inline_box = (
                displayType == CssDisplayType.Inline
                or displayType == CssDisplayType.TableHeaderGroup
                or displayType == CssDisplayType.TableCell
                or displayType == CssDisplayType.TableRow
                or displayType == CssDisplayType.TableRowGroup
                or displayType == CssDisplayType.TableFooterGroup
            )
            child_box = (
                self.compute_inline_list_box(element, cssDeclarations, displayType)
                if is_inline_box
                else self.compute_usual_box(element, cssDeclarations)
            )
        elif name == "li":
            # WORDSNET-26553 If the list element is not the first then top margin is ignored.
            if element.get_previous_sibling_element() is not None:
                self.current_box.child_top_margin_collapsing = CssBoxMarginCollapsing.Separate

            # WORDSNET-22044 A box of a list item depends on display type.
            child_box = (
                self.compute_usual_box(element, cssDeclarations)
                if self.is_block(displayType)
                else self.compute_inline_box(element)
            )
        # WORDSNET-23606 MS Word ignores the margins, the paddings and the border widths of `figure` elements
        # when loading HTML.
        elif name == "figure" and self._CssBoxModel__apply_formatting_as_ms_word:
            child_box = CssBox()
        else:
            # If the HTML element creates the HTML block then it shouldn't change the size of the box model.
            # All the margins of such HTML element should be stored in the corresponding HTML block.
            if createsHtmlBlock:
                child_box = CssBox()
            else:
                child_box = (
                    self.compute_usual_box(element, cssDeclarations)
                    if self.is_block(displayType)
                    else self.compute_inline_box(element)
                )

        self.current_context.empty_block_margin_before = None
        child_box.is_empty_block = (not element.is_element_contains_text) and (displayType == CssDisplayType.Block)

        element_is_floating_table = CssBoxModel.is_floating_table(name, displayType, cssDeclarations)

        # Floating tables are excluded from the formatting context.
        # Their top margin never collapses with parent's top margin.
        if element.is_element_contains_text and not element_is_floating_table:
            # WORDSNET-22044 If the first list item is inline
            # and it is inside inline list then top margin is ignored.
            if (
                element.get_previous_sibling_element() is None
                and element.element_name == "li"
                and displayType == CssDisplayType.Inline
            ):
                if parentDisplayType == CssDisplayType.Inline:
                    self.current_box.child_top_margin_collapsing = CssBoxMarginCollapsing.Separate
            else:
                self.current_box.child_top_margin_collapsing = CssBoxMarginCollapsing.Separate

        if element.is_last_child_box:
            if element.element_name == "li" and parentDisplayType == CssDisplayType.Inline:
                self.current_box.child_top_margin_collapsing = CssBoxMarginCollapsing.Separate
            else:
                self.current_box.child_bottom_margin_collapsing = CssBoxMarginCollapsing.Collapse

        # Floating tables start their own box formatting contexts.
        if element_is_floating_table:
            self._CssBoxModel__contexts.append(
                CssBoxFormattingContext(child_box, CssBoxModel.is_full_width_box(cssDeclarations))
            )

        if element.contains_child_boxes:
            child_box.child_bottom_margin_collapsing = CssBoxMarginCollapsing.Separate

        child_box.DisplayType = displayType
        child_box.Name = element.element_name
        self._CssBoxModel__boxes.append(child_box)

        self._CssBoxModel__recalculation_needed = True

    def recalculate_bottom(self) -> None:
        last_text_box_or_element_itself = (not self.current_box.can_contain_implicit_text_boxes) or (
            self.current_box.child_bottom_margin_collapsing != CssBoxMarginCollapsing.Separate
        )

        if last_text_box_or_element_itself:
            # AW document model do not accept negative vertical margins (paragraph spacing).
            self._CssBoxModel__bottom = self.calculate_current_margin_value(CssBoxMarginSide.Bottom, False)
        else:
            # Margin value of an implicit text box.
            self._CssBoxModel__bottom = CssLength.ZeroDefault

        # Remember the bottom margin of the current box in case we have to manually collapse it
        # with the top margin of the next box.
        self.current_context.current_box_bottom_margin = self._CssBoxModel__bottom.value

    def recalculate_if_needed(self) -> None:
        if self._CssBoxModel__recalculation_needed:
            self.recalculate_left()
            self.recalculate_right()
            self.recalculate_top()
            self.recalculate_bottom()

            self._CssBoxModel__recalculation_needed = False

    def recalculate_left(self) -> None:
        self._CssBoxModel__left = self.calculate_current_margin_value(CssBoxMarginSide.Left, True)

    def recalculate_right(self) -> None:
        self._CssBoxModel__right = self.calculate_current_margin_value(CssBoxMarginSide.Right, True)

    def recalculate_top(self) -> None:
        first_text_box_or_element_itself = (not self.current_box.can_contain_implicit_text_boxes) or (
            self.current_box.child_top_margin_collapsing != CssBoxMarginCollapsing.Separate
        )

        if first_text_box_or_element_itself:
            # AW document model do not accept negative vertical margins (paragraph spacing).
            self._CssBoxModel__top = self.calculate_current_margin_value(CssBoxMarginSide.Top, False)

            # We manually collapse adjacent vertical margins if they should collapse according to CSS rules
            # but MS Word refuses to do it.
            if self.current_context.current_box_top_margin_manual_collapsing == CssBoxMarginManualCollapsing.Collapse:
                corrected_value = max(
                    self._CssBoxModel__top.value - self.current_context.previous_box_bottom_margin,
                    0.0,
                )
                self._CssBoxModel__top = CssLength(corrected_value, self._CssBoxModel__top.is_custom)
            elif self.current_context.current_box_top_margin_manual_collapsing == CssBoxMarginManualCollapsing.Zero:
                self._CssBoxModel__top = CssLength(0.0, self._CssBoxModel__top.is_custom)
        else:
            # Margin value of an implicit text box.
            self._CssBoxModel__top = CssLength.ZeroDefault

    @property
    def right(self) -> CssLength:
        self.recalculate_if_needed()
        return self._CssBoxModel__right

    @property
    def top(self) -> CssLength:
        self.recalculate_if_needed()
        return self._CssBoxModel__top