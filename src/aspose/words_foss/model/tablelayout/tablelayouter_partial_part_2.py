from __future__ import annotations

from functools import cmp_to_key
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tablelayout.column import Column
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tablelayout.extensions import get_horizontal_merge_span
    from aspose.words_foss.model.tablelayout.extensions import get_padding_and_border_width
    from aspose.words_foss.model.tablelayout.layoutwidth import LayoutWidth
    from aspose.words_foss.model.tablelayout.paragraphmeasurer import ParagraphMeasurer
    from aspose.words_foss.model.tablelayout.spancell import SpanCell
    from aspose.words_foss.model.tablelayout.spancomparer import SpanComparer
    from aspose.words_foss.model.tablelayout.spancontext import SpanContext
else:
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    Column = _lazy_import(globals(), 'Column', 'aspose.words_foss.model.tablelayout.column', 'Column')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    get_horizontal_merge_span = _lazy_import(globals(), 'get_horizontal_merge_span', 'aspose.words_foss.model.tablelayout.extensions', 'get_horizontal_merge_span')
    get_padding_and_border_width = _lazy_import(globals(), 'get_padding_and_border_width', 'aspose.words_foss.model.tablelayout.extensions', 'get_padding_and_border_width')
    LayoutWidth = _lazy_import(globals(), 'LayoutWidth', 'aspose.words_foss.model.tablelayout.layoutwidth', 'LayoutWidth')
    ParagraphMeasurer = _lazy_import(globals(), 'ParagraphMeasurer', 'aspose.words_foss.model.tablelayout.paragraphmeasurer', 'ParagraphMeasurer')
    SpanCell = _lazy_import(globals(), 'SpanCell', 'aspose.words_foss.model.tablelayout.spancell', 'SpanCell')
    SpanComparer = _lazy_import(globals(), 'SpanComparer', 'aspose.words_foss.model.tablelayout.spancomparer', 'SpanComparer')
    SpanContext = _lazy_import(globals(), 'SpanContext', 'aspose.words_foss.model.tablelayout.spancontext', 'SpanContext')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.nodes.node import Node


class TableLayouter_partial_part_2:
    def adjust_column_max_width(self, context: SpanContext) -> None:
        if not context.cell_preferred_width.is_percent:
            if context.cell_layout_width.max > context.span_layout_width.max:
                column_index = context.span_index
                while column_index < context.last_column_index and context.span_layout_width.max > 0:
                    column = self._TableLayouter__columns[column_index]

                    new_width = max(
                        column.effective_layout_width.max,
                        context.cell_layout_width.max * column.effective_layout_width.max / context.span_layout_width.max,
                    )

                    context.span_layout_width.max -= column.effective_layout_width.max
                    context.cell_layout_width.max -= new_width

                    column.effective_layout_width.max = new_width
                    column_index += 1
        else:
            for column_index in range(context.span_index, context.last_column_index):
                column = self._TableLayouter__columns[column_index]

                column.layout_width.max = max(column.layout_width.min, column.layout_width.max)

    def adjust_table_max_width(self, context: SpanContext) -> None:
        if context.cell_preferred_width.is_percent:
            if context.total_percent > context.cell_preferred_width.value or context.all_columns_are_percent:
                # Can't satisfy this condition, treat as auto.
                context.cell_preferred_width = PreferredWidth.Auto
            else:
                span_max_width = max(context.span_layout_width.max, context.cell_layout_width.max)
                self._TableLayouter__span_max_width = max(
                    self._TableLayouter__span_max_width,
                    span_max_width * 100 / context.cell_preferred_width.value,
                )

                # All non percent columns in the span get percent values to sum up correctly.

                percent_missing = context.cell_preferred_width.value - context.total_percent
                total_width = 0.0

                for column_index in range(context.span_index, context.last_column_index):
                    column = self._TableLayouter__columns[column_index]

                    if not column.preferred_width.is_percent:
                        total_width += column.effective_layout_width.max

                column_index = context.span_index
                while column_index < context.last_column_index and total_width > 0:
                    column = self._TableLayouter__columns[column_index]

                    if not column.preferred_width.is_percent:
                        percent = int(percent_missing * column.effective_layout_width.max / total_width)

                        total_width -= column.effective_layout_width.max
                        percent_missing -= percent

                        if percent > 0:
                            column.effective_preferred_width = PreferredWidth.from_percent_safe(percent)
                        else:
                            column.effective_preferred_width = PreferredWidth.Auto
                    column_index += 1

    def calculate_cell_layout_width(self, cell: Cell) -> LayoutWidth:
        layout_width = LayoutWidth()

        for childNode in cell.get_child_nodes(NodeType.Any, False):
            self.calculate_child_node(childNode, layout_width)

        layout_width.max = max(layout_width.min, layout_width.max)

        cell_preferred_width = cell.cell_format.preferred_width

        if cell_preferred_width.is_fixed and cell_preferred_width.is_positive:
            layout_width.max = max(layout_width.min, cell_preferred_width.value)

        layout_width.add(get_padding_and_border_width(cell))

        return layout_width

    def calculate_child_node(self, childNode: Node, layoutWidth: LayoutWidth) -> None:
        from aspose.words_foss.model.tablelayout.tablelayouter import TableLayouter

        node_type = childNode.node_type

        if node_type == NodeType.Paragraph:
            layoutWidth.update(self._TableLayouter__paragraph_measurer.get_layout_width(childNode))
        elif node_type == NodeType.Table:
            table = childNode
            layouter = TableLayouter(table, True)
            new_layout_width = layouter.do_layout()
            layoutWidth.update(new_layout_width)
            self._TableLayouter__nested_tables.append(table)
        elif node_type == NodeType.StructuredDocumentTag:
            sdt = childNode
            # NextNonMarkupNodeLimited may go out of parent node if the parent is SDT.
            node = sdt.first_non_markup_descendant
            while node is not None and node.is_ancestor_node(sdt):
                self.calculate_child_node(node, layoutWidth)
                node = node.next_non_markup_node_limited
        else:
            # Skip other types of nodes (should not actually exist).
            pass

    def calculate_column_layout_widths(self) -> None:
        from aspose.words_foss.model.tablelayout.tablelayouter import TableLayouter

        for columnIndex in range(len(self._TableLayouter__columns)):
            column = self._TableLayouter__columns[columnIndex]

            for rowIndex in range(self._TableLayouter__table.rows.count):
                cell = TableLayouter.get_cell_using_grid_spans(self._TableLayouter__table, columnIndex, rowIndex)

                if cell is None:
                    continue

                cell_format = cell.cell_format

                # Don't waste time.
                if cell_format.vertical_merge == CellMerge.Previous:
                    continue

                horizontal_merge = cell_format.horizontal_merge

                if horizontal_merge == CellMerge.None_ or horizontal_merge == CellMerge.First:
                    column.ensure_column_has_layout_width()

                    if get_horizontal_merge_span(cell) > 1:
                        self.contribute_merged_cell(cell, columnIndex)
                    else:
                        self.contribute_non_merged_cell(cell, column)
                elif horizontal_merge == CellMerge.Previous:
                    # Skip these cells.
                    continue
                else:
                    raise InvalidOperationException("Unknown cell merge.")

            if (
                column.preferred_width.is_fixed
                and column.layout_width.max > column.preferred_width.value
                and self._TableLayouter__fixed_contributor is not self._TableLayouter__max_contributor
            ):
                column.preferred_width = PreferredWidth.Auto
                self._TableLayouter__fixed_contributor = None

            column.layout_width.max = max(column.layout_width.min, column.layout_width.max)

    def calculate_effective_width(self) -> None:
        self.prepare_to_calculate_effective_width()

        for cellIndex in range(len(self._TableLayouter__span_cells)):
            context = SpanContext()

            span_cell = self._TableLayouter__span_cells[cellIndex]
            cell = span_cell.cell

            context.span = span_cell.span
            context.span_index = span_cell.column_index
            context.last_column_index = context.span_index

            context.cell_preferred_width = cell.cell_format.preferred_width

            if not context.cell_preferred_width.is_positive:
                context.cell_preferred_width = PreferredWidth.Auto

            context.cell_layout_width = self.calculate_cell_layout_width(cell)

            # These 2 should be disabled when spacing is handled by the Extensions method correctly:
            context.cell_layout_width.min += self._TableLayouter__table.cell_spacing
            context.cell_layout_width.max += self._TableLayouter__table.cell_spacing

            context.span_layout_width = LayoutWidth()

            self.collect_span_information(context)
            self.adjust_table_max_width(context)
            self.satisfy_span_cell_layout_width(context)
            self.adjust_column_max_width(context)

    def calculate_layout_widths(self) -> None:
        if not self._TableLayouter__are_layout_widths_dirty:
            return

        self.initialize_layout()
        self.calculate_column_layout_widths()
        self.calculate_effective_width()
        # Cell spacing is not added to the effective widths of the columns here,
        # to preserve the original behavior of the legacy table layouter.
        self.calculate_table_layout_width()

        self._TableLayouter__are_layout_widths_dirty = False

    def collect_span_information(self, context: SpanContext) -> None:
        while context.last_column_index < len(self._TableLayouter__columns) and context.span > 0:
            last_column = self._TableLayouter__columns[context.last_column_index]

            preferred_type = last_column.preferred_width.type_

            if preferred_type == PreferredWidthType.Auto:
                context.has_auto = True
                context.all_columns_are_fixed = False
                context.all_columns_are_percent = False

                last_column.effective_preferred_width = PreferredWidth.Auto
            elif preferred_type == PreferredWidthType.Points:
                if last_column.preferred_width.is_positive:
                    context.total_fixed += last_column.preferred_width.value
                    context.all_columns_are_percent = False
                else:
                    context.has_auto = True
                    context.all_columns_are_fixed = False
                    context.all_columns_are_percent = False

                    last_column.effective_preferred_width = PreferredWidth.Auto
            elif preferred_type == PreferredWidthType.Percent:
                context.total_percent += last_column.preferred_width.value
                context.all_columns_are_fixed = False
            else:
                raise InvalidOperationException("Unknown length type.")

            context.span_layout_width.min += last_column.effective_layout_width.min
            context.span_layout_width.max += last_column.effective_layout_width.max

            # These 2 should be disabled if Extensions class method returning the correct spacing are used :
            context.cell_layout_width.min -= self._TableLayouter__table.cell_spacing
            context.cell_layout_width.max -= self._TableLayouter__table.cell_spacing

            context.span -= 1
            context.last_column_index += 1

    def contribute_merged_cell(self, cell: Cell, columnIndex: int) -> None:
        self._TableLayouter__span_cells.append(SpanCell(cell, columnIndex))

    def contribute_non_merged_cell(self, cell: Cell, column: Column) -> None:
        cell_layout_width = self.calculate_cell_layout_width(cell)

        if cell_layout_width.max > column.layout_width.max:
            self._TableLayouter__max_contributor = cell

        column.layout_width.update(cell_layout_width)

        cell_preferred_width = cell.cell_format.preferred_width
        preferred_type = cell_preferred_width.type_

        if preferred_type == PreferredWidthType.Points:
            if cell_preferred_width.is_positive and not column.preferred_width.is_percent:
                total_cell_width = (
                    cell_preferred_width.value
                    + cell.cell_format.left_padding
                    + cell.cell_format.right_padding
                )

                if column.preferred_width.is_fixed:
                    if (total_cell_width > column.preferred_width.value) or (
                        total_cell_width > column.preferred_width.value
                        and cell is self._TableLayouter__max_contributor
                    ):
                        column.preferred_width = PreferredWidth.from_points_safe(total_cell_width)
                        self._TableLayouter__fixed_contributor = cell
                else:
                    column.preferred_width = PreferredWidth.from_points_safe(total_cell_width)
                    self._TableLayouter__fixed_contributor = cell
        elif preferred_type == PreferredWidthType.Percent:
            self._TableLayouter__has_percent = True

            if cell_preferred_width.is_positive and (
                not column.preferred_width.is_percent
                or cell_preferred_width.value > column.preferred_width.value
            ):
                column.preferred_width = PreferredWidth.from_percent_safe(cell_preferred_width.value)

    def do_layout(self) -> LayoutWidth:
        # We should not update cell widths if the table AutoFit is disabled.
        # But we must do this, because it collects nested tables and nested tables might have AutoFit enabled and they need to be resized.
        self.calculate_layout_widths()

        # Do not resize (and do not have to perform further calculations) for tables that have AutoFit off.
        if self._TableLayouter__table.allow_auto_fit:
            self.calculate_table_container_width()
            self.calculate_table_specified_width()
            self.calculate_resulting_widths()

            self.set_cell_widths()

        # The top-level cascade layout update covers the nested tables, so their own updates are suppressed.
        if not self._TableLayouter__suppress_nested_tables_updates:
            # We must do this because nested tables might have AutoFit enabled and need to be resized.
            self.process_nested_tables()

        return self._TableLayouter__table_layout_width

    def initialize_layout(self) -> None:
        self._TableLayouter__paragraph_measurer = ParagraphMeasurer()

        self._TableLayouter__span_cells = []
        self._TableLayouter__nested_tables = []

        self._TableLayouter__fixed_contributor = None
        self._TableLayouter__max_contributor = None

        self._TableLayouter__has_percent = False

        self._TableLayouter__table_layout_width = LayoutWidth()

        self._TableLayouter__auto_count = 0
        self._TableLayouter__fixed_count = 0
        self._TableLayouter__percent_count = 0

        # Create an array of columns.
        self._TableLayouter__columns = [
            Column() for _ in range(self._TableLayouter__table.get_column_count())
        ]

    def prepare_to_calculate_effective_width(self) -> None:
        self._TableLayouter__span_max_width = 0.0

        comparer = SpanComparer()
        self._TableLayouter__span_cells.sort(key=cmp_to_key(comparer.compare))

        for columnIndex in range(len(self._TableLayouter__columns)):
            self._TableLayouter__columns[columnIndex].initialize_effective_width()

    def process_nested_tables(self) -> None:
        for tableIndex in range(len(self._TableLayouter__nested_tables)):
            table = self._TableLayouter__nested_tables[tableIndex]
            table.update_layout()

    def satisfy_span_cell_layout_width(self, context: SpanContext) -> None:
        if context.cell_layout_width.min > context.span_layout_width.min:
            if context.all_columns_are_fixed:
                column_index = context.span_index
                while column_index < context.last_column_index and context.total_fixed > 0:
                    column = self._TableLayouter__columns[column_index]

                    new_width = max(
                        column.effective_layout_width.min,
                        context.cell_layout_width.min * column.preferred_width.value / context.total_fixed,
                    )

                    context.total_fixed -= column.preferred_width.value
                    context.cell_layout_width.min -= new_width

                    column.effective_layout_width.min = new_width
                    column_index += 1
            else:
                min_width = context.span_layout_width.min
                max_width = context.span_layout_width.max

                column_index = context.span_index
                while column_index < context.last_column_index and max_width > 0:
                    column = self._TableLayouter__columns[column_index]

                    if (
                        column.preferred_width.is_fixed
                        and context.has_auto
                        and context.total_fixed <= context.cell_layout_width.min
                    ):
                        new_width = max(column.effective_layout_width.min, column.preferred_width.value)

                        context.total_fixed -= column.preferred_width.value
                        min_width -= column.effective_layout_width.min
                        max_width -= column.effective_layout_width.max
                        context.cell_layout_width.min -= new_width

                        column.effective_layout_width.min = new_width
                    column_index += 1

                column_index = context.span_index
                while (
                    column_index < context.last_column_index
                    and min_width < context.cell_layout_width.min
                    and max_width > 0
                ):
                    column = self._TableLayouter__columns[column_index]

                    if not (
                        column.preferred_width.is_fixed
                        and context.has_auto
                        and context.total_fixed <= context.cell_layout_width.min
                    ):
                        new_width = max(
                            column.effective_layout_width.min,
                            context.cell_layout_width.min * column.effective_layout_width.max / max_width,
                        )

                        new_width = min(
                            new_width,
                            column.effective_layout_width.min + (context.cell_layout_width.min - min_width),
                        )

                        min_width -= column.effective_layout_width.min
                        max_width -= column.effective_layout_width.max
                        context.cell_layout_width.min -= new_width

                        column.effective_layout_width.min = new_width
                    column_index += 1