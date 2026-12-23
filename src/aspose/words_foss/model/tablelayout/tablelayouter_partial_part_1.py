from __future__ import annotations

import math
from typing import TYPE_CHECKING

from aspose.words_foss.model.tablelayout import extensions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.footnotes.endnoteposition import EndnotePosition
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.sections.pagemargincalculator import PageMarginCalculator
    from aspose.words_foss.model.drawing.shapeadaptor import ShapeAdaptor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    EndnotePosition = _lazy_import(globals(), 'EndnotePosition', 'aspose.words_foss.model.footnotes.endnoteposition', 'EndnotePosition')
    FootnoteSeparator = _lazy_import(globals(), 'FootnoteSeparator', 'aspose.words_foss.model.footnotes.footnoteseparator', 'FootnoteSeparator')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    PageMarginCalculator = _lazy_import(globals(), 'PageMarginCalculator', 'aspose.words_foss.model.sections.pagemargincalculator', 'PageMarginCalculator')
    ShapeAdaptor = _lazy_import(globals(), 'ShapeAdaptor', 'aspose.words_foss.model.drawing.shapeadaptor', 'ShapeAdaptor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.sections.section import Section


def _ieee_divide(numerator: float, denominator: float) -> float:
    # C# double division: a zero denominator gives infinity or NaN, not an error.
    if denominator != 0:
        return numerator / denominator
    if numerator == 0 or numerator != numerator:
        return math.nan
    return math.copysign(math.inf, numerator) * math.copysign(1.0, denominator)


class TableLayouter_partial_part_1:
    def allocate_to_auto(self) -> None:
        if (self._TableLayouter__available_width > 0) and (self._TableLayouter__auto_count > 0):
            self._TableLayouter__available_width += self._TableLayouter__total_auto_min

            for column in self._TableLayouter__columns:
                preferred_width = column.effective_preferred_width

                if preferred_width.is_auto and (self._TableLayouter__total_auto_max != 0):
                    new_width = max(
                        column.calculated_width,
                        self._TableLayouter__available_width * column.effective_layout_width.max / self._TableLayouter__total_auto_max,
                    )

                    self._TableLayouter__available_width -= new_width
                    self._TableLayouter__total_auto_max -= column.effective_layout_width.max
                    column.calculated_width = new_width

    def allocate_to_fixed(self) -> None:
        if self._TableLayouter__available_width > 0:
            for column in self._TableLayouter__columns:
                preferred_width = column.effective_preferred_width

                if preferred_width.is_fixed and (preferred_width.value > column.calculated_width):
                    self._TableLayouter__available_width += column.calculated_width - preferred_width.value
                    column.calculated_width = preferred_width.value

    def allocate_to_percent(self) -> None:
        if (self._TableLayouter__available_width > 0) and (self._TableLayouter__percent_count > 0):
            table_width = self._TableLayouter__table_specified_width - extensions.get_total_border_and_spacing_width(self._TableLayouter__table)

            for column in self._TableLayouter__columns:
                preferred_width = column.effective_preferred_width

                if preferred_width.is_percent:
                    new_width = max(column.effective_layout_width.min, preferred_width.value * table_width / 100)
                    self._TableLayouter__available_width += column.calculated_width - new_width
                    column.calculated_width = new_width

    def calculate_resulting_widths(self) -> None:
        # Compute several widths required by further calculations.
        self.prepare_widths()

        # Allocate the desired widths to the columns.
        self.allocate_to_percent()
        self.allocate_to_fixed()
        self.allocate_to_auto()

        # If we have an extra space, distribute it among the columns.
        self.spread_over_percent()
        self.spread_over_fixed()
        self.spread_over_remainder()

        # If we have over allocated, reduce every cell according to the difference between desired width
        # and min width.
        if self._TableLayouter__available_width < 0:
            self.reduce_auto()
            self.reduce_fixed()
            self.reduce_percent()

        # WORDSNET-7805 Round widths of columns to whole numbers of twips.
        self.round_widths_to_whole_twips()

    def calculate_table_container_width(self) -> None:
        table = self._TableLayouter__table

        self._TableLayouter__table_container_width = self.get_container_width(table.first_non_markup_parent_node) - table.left_indent
        # Add magical 15 twips for tables with percent tblw in shapes.
        self._TableLayouter__table_container_width += convertutilcore.twip_to_point(
            extensions.get_shape_container_width_adjustment_twips(table)
        )
        # It is no longer included in GetContainerWidth() as it does not apply to tables with auto width.

        self._TableLayouter__table_container_width = min(
            self._TableLayouter__table_container_width,
            convertutilcore.twip_to_point(extensions.MaxTableWidthTwips),
        )

    def calculate_table_layout_width(self) -> None:
        max_percent = 0.0
        max_non_percent = 0.0

        remaining_percent = 100.0

        for column in self._TableLayouter__columns:
            self._TableLayouter__table_layout_width.min += column.effective_layout_width.min
            self._TableLayouter__table_layout_width.max += column.effective_layout_width.max

            if column.effective_preferred_width.is_percent:
                percent = min(column.effective_preferred_width.value, remaining_percent)
                pw = column.effective_layout_width.max * 100 / max(percent, 1)

                remaining_percent -= percent
                max_percent = max(max_percent, pw)
            else:
                max_non_percent += column.effective_layout_width.max

        if self.should_scale_columns():
            max_non_percent = (max_non_percent * 100 + 50) / max(remaining_percent, 1)
            self._TableLayouter__table_layout_width.max = max(self._TableLayouter__table_layout_width.max, max_non_percent)
            self._TableLayouter__table_layout_width.max = max(self._TableLayouter__table_layout_width.max, max_percent)

        self._TableLayouter__table_layout_width.max = max(
            self._TableLayouter__table_layout_width.max,
            self._TableLayouter__span_max_width,
        )

        border_and_spacing = extensions.get_total_border_and_spacing_width(self._TableLayouter__table)
        self._TableLayouter__table_layout_width.min += border_and_spacing
        self._TableLayouter__table_layout_width.max += border_and_spacing

        preferred_width = self._TableLayouter__table.preferred_width
        if preferred_width.is_fixed and preferred_width.is_positive:
            self._TableLayouter__table_layout_width.min = max(self._TableLayouter__table_layout_width.min, preferred_width.value)
            self._TableLayouter__table_layout_width.max = self._TableLayouter__table_layout_width.min

        # Limit table width to the value allowed by Word.
        from aspose.words_foss.model.tablelayout.tablelayouter import TableLayouter

        max_table_width = TableLayouter._TableLayouter__max_table_width
        self._TableLayouter__table_layout_width.min = min(self._TableLayouter__table_layout_width.min, max_table_width)
        self._TableLayouter__table_layout_width.max = min(self._TableLayouter__table_layout_width.max, max_table_width)

    def calculate_table_specified_width(self) -> None:
        preferred_width = self._TableLayouter__table.preferred_width
        preferred_type = preferred_width.type_

        if preferred_type == PreferredWidthType.Auto:
            self._TableLayouter__margins_width = min(
                self._TableLayouter__table_container_width,
                self._TableLayouter__table_layout_width.max,
            )
        elif preferred_type == PreferredWidthType.Points:
            if preferred_width.is_positive:
                self._TableLayouter__margins_width = preferred_width.value
            else:
                self._TableLayouter__margins_width = min(
                    self._TableLayouter__table_container_width,
                    self._TableLayouter__table_layout_width.max,
                )
        elif preferred_type == PreferredWidthType.Percent:
            if preferred_width.is_positive:
                self._TableLayouter__margins_width = self._TableLayouter__table_container_width * preferred_width.value / 100
            else:
                self._TableLayouter__margins_width = min(
                    self._TableLayouter__table_container_width,
                    self._TableLayouter__table_layout_width.max,
                )
        else:
            raise InvalidOperationException("Unknown length type.")

        self._TableLayouter__table_specified_width = max(
            self._TableLayouter__margins_width,
            self._TableLayouter__table_layout_width.min,
        )

    @staticmethod
    def get_body_or_header_ancestor(node: Node) -> CompositeNode:
        ancestor = node.parent_node
        while (
            (ancestor is not None)
            and (ancestor.node_type != NodeType.Body)
            and (ancestor.node_type != NodeType.HeaderFooter)
        ):
            ancestor = ancestor.parent_node

        return ancestor

    @staticmethod
    def get_container_width(tableContainer: CompositeNode) -> float:
        section = tableContainer.get_ancestor(NodeType.Section)
        node_type = tableContainer.node_type

        if node_type == NodeType.Body:
            container_width = TableLayouter_partial_part_1.get_minimal_column_width(section)
        elif node_type == NodeType.Cell:
            container_width = tableContainer.cell_format.width
        elif node_type == NodeType.HeaderFooter or node_type == NodeType.Comment:
            container_width = section.page_setup.content_width
        elif node_type == NodeType.Footnote:
            note = tableContainer
            use_last_section_width = (note.footnote_type == FootnoteType.Endnote) and (
                section.page_setup.endnote_options.position == EndnotePosition.EndOfDocument
            )
            if use_last_section_width:
                section = section.fetch_document().last_section

            container_width = section.page_setup.content_width
        elif node_type == NodeType.Shape:
            shape = tableContainer
            shape_adaptor = ShapeAdaptor(shape)
            parent_story = None
            if shape_adaptor.wrap_mode == TextBoxWrapMode.None_:
                # Word wrap OFF, the text box may grow to accommodate the contents.
                # Use the container story width. This should be section body or header/footer.
                parent_story = TableLayouter_partial_part_1.get_body_or_header_ancestor(shape)
                # It should not be null, but it is when fall-back shapes are validated.
                # The code below will use the text box width instead.

            if parent_story is not None:
                container_width = TableLayouter_partial_part_1.get_container_width(parent_story)
            else:
                # Word wrap ON, the text box does not grow to accommodate the contents.
                # Use the text box width.
                container_width = shape_adaptor.content_width
        elif node_type == NodeType.System:
            if isinstance(tableContainer, FootnoteSeparator):
                # WORDSNET-13165 tables can be present in separators.
                section = tableContainer.fetch_document().first_section
                container_width = section.page_setup.content_width
            else:
                raise InvalidOperationException("Unexpected table container.")
        else:
            raise InvalidOperationException("Unexpected table container.")

        return container_width

    @staticmethod
    def get_minimal_column_width(section: Section) -> float:
        page_setup = section.page_setup

        doc = section.fetch_document_or_glossary_main()
        has_side_gutter = PageMarginCalculator.get_page_has_side_gutter(
            section.sect_pr,
            doc.doc_pr,
            doc.first_section.sect_pr.orientation,
        )

        # Width available for columns on the page.
        available_width_twips = section.sect_pr.get_content_width_twips(has_side_gutter)
        minimal_column_width = convertutilcore.twip_to_point(available_width_twips)

        columns = page_setup.text_columns
        # WORDSNET-22176 Even if there is only one column,
        # it may still have a width specified which is different from the available width between margins and gutter.
        if columns is None or columns.count < 1:
            return minimal_column_width

        if section.sect_pr.columns_evenly_spaced:
            # Width available for columns on the page.
            available_width_twips = section.sect_pr.get_total_evenly_spaced_column_size_twips(has_side_gutter)
            # C# integer division truncates toward zero.
            per_column_twips = abs(available_width_twips) // columns.count
            if available_width_twips < 0:
                per_column_twips = -per_column_twips
            minimal_column_width = convertutilcore.twip_to_point(per_column_twips)
        else:
            for i in range(columns.count):
                current_column_width = columns[i].width
                if current_column_width < minimal_column_width:
                    minimal_column_width = current_column_width

        return minimal_column_width

    def prepare_widths(self) -> None:
        self._TableLayouter__available_width = self._TableLayouter__table_specified_width - extensions.get_total_border_and_spacing_width(
            self._TableLayouter__table
        )

        for column in self._TableLayouter__columns:
            column.effective_layout_width.max = max(
                column.effective_layout_width.min,
                column.effective_layout_width.max,
            )

            # Fill up every cell with its min width.
            column.calculated_width = column.effective_layout_width.min
            self._TableLayouter__available_width -= column.effective_layout_width.min

            # Count widths necessary for further allocations.
            preferred_type = column.effective_preferred_width.type_
            if preferred_type == PreferredWidthType.Auto:
                self._TableLayouter__auto_count += 1
                self._TableLayouter__total_auto_min += column.effective_layout_width.min
                self._TableLayouter__total_auto_max += column.effective_layout_width.max
            elif preferred_type == PreferredWidthType.Points:
                self._TableLayouter__fixed_count += 1
                self._TableLayouter__total_fixed_max += column.effective_layout_width.max
            elif preferred_type == PreferredWidthType.Percent:
                self._TableLayouter__percent_count += 1
                self._TableLayouter__total_percent += column.effective_preferred_width.value

    def reduce_auto(self) -> None:
        if self._TableLayouter__available_width < 0:
            width_to_reduce = 0.0

            for column in reversed(self._TableLayouter__columns):
                if column.effective_preferred_width.is_auto:
                    width_to_reduce += column.calculated_width - column.effective_layout_width.min

            for column in reversed(self._TableLayouter__columns):
                if not (width_to_reduce > 0):
                    break

                if column.effective_preferred_width.is_auto:
                    min_max_diff = column.calculated_width - column.effective_layout_width.min
                    reduction = self._TableLayouter__available_width * min_max_diff / width_to_reduce

                    column.calculated_width += reduction
                    self._TableLayouter__available_width -= reduction
                    width_to_reduce -= min_max_diff

                    if self._TableLayouter__available_width >= 0:
                        break

    def reduce_fixed(self) -> None:
        if self._TableLayouter__available_width < 0:
            width_to_reduce = 0.0

            for column in reversed(self._TableLayouter__columns):
                if column.effective_preferred_width.is_fixed:
                    width_to_reduce += column.calculated_width - column.effective_layout_width.min

            for column in reversed(self._TableLayouter__columns):
                if not (width_to_reduce > 0):
                    break

                if column.effective_preferred_width.is_fixed:
                    min_max_diff = column.calculated_width - column.effective_layout_width.min
                    reduction = self._TableLayouter__available_width * min_max_diff / width_to_reduce

                    column.calculated_width += reduction
                    self._TableLayouter__available_width -= reduction
                    width_to_reduce -= min_max_diff

                    if self._TableLayouter__available_width >= 0:
                        break

    def reduce_percent(self) -> None:
        if self._TableLayouter__available_width < 0:
            width_to_reduce = 0.0

            for column in reversed(self._TableLayouter__columns):
                if column.effective_preferred_width.is_percent:
                    width_to_reduce += column.calculated_width - column.effective_layout_width.min

            for column in reversed(self._TableLayouter__columns):
                if not (width_to_reduce > 0):
                    break

                if column.effective_preferred_width.is_percent:
                    min_max_diff = column.calculated_width - column.effective_layout_width.min
                    reduction = self._TableLayouter__available_width * min_max_diff / width_to_reduce

                    column.calculated_width += reduction
                    self._TableLayouter__available_width -= reduction
                    width_to_reduce -= min_max_diff

                    if self._TableLayouter__available_width >= 0:
                        break

    def round_widths_to_whole_twips(self) -> None:
        for column in self._TableLayouter__columns:
            # Conversion from points to twips implies rounding.
            rounded_width_in_twips = convertutilcore.point_to_twip(column.calculated_width)

            column.calculated_width = convertutilcore.twip_to_point(rounded_width_in_twips)

    def should_scale_columns(self) -> bool:
        result = True

        table = self._TableLayouter__table

        while table is not None:
            table_width = table.preferred_width

            if not table_width.is_fixed:
                container = self._TableLayouter__table.parent_node

                while (container is not None) and (container.node_type != NodeType.Cell):
                    container = container.parent_node

                table = None

                if (container is not None) and (container.node_type == NodeType.Cell):
                    cell = container
                    cell_width = cell.cell_format.preferred_width

                    if not cell_width.is_fixed:
                        if table_width.is_percent:
                            result = False
                        else:
                            if (extensions.get_horizontal_merge_span(cell) > 1) or cell.parent_table.preferred_width.is_auto:
                                result = False
                            else:
                                table = cell.parent_table
            else:
                table = None

        return result

    def spread_over_fixed(self) -> None:
        if (self._TableLayouter__available_width > 0) and (self._TableLayouter__fixed_count > 0):
            for column in self._TableLayouter__columns:
                preferred_width = column.effective_preferred_width

                if preferred_width.is_fixed:
                    new_width = _ieee_divide(
                        self._TableLayouter__available_width * column.effective_layout_width.max,
                        self._TableLayouter__total_fixed_max,
                    )

                    self._TableLayouter__available_width -= new_width
                    self._TableLayouter__total_fixed_max -= column.effective_layout_width.max
                    column.calculated_width += new_width

    def spread_over_percent(self) -> None:
        if (
            (self._TableLayouter__available_width > 0)
            and self._TableLayouter__has_percent
            and (self._TableLayouter__total_percent < 100)
        ):
            for column in self._TableLayouter__columns:
                preferred_width = column.effective_preferred_width

                if preferred_width.is_percent:
                    new_width = _ieee_divide(
                        self._TableLayouter__available_width * preferred_width.value,
                        self._TableLayouter__total_percent,
                    )

                    self._TableLayouter__available_width -= new_width
                    self._TableLayouter__total_percent -= preferred_width.value
                    column.calculated_width += new_width

                    if (self._TableLayouter__available_width == 0) or (self._TableLayouter__total_percent == 0):
                        break

    def spread_over_remainder(self) -> None:
        if self._TableLayouter__available_width > 0:
            columns_total = len(self._TableLayouter__columns)
            column_index = columns_total

            while column_index > 0:
                column_index -= 1
                new_width = self._TableLayouter__available_width / columns_total
                self._TableLayouter__available_width -= new_width
                columns_total -= 1

                self._TableLayouter__columns[column_index].calculated_width += new_width