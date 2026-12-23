from __future__ import annotations

from typing import overload

from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.collections import SortedList
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.styles.attrcollectiontype import AttrCollectionType
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
    from aspose.words_foss.model.formatting import cellattr
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    AttrCollectionType = _lazy_import(globals(), 'AttrCollectionType', 'aspose.words_foss.model.styles.attrcollectiontype', 'AttrCollectionType')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')


class ConditionalStyle_partial_part_1:

    @property
    def bottom_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.get_cell_attr(cellattr.BottomPadding)))

    @bottom_padding.setter
    def bottom_padding(self, value: float) -> None:
        self.cell_pr.set_attr(cellattr.BottomPadding, convertutilcore.point_to_twip(value))

    def clear_formatting(self) -> None:
        if self._ConditionalStyle__para_pr is not None:
            self._ConditionalStyle__para_pr.clear()
        if self._ConditionalStyle__run_pr is not None:
            self._ConditionalStyle__run_pr.clear()
        if self._ConditionalStyle__table_pr is not None:
            self._ConditionalStyle__table_pr.clear()
        if self._ConditionalStyle__row_pr is not None:
            self._ConditionalStyle__row_pr.clear()
        if self._ConditionalStyle__cell_pr is not None:
            self._ConditionalStyle__cell_pr.clear()

    def clear_para_attrs(self) -> None:
        if self._ConditionalStyle__para_pr is not None:
            self._ConditionalStyle__para_pr.clear()

    def clear_run_attrs(self) -> None:
        if self._ConditionalStyle__run_pr is not None:
            self._ConditionalStyle__run_pr.clear()

    def fetch_inherited_border_attr(self, key: int) -> object:
        value = self.get_inherited_conditional_style_attr(AttrCollectionType.CellPr, key)
        if value is not None:
            return value
        # Not taken from table borders like in VBA.
        return CellPr.fetch_default_attr(key)

    def fetch_inherited_cell_attr(self, key: int) -> object:
        value = self.get_inherited_conditional_style_attr(AttrCollectionType.CellPr, key)
        if value is not None:
            return value
        return self._ConditionalStyle__parent_style.fetch_cell_attr(key)

    def fetch_inherited_para_attr(self, key: int) -> object:
        value = self.get_inherited_conditional_style_attr(AttrCollectionType.ParaPr, key)
        if value is not None:
            return value
        parent = self._ConditionalStyle__parent_style
        value = parent.get_para_attr(key, RevisionsView.Original)
        if value is not None:
            return value
        return parent.styles.default_para_pr.fetch_attr(key)

    def fetch_inherited_run_attr(self, key: int) -> object:
        value = self.get_inherited_conditional_style_attr(AttrCollectionType.RunPr, key)
        if value is not None:
            return value
        return self._ConditionalStyle__parent_style.get_font_attr(key, True)

    def fetch_inherited_shading_attr(self, key: int) -> object:
        return self.fetch_inherited_cell_attr(key)

    def fetch_para_attr(self, key: int) -> object:
        para_pr = self._ConditionalStyle__para_pr
        value = None if para_pr is None else para_pr[key]
        if value is not None:
            return value
        return self.fetch_inherited_para_attr(key)

    def get_cell_attr(self, key: int) -> object:
        cell_pr = self._ConditionalStyle__cell_pr
        if cell_pr is not None:
            value = cell_pr[key]
            if value is not None:
                return value
        return self.fetch_inherited_cell_attr(key)

    def get_collection(self, type: AttrCollectionType) -> WordAttrCollection:
        if type == AttrCollectionType.RunPr:
            return self._ConditionalStyle__run_pr
        if type == AttrCollectionType.ParaPr:
            return self._ConditionalStyle__para_pr
        if type == AttrCollectionType.CellPr:
            return self._ConditionalStyle__cell_pr
        raise InvalidOperationException("Unexpected AttrCollectionType value.")

    def get_direct_border_attr(self, key: int) -> object:
        cell_pr = self._ConditionalStyle__cell_pr
        if cell_pr is None:
            return None
        return cell_pr[key]

    @overload
    def get_direct_para_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        para_pr = self._ConditionalStyle__para_pr
        if para_pr is None:
            return None
        if revisionsView is ...:
            return para_pr.get_direct_attr(key)
        return para_pr.get_direct_attr(key, revisionsView)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.get_direct_run_attr(key, RevisionsView.Original)
        run_pr = self._ConditionalStyle__run_pr
        if run_pr is None:
            return None
        return run_pr.get_direct_attr(key, revisionsView)

    def get_inherited_conditional_style_attr(self, type: AttrCollectionType, key: int) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        style = self._ConditionalStyle__parent_style
        while True:
            style = style.get_base_style()
            if not isinstance(style, TableStyle):
                break
            if not style.conditional_styles.contains_table_style_override(self._ConditionalStyle__override_type):
                continue
            collection = style.conditional_styles[self._ConditionalStyle__override_type].get_collection(type)
            if collection is None:
                continue
            value = collection[key]
            if value is not None:
                return value
        return None

    @property
    def left_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.get_cell_attr(cellattr.LeftPadding)))

    @left_padding.setter
    def left_padding(self, value: float) -> None:
        self.cell_pr.set_attr(cellattr.LeftPadding, convertutilcore.point_to_twip(value))

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return CellPr.PossibleBorderKeys

    def remove_para_attr(self, key: int) -> None:
        if self._ConditionalStyle__para_pr is not None:
            self._ConditionalStyle__para_pr.remove(key)

    def remove_run_attr(self, key: int) -> None:
        if self._ConditionalStyle__run_pr is not None:
            self._ConditionalStyle__run_pr.remove(key)

    @property
    def right_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.get_cell_attr(cellattr.RightPadding)))

    @right_padding.setter
    def right_padding(self, value: float) -> None:
        self.cell_pr.set_attr(cellattr.RightPadding, convertutilcore.point_to_twip(value))

    def set_border_attr(self, key: int, value: object) -> None:
        self.cell_pr.set_attr(key, value)

    def set_para_attr(self, key: int, value: object) -> None:
        self.para_pr.set_attr(key, value)

    def set_run_attr(self, key: int, value: object) -> None:
        self.run_pr.set_attr(key, value)

    @property
    def shading(self) -> Shading:
        shading = self.cell_pr[cellattr.Shading]
        if shading is None:
            parent = self
            shading = Shading(parent, cellattr.Shading)
            # MemoryManagement.ExtendLifetime(shading, parent) has no effect in Python.
            self.cell_pr.set_attr(cellattr.Shading, shading)
        return shading

    @property
    def top_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.get_cell_attr(cellattr.TopPadding)))

    @top_padding.setter
    def top_padding(self, value: float) -> None:
        self.cell_pr.set_attr(cellattr.TopPadding, convertutilcore.point_to_twip(value))