from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.borders.shading import Shading
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from aspose.words_foss.model.styles.conditionalstylecollection import ConditionalStyleCollection
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    ConditionalStyleCollection = _lazy_import(globals(), 'ConditionalStyleCollection', 'aspose.words_foss.model.styles.conditionalstylecollection', 'ConditionalStyleCollection')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.styles.tablestyle import TableStyle


class TableStyle_partial_part_1:

    def add_conditional_style(self, conditionalStyle: ConditionalStyle) -> None:
        if not self.conditional_styles.contains_table_style_override(conditionalStyle.override_type):
            self.conditional_styles.add(conditionalStyle)

    @property
    def alignment(self) -> TableAlignment:
        return TableAlignment(self.fetch_row_attr(tableattr.Alignment))

    @alignment.setter
    def alignment(self, value: TableAlignment) -> None:
        # Word stores the attribute in tblPr and trPr.
        self._TableStyle__row_pr.set_attr(tableattr.Alignment, value)
        self._TableStyle__table_pr.set_attr(tableattr.Alignment, value)

    @property
    def allow_break_across_pages(self) -> bool:
        return bool(self.fetch_row_attr(tableattr.AllowBreakAcrossPages))

    @allow_break_across_pages.setter
    def allow_break_across_pages(self, value: bool) -> None:
        self._TableStyle__row_pr.set_attr(tableattr.AllowBreakAcrossPages, value)
        # Word stores the attribute in trPr.
        self._TableStyle__table_pr.remove(tableattr.AllowBreakAcrossPages)

    @property
    def bottom_padding(self) -> float:
        return self.fetch_padding(tableattr.BottomPadding, cellattr.BottomPadding)

    @bottom_padding.setter
    def bottom_padding(self, value: float) -> None:
        self._TableStyle__table_pr.set_attr(
            tableattr.BottomPadding, convertutilcore.point_to_twip(value))

    @property
    def cell_pr(self) -> CellPr:
        return self._TableStyle__cell_pr

    @cell_pr.setter
    def cell_pr(self, value: CellPr) -> None:
        self._TableStyle__cell_pr = value

    @property
    def cell_spacing(self) -> float:
        preferred_width = self.fetch_row_attr(tableattr.CellSpacing)
        return convertutilcore.twip_to_point(preferred_width.value_raw)

    @cell_spacing.setter
    def cell_spacing(self, value: float) -> None:
        # Word stores the attribute in tblPr and trPr.
        self._TableStyle__row_pr.set_attr(
            tableattr.CellSpacing, PreferredWidth.from_points_safe(value))
        self._TableStyle__table_pr.set_attr(
            tableattr.CellSpacing, PreferredWidth.from_points_safe(value))

    def clear_conditional_styles(self) -> None:
        if self._TableStyle__conditional_styles is not None:
            self._TableStyle__conditional_styles.clear()

    def clone(self) -> Style:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        lhs = Style.clone(self)  # base.Clone()
        TableStyle.clone_properties(self, lhs)
        return lhs

    @staticmethod
    def clone_properties(src: TableStyle, dst: TableStyle) -> None:
        if src.table_pr is not None:
            dst._TableStyle__table_pr = attrcollectionextension.clone(src.table_pr)

        if src.row_pr is not None:
            dst.row_pr = attrcollectionextension.clone(src.row_pr)

        if src.cell_pr is not None:
            dst.cell_pr = attrcollectionextension.clone(src.cell_pr)

        if src._TableStyle__conditional_styles is not None:
            dst._TableStyle__conditional_styles = ConditionalStyleCollection(dst)
            for conditional_style in src._TableStyle__conditional_styles.defined_styles:
                dst.conditional_styles.add(conditional_style.clone())

    @property
    def column_stripe(self) -> int:
        return int(self.fetch_row_attr(tableattr.StyleColBandSize))

    @column_stripe.setter
    def column_stripe(self, value: int) -> None:
        self._TableStyle__table_pr.set_attr(tableattr.StyleColBandSize, value)
        # Word stores the attribute in tblPr.
        self._TableStyle__row_pr.remove(tableattr.StyleColBandSize)

    @property
    def conditional_styles(self) -> ConditionalStyleCollection:
        if self._TableStyle__conditional_styles is None:
            self._TableStyle__conditional_styles = ConditionalStyleCollection(self)
        return self._TableStyle__conditional_styles

    def expand_row_pr(self, dstRowPr: TablePr) -> None:
        base_style = self.get_base_style()
        if base_style is not None:
            base_style.expand_row_pr(dstRowPr)

        if self._TableStyle__row_pr is not None:
            self._TableStyle__row_pr.expand_to(dstRowPr)

    def expand_table_pr(self, dstTablePr: TablePr) -> None:
        base_style = self.get_base_style()
        if base_style is not None:
            base_style.expand_table_pr(dstTablePr)

        if self._TableStyle__table_pr is not None:
            self._TableStyle__table_pr.expand_to(dstTablePr)

    def fetch_cell_attr(self, key: int) -> object:
        value = self._TableStyle__cell_pr[key]
        return value if value is not None else self.fetch_inherited_cell_attr(key)

    def fetch_inherited_border_attr(self, key: int) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        base_style = self.get_base_style()
        if isinstance(base_style, TableStyle):
            value = base_style.get_direct_border_attr(key)
            if value is not None:
                return value

            return base_style.fetch_inherited_border_attr(key)

        return TablePr.fetch_default_attr(key)

    def fetch_inherited_cell_attr(self, key: int) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        base_style = self.get_base_style()
        if isinstance(base_style, TableStyle):
            return base_style.fetch_cell_attr(key)

        return CellPr.fetch_default_attr(key)

    def fetch_inherited_row_attr(self, key: int) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        base_style = self.get_base_style()
        if isinstance(base_style, TableStyle):
            return base_style.fetch_row_attr(key)

        return TablePr.fetch_default_attr(key)

    def fetch_inherited_shading_attr(self, key: int) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        base_style = self.get_base_style()
        if isinstance(base_style, TableStyle):
            value = base_style.cell_pr[key]
            if value is not None:
                return value

            return base_style.fetch_inherited_shading_attr(key)

        return CellPr.fetch_default_attr(key)

    def fetch_padding(self, tablePaddingAttr: int, cellPaddingAttr: int) -> float:
        table_value = int(self.fetch_row_attr(tablePaddingAttr))
        if table_value != 0:
            return convertutilcore.twip_to_point(table_value)

        return convertutilcore.twip_to_point(int(self.fetch_cell_attr(cellPaddingAttr)))

    def fetch_row_attr(self, key: int) -> object:
        value = self.get_direct_row_attr(key)
        return value if value is not None else self.fetch_inherited_row_attr(key)

    def get_direct_border_attr(self, key: int) -> object:
        return self._TableStyle__table_pr[key]

    def get_direct_row_attr(self, key: int) -> object:
        # WORDSNET-12776
        # At the moment we don't have interface to get value from TablePr. And we use
        # IRowAttrSource to get values from TablePr. RowPr is added to get all style attributes.
        value = self._TableStyle__row_pr[key]
        return value if value is not None else self._TableStyle__table_pr[key]

    def get_expanded_row_pr(self) -> TablePr:
        dst_row_pr = TablePr()
        self.expand_row_pr(dst_row_pr)
        return dst_row_pr

    def get_expanded_table_pr(self) -> TablePr:
        dst_table_pr = TablePr()
        self.expand_table_pr(dst_table_pr)
        return dst_table_pr

    @property
    def has_conditional_formatting(self) -> bool:
        if self._TableStyle__conditional_styles is not None:
            for conditional_style in self._TableStyle__conditional_styles.defined_styles:
                if conditional_style.has_formatting:
                    return True

        return False

    def has_formatting(self) -> bool:
        if Style.has_formatting(self):
            return True

        if self._TableStyle__table_pr.count > 0:
            return True
        if self._TableStyle__row_pr.count > 0:
            return True
        if self._TableStyle__cell_pr.count > 0:
            return True

        if self.has_conditional_formatting:
            return True

        return False

    @property
    def left_indent(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_row_attr(tableattr.LeftIndent)))

    @left_indent.setter
    def left_indent(self, value: float) -> None:
        self._TableStyle__table_pr.set_attr(
            tableattr.LeftIndent, convertutilcore.point_to_twip(value))
        # Word stores the attribute in tblPr.
        self._TableStyle__row_pr.remove(tableattr.LeftIndent)

    @property
    def left_padding(self) -> float:
        return self.fetch_padding(tableattr.LeftPadding, cellattr.LeftPadding)

    @left_padding.setter
    def left_padding(self, value: float) -> None:
        self._TableStyle__table_pr.set_attr(
            tableattr.LeftPadding, convertutilcore.point_to_twip(value))

    def next_conditional_style(self, conditionalStyle: ConditionalStyle) -> ConditionalStyle:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        fetch_order = TableStyle._TableStyle__fetch_order
        start_from = 0
        if conditionalStyle is not None:
            override_type = conditionalStyle.override_type
            index = fetch_order.index(override_type) if override_type in fetch_order else -1
            start_from = index + 1

        styles = self.conditional_styles
        # Look for first occurred item in fetch order.
        for i in range(start_from, len(fetch_order)):
            if styles.contains_table_style_override(fetch_order[i]):
                return styles[fetch_order[i]]

        return None

    def next_table_style_pr_desc(self, tableStylePr: ConditionalStyle) -> ConditionalStyle:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        fetch_order_desc = TableStyle._TableStyle__fetch_order_desc
        start_from = 0
        if tableStylePr is not None:
            override_type = tableStylePr.override_type
            index = fetch_order_desc.index(override_type) if override_type in fetch_order_desc else -1
            start_from = index + 1

        styles = self.conditional_styles
        # Look for first occurred item in fetch order.
        for i in range(start_from, len(fetch_order_desc)):
            if styles.contains_table_style_override(fetch_order_desc[i]):
                return styles[fetch_order_desc[i]]

        return None

    @property
    def right_padding(self) -> float:
        return self.fetch_padding(tableattr.RightPadding, cellattr.RightPadding)

    @right_padding.setter
    def right_padding(self, value: float) -> None:
        self._TableStyle__table_pr.set_attr(
            tableattr.RightPadding, convertutilcore.point_to_twip(value))

    @property
    def row_pr(self) -> TablePr:
        return self._TableStyle__row_pr

    @row_pr.setter
    def row_pr(self, value: TablePr) -> None:
        self._TableStyle__row_pr = value

    @property
    def row_stripe(self) -> int:
        return int(self.fetch_row_attr(tableattr.StyleRowBandSize))

    @row_stripe.setter
    def row_stripe(self, value: int) -> None:
        self._TableStyle__table_pr.set_attr(tableattr.StyleRowBandSize, value)
        # Word stores the attribute in tblPr.
        self._TableStyle__row_pr.remove(tableattr.StyleRowBandSize)

    @property
    def shading(self) -> Shading:
        shading = self._TableStyle__cell_pr[cellattr.Shading]
        if shading is None:
            parent = self
            shading = Shading(parent, cellattr.Shading)
            self._TableStyle__cell_pr.set_attr(cellattr.Shading, shading)
        return shading

    @property
    def top_padding(self) -> float:
        return self.fetch_padding(tableattr.TopPadding, cellattr.TopPadding)

    @top_padding.setter
    def top_padding(self, value: float) -> None:
        self._TableStyle__table_pr.set_attr(
            tableattr.TopPadding, convertutilcore.point_to_twip(value))

    @property
    def vertical_alignment(self) -> CellVerticalAlignment:
        return CellVerticalAlignment(self.fetch_cell_attr(cellattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: CellVerticalAlignment) -> None:
        self._TableStyle__cell_pr.set_attr(cellattr.VerticalAlignment, value)