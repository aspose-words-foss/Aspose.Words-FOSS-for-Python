from __future__ import annotations

import datetime

from aspose.words_foss.model.borders.border import Border
from dotnet.collections import SortedList
from aspose.words_foss.model.formatting.icellattrsource import ICellAttrSource
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.textorientation import TextOrientation
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')


class CellPr(WordAttrCollection, ICellAttrSource):
    __defaults: CellPr
    PossibleBorderKeys: SortedList[BorderType, int] = SortedList()
    DefaultCellWidthTwips: int = 72 * 20
    AllBorderKeys: list[int] = [3120, 3140, 3110, 3130, 3210, 3200, 3150, 3160]

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = CellPr()

        cls.__defaults.add(cellattr.Width, 0)
        cls.__defaults.add(cellattr.PreferredWidth, PreferredWidth.Auto)
        cls.__defaults.add(cellattr.VerticalMerge, CellMerge.None_)
        cls.__defaults.add(cellattr.HorizontalMerge, CellMerge.None_)
        cls.__defaults.add(cellattr.Orientation, TextOrientation.Horizontal)
        cls.__defaults.add(cellattr.VerticalAlignment, CellVerticalAlignment.Top)
        cls.__defaults.add(cellattr.TopPadding, 0)
        cls.__defaults.add(cellattr.BottomPadding, 0)
        cls.__defaults.add(cellattr.LeftPadding, 0)
        cls.__defaults.add(cellattr.RightPadding, 0)
        cls.__defaults.add(cellattr.WrapText, True)
        cls.__defaults.add(cellattr.HideMark, False)
        cls.__defaults.add(cellattr.FitText, False)

        # These are complex attributes. Be careful not to modify the actual values in them.
        cls.__defaults.add(cellattr.BorderTop, Border())
        cls.__defaults.add(cellattr.BorderLeft, Border())
        cls.__defaults.add(cellattr.BorderBottom, Border())
        cls.__defaults.add(cellattr.BorderRight, Border())
        cls.__defaults.add(cellattr.BorderDiagonalDown, Border())
        cls.__defaults.add(cellattr.BorderDiagonalUp, Border())
        cls.__defaults.add(cellattr.BorderHorizontal, Border())
        cls.__defaults.add(cellattr.BorderVertical, Border())

        cls.__defaults.add(cellattr.Shading, Shading())

        cls.__defaults.add(cellattr.Sys_CellSpan, 1)

        cls.PossibleBorderKeys.add(BorderType.Top, cellattr.BorderTop)
        cls.PossibleBorderKeys.add(BorderType.Left, cellattr.BorderLeft)
        cls.PossibleBorderKeys.add(BorderType.Bottom, cellattr.BorderBottom)
        cls.PossibleBorderKeys.add(BorderType.Right, cellattr.BorderRight)
        cls.PossibleBorderKeys.add(BorderType.DiagonalDown, cellattr.BorderDiagonalDown)
        cls.PossibleBorderKeys.add(BorderType.DiagonalUp, cellattr.BorderDiagonalUp)

    @property
    def border_bottom(self) -> Border:
        return self.get_direct_attr(cellattr.BorderBottom)

    @border_bottom.setter
    def border_bottom(self, value: Border) -> None:
        self.set_attr(cellattr.BorderBottom, value)

    @property
    def border_diagonal_down(self) -> Border:
        return self.get_direct_attr(cellattr.BorderDiagonalDown)

    @border_diagonal_down.setter
    def border_diagonal_down(self, value: Border) -> None:
        self.set_attr(cellattr.BorderDiagonalDown, value)

    @property
    def border_diagonal_up(self) -> Border:
        return self.get_direct_attr(cellattr.BorderDiagonalUp)

    @border_diagonal_up.setter
    def border_diagonal_up(self, value: Border) -> None:
        self.set_attr(cellattr.BorderDiagonalUp, value)

    @property
    def border_horizontal(self) -> Border:
        return self.get_direct_attr(cellattr.BorderHorizontal)

    @border_horizontal.setter
    def border_horizontal(self, value: Border) -> None:
        self.set_attr(cellattr.BorderHorizontal, value)

    @property
    def border_left(self) -> Border:
        return self.get_direct_attr(cellattr.BorderLeft)

    @border_left.setter
    def border_left(self, value: Border) -> None:
        self.set_attr(cellattr.BorderLeft, value)

    @property
    def border_right(self) -> Border:
        return self.get_direct_attr(cellattr.BorderRight)

    @border_right.setter
    def border_right(self, value: Border) -> None:
        self.set_attr(cellattr.BorderRight, value)

    @property
    def border_top(self) -> Border:
        return self.get_direct_attr(cellattr.BorderTop)

    @border_top.setter
    def border_top(self, value: Border) -> None:
        self.set_attr(cellattr.BorderTop, value)

    @property
    def border_vertical(self) -> Border:
        return self.get_direct_attr(cellattr.BorderVertical)

    @border_vertical.setter
    def border_vertical(self, value: Border) -> None:
        self.set_attr(cellattr.BorderVertical, value)

    @property
    def bottom_padding(self) -> int:
        return int(self.fetch_attr(cellattr.BottomPadding))

    @bottom_padding.setter
    def bottom_padding(self, value: int) -> None:
        self.set_attr(cellattr.BottomPadding, value)

    def clear_cell_attrs(self) -> None:
        super().clear()

    def copy_borders_to(self, dstCellPr: CellPr) -> None:
        for key in CellPr.PossibleBorderKeys.values:
            if self.contains(key):
                border = Border()
                border.copy_from(self[key])
                dstCellPr[key] = border
            else:
                dstCellPr.remove(key)

    def fetch_cell_attr(self, key: int) -> object:
        return super().fetch_attr(key)

    @staticmethod
    def fetch_default_attr(key: int) -> object:
        return CellPr.__defaults.fetch_attr(key)

    def fetch_inherited_cell_attr(self, key: int) -> object:
        return super().fetch_inherited_attr(key)

    @property
    def final_pr(self) -> CellPr:
        if not self.has_format_revision:
            return self

        pr = attrcollectionextension.clone(self)
        pr.accept_format_revision()
        return pr

    @property
    def fit_text(self) -> bool:
        return bool(self.fetch_attr(cellattr.FitText))

    def get_defaults(self) -> AttrCollection:
        return CellPr.__defaults

    def get_direct_cell_attr(self, key: int) -> object:
        return super().get_direct_attr(key)

    @property
    def grid_span(self) -> int:
        # FetchAttr() will return the default, that is, 1, if the attribute is not specified.
        return int(self.fetch_attr(cellattr.Sys_CellSpan))

    @grid_span.setter
    def grid_span(self, value: int) -> None:
        self.set_attr(cellattr.Sys_CellSpan, value)

    @property
    def hide_mark(self) -> bool:
        return bool(self.fetch_attr(cellattr.HideMark))

    @hide_mark.setter
    def hide_mark(self, value: bool) -> None:
        self.set_attr(cellattr.HideMark, value)

    @property
    def horizontal_merge(self) -> CellMerge:
        return CellMerge(self.fetch_attr(cellattr.HorizontalMerge))

    @horizontal_merge.setter
    def horizontal_merge(self, value: CellMerge) -> None:
        self.set_attr(cellattr.HorizontalMerge, value)

    @property
    def is_merged_to_previous(self) -> bool:
        return (self.horizontal_merge == CellMerge.Previous) or (self.vertical_merge == CellMerge.Previous)

    @property
    def left_padding(self) -> int:
        return int(self.fetch_attr(cellattr.LeftPadding))

    @left_padding.setter
    def left_padding(self, value: int) -> None:
        self.set_attr(cellattr.LeftPadding, value)

    @property
    def orientation(self) -> TextOrientation:
        return TextOrientation(self.fetch_attr(cellattr.Orientation))

    @property
    def preferred_width(self) -> PreferredWidth:
        return self.fetch_attr(cellattr.PreferredWidth)

    @preferred_width.setter
    def preferred_width(self, value: PreferredWidth) -> None:
        self.set_attr(cellattr.PreferredWidth, value)

    def remove_borders(self) -> None:
        for key in CellPr.PossibleBorderKeys.values:
            self.remove(key)

    def remove_shading(self) -> None:
        self.remove(cellattr.Shading)

    @property
    def revised_pr(self) -> CellPr:
        return self.format_revision.rev_pr if self.has_format_revision else self

    @property
    def right_padding(self) -> int:
        return int(self.fetch_attr(cellattr.RightPadding))

    @right_padding.setter
    def right_padding(self, value: int) -> None:
        self.set_attr(cellattr.RightPadding, value)

    def set_attr_revision_aware(self, key: int, value: object, view: RevisionsView) -> None:
        if view == RevisionsView.Original:
            if self.format_revision is not None:
                if not self.format_revision.rev_pr.contains(key):
                    # first we need to preserve attribute in final collection.
                    self.move_to(self.format_revision.rev_pr, key)

            self.set_attr(key, value)
        else:
            # WORDSNET-21986 Do not create format revision if new value equals to original.
            original_value = self.fetch_attr(key, view)
            if original_value == value:
                return

            if self.format_revision is None:
                self.format_revision = FormatRevision(CellPr(), "", datetime.datetime.now())

            self.format_revision.rev_pr.set_attr(key, value)

    def set_cell_attr(self, key: int, value: object) -> None:
        super().set_attr(key, value)

    def set_preferred_width_and_width(self, preferredWidth: PreferredWidth) -> None:
        self.preferred_width = preferredWidth
        if preferredWidth.is_fixed:
            self.width = preferredWidth.value_twips

    @property
    def shading(self) -> Shading:
        return self.get_direct_attr(cellattr.Shading)

    @shading.setter
    def shading(self, value: Shading) -> None:
        self.set_attr(cellattr.Shading, value)

    @property
    def top_padding(self) -> int:
        return int(self.fetch_attr(cellattr.TopPadding))

    @top_padding.setter
    def top_padding(self, value: int) -> None:
        self.set_attr(cellattr.TopPadding, value)

    def validate_width(self) -> bool:
        pref_width = self.get_direct_attr(cellattr.PreferredWidth)

        # Validate width. If the cell is not merged to previous, it is invalid for it to have zero width.
        # It is also invalid to have a negative width. Correct this situation by storing preferred width
        # or the default cell width as the cell width.
        if (self.width <= 0) and (not self.is_merged_to_previous):
            if (pref_width is not None) and pref_width.is_fixed and pref_width.is_positive:
                self.width = pref_width.value_twips
            else:
                # RK We have to set non-zero cell width for a document to be valid.
                self.width = CellPr.DefaultCellWidthTwips

            return True
        else:
            return False

    @property
    def vertical_alignment(self) -> CellVerticalAlignment:
        return CellVerticalAlignment(self.fetch_attr(cellattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: CellVerticalAlignment) -> None:
        self.set_attr(cellattr.VerticalAlignment, value)

    @property
    def vertical_merge(self) -> CellMerge:
        return CellMerge(self.fetch_attr(cellattr.VerticalMerge))

    @vertical_merge.setter
    def vertical_merge(self, value: CellMerge) -> None:
        self.set_attr(cellattr.VerticalMerge, value)

    @property
    def width(self) -> int:
        return int(self.fetch_attr(cellattr.Width))

    @width.setter
    def width(self, value: int) -> None:
        self.set_attr(cellattr.Width, value)

    @property
    def wrap_text(self) -> bool:
        return bool(self.fetch_attr(cellattr.WrapText))


CellPr._static_init()