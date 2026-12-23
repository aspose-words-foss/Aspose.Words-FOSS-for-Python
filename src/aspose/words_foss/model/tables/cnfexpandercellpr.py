from __future__ import annotations
from aspose.words_foss.model.formatting.cellattr import BorderBottom, BorderHorizontal, BorderLeft, BorderRight, BorderTop, BorderVertical
from aspose.words_foss.model.tables.cnfexpanderbase import CnfExpanderBase
from aspose.words_foss.model.formatting.iexpandedattrsaver import IExpandedAttrSaver
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
else:
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')


class CnfExpanderCellPr(CnfExpanderBase, IExpandedAttrSaver):
    def __init__(self) -> None:
        super().__init__()
        self.__type: TableStyleOverrideType = TableStyleOverrideType.None_

    def do_expand(self, type: TableStyleOverrideType) -> None:
        conditional_style = self._mother.get_conditional_style(type)
        if conditional_style is None or not conditional_style.has_cell_formatting:
            return

        self.__type = type
        conditional_style.cell_pr.expand_to(self._dst_attrs, self)

    def expand_inside_and_outside_borders(self, key: int, value: object, keyInside: int, keyFirst: int, keyLast: int, isFirst: bool, isLast: bool) -> bool:
        if key == keyFirst:
            # The left border should only be stored in the first cell.
            if isFirst:
                self._dst_attrs[keyFirst] = value

            return True
        elif key == keyLast:
            # The right border should only be stored in the last cell.
            if isLast:
                self._dst_attrs[keyLast] = value

            return True
        elif key == keyInside:
            # The inside vertical border should become a left and/or right border.
            # If we use it for both left and right, we need to clone it.
            is_need_clone = False

            if not isLast:
                self._dst_attrs[keyLast] = value
                is_need_clone = True

            if not isFirst:
                left_border = value.clone() if is_need_clone else value
                self._dst_attrs[keyFirst] = left_border

            return True
        else:
            return False

    def expand_inside_horizontal(self, key: int, value: object) -> bool:
        return self.expand_inside_and_outside_borders(
            key,
            value,
            BorderHorizontal,
            BorderTop,
            BorderBottom,
            self._mother.is_first_row,
            self._mother.is_last_row,
        )

    def expand_vertical_borders(self, key: int, value: object) -> bool:
        return self.expand_inside_and_outside_borders(
            key,
            value,
            BorderVertical,
            BorderLeft,
            BorderRight,
            self._mother.is_first_col,
            self._mother.is_last_col,
        )

    def save(self, dstAttrs: AttrCollection, key: int, value: object) -> None:
        mtype = self.__type
        if mtype in (TableStyleOverrideType.FirstRow, TableStyleOverrideType.LastRow):
            if self.expand_vertical_borders(key, value):
                return
        elif mtype in (TableStyleOverrideType.FirstColumn, TableStyleOverrideType.LastColumn):
            if self.expand_inside_horizontal(key, value):
                return
        elif mtype in (TableStyleOverrideType.OddRowBanding, TableStyleOverrideType.EvenRowBanding):
            done = self.expand_vertical_borders(key, value)

            # Expand horizontal borders for wide row bands.
            if not done and self._mother.row_band_size > 1:
                done = self.expand_inside_and_outside_borders(
                    key,
                    value,
                    BorderHorizontal,
                    BorderTop,
                    BorderBottom,
                    self._mother.is_first_row_in_band,
                    self._mother.is_last_row_in_band,
                )

            if done:
                return
        elif mtype in (TableStyleOverrideType.OddColumnBanding, TableStyleOverrideType.EvenColumnBanding):
            done = self.expand_inside_horizontal(key, value)

            # Expand vertical borders for wide column bands.
            if not done and self._mother.col_band_size > 1:
                done = self.expand_inside_and_outside_borders(
                    key,
                    value,
                    BorderVertical,
                    BorderLeft,
                    BorderRight,
                    self._mother.is_first_col_in_band,
                    self._mother.is_last_col_in_band,
                )

            if done:
                return

        self._dst_attrs[key] = value