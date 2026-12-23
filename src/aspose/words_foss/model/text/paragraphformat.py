from __future__ import annotations
from aspose.words_foss.model.text.paragraphformat_partial_part_1 import ParagraphFormat_partial_part_1
import math

from aspose.words_foss.model.text.baselinealignment import BaselineAlignment
from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss.model.formatting.ishadingattrsource import IShadingAttrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')


def _double_to_int(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


class ParagraphFormat(ParagraphFormat_partial_part_1, IBorderAttrSource, IShadingAttrSource):
    AutoSpaceSize: float = 14.0

    def __init__(self, parent: IParaAttrSource, styles: "StyleCollection") -> None:
        self.__parent: IParaAttrSource = parent
        self.__styles: "StyleCollection" = styles
        self.__borders: BorderCollection | None = None

    def __str__(self) -> str:
        return self.to_string()

    @property
    def add_space_between_far_east_and_alpha(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.AddSpaceBetweenFarEastAndAlpha))

    @add_space_between_far_east_and_alpha.setter
    def add_space_between_far_east_and_alpha(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.AddSpaceBetweenFarEastAndAlpha, value)

    @property
    def add_space_between_far_east_and_digit(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.AddSpaceBetweenFarEastAndDigit))

    @add_space_between_far_east_and_digit.setter
    def add_space_between_far_east_and_digit(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.AddSpaceBetweenFarEastAndDigit, value)

    @property
    def alignment(self) -> ParagraphAlignment:
        return ParagraphAlignment(self.__parent.fetch_para_attr(paraattr.Alignment))

    @alignment.setter
    def alignment(self, value: ParagraphAlignment) -> None:
        self.__parent.set_para_attr(paraattr.Alignment, value)

    @property
    def auto_adjust_right_indent(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.AutoAdjustRightIndent))

    @auto_adjust_right_indent.setter
    def auto_adjust_right_indent(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.AutoAdjustRightIndent, value)

    @property
    def baseline_alignment(self) -> BaselineAlignment:
        return BaselineAlignment(self.__parent.fetch_para_attr(paraattr.BaselineAlignment))

    @baseline_alignment.setter
    def baseline_alignment(self, value: BaselineAlignment) -> None:
        self.__parent.set_para_attr(paraattr.BaselineAlignment, value)

    @property
    def bidi(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.Bidi))

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.Bidi, value)

    @property
    def borders(self) -> BorderCollection:
        if self.__borders is None:
            self.__borders = BorderCollection(self)
        return self.__borders

    @property
    def character_unit_first_line_indent(self) -> float:
        return int(self.__parent.fetch_para_attr(paraattr.FirstLineIndentUnits)) / 100.0

    @character_unit_first_line_indent.setter
    def character_unit_first_line_indent(self, value: float) -> None:
        self.__parent.set_para_attr(paraattr.FirstLineIndentUnits, _double_to_int(value * 100))

    @property
    def character_unit_left_indent(self) -> float:
        return int(self.__parent.fetch_para_attr(paraattr.LeftIndentUnits)) / 100.0

    @character_unit_left_indent.setter
    def character_unit_left_indent(self, value: float) -> None:
        self.__parent.set_para_attr(paraattr.LeftIndentUnits, _double_to_int(value * 100))

    @property
    def character_unit_right_indent(self) -> float:
        return int(self.__parent.fetch_para_attr(paraattr.RightIndentUnits)) / 100.0

    @character_unit_right_indent.setter
    def character_unit_right_indent(self, value: float) -> None:
        self.__parent.set_para_attr(paraattr.RightIndentUnits, _double_to_int(value * 100))

    def clear_formatting(self) -> None:
        self.__parent.clear_para_attrs()

    @property
    def far_east_line_break_control(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.FarEastLineBreakControl))

    @far_east_line_break_control.setter
    def far_east_line_break_control(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.FarEastLineBreakControl, value)

    @property
    def first_line_indent(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.FirstLineIndent))
        )

    @first_line_indent.setter
    def first_line_indent(self, value: float) -> None:
        self.__parent.remove_para_attr(paraattr.FirstLineIndentUnits)
        self.__parent.set_para_attr(
            paraattr.FirstLineIndent, convertutilcore.point_to_twip(value)
        )

    @property
    def hanging_punctuation(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.HangingPunctuation))

    @hanging_punctuation.setter
    def hanging_punctuation(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.HangingPunctuation, value)

    @property
    def is_justified(self) -> bool:
        return (self.alignment == ParagraphAlignment.Justify) or (
            self.alignment == ParagraphAlignment.Distributed
        )

    @property
    def is_list_item(self) -> bool:
        return self.list_id != 0

    @property
    def keep_together(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.KeepTogether))

    @keep_together.setter
    def keep_together(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.KeepTogether, value)

    @property
    def keep_with_next(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.KeepWithNext))

    @keep_with_next.setter
    def keep_with_next(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.KeepWithNext, value)

    @property
    def left_indent(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.LeftIndent))
        )

    @left_indent.setter
    def left_indent(self, value: float) -> None:
        self.__parent.remove_para_attr(paraattr.LeftIndentUnits)
        self.__parent.set_para_attr(paraattr.LeftIndent, convertutilcore.point_to_twip(value))

    @property
    def line_unit_after(self) -> float:
        return int(self.__parent.fetch_para_attr(paraattr.SpaceAfterUnits)) / 100.0

    @line_unit_after.setter
    def line_unit_after(self, value: float) -> None:
        self.__parent.set_para_attr(paraattr.SpaceAfterUnits, _double_to_int(value * 100))

    @property
    def line_unit_before(self) -> float:
        return int(self.__parent.fetch_para_attr(paraattr.SpaceBeforeUnits)) / 100.0

    @line_unit_before.setter
    def line_unit_before(self, value: float) -> None:
        self.__parent.set_para_attr(paraattr.SpaceBeforeUnits, _double_to_int(value * 100))

    @property
    def list_id(self) -> int:
        # RK: Here used to be code that looked like Istd getter but I think it was no longer needed.
        return int(self.__parent.fetch_para_attr(paraattr.ListId))

    @list_id.setter
    def list_id(self, value: int) -> None:
        self.__parent.set_para_attr(paraattr.ListId, value)

    @property
    def list_level(self) -> int:
        return int(self.__parent.fetch_para_attr(paraattr.ListLevel))

    @list_level.setter
    def list_level(self, value: int) -> None:
        self.__parent.set_para_attr(paraattr.ListLevel, value)

    @property
    def mirror_indents(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.MirrorIndents))

    @mirror_indents.setter
    def mirror_indents(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.MirrorIndents, value)

    @property
    def no_space_between_paragraphs_of_same_style(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.NoSpaceBetweenSameStyle))

    @no_space_between_paragraphs_of_same_style.setter
    def no_space_between_paragraphs_of_same_style(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.NoSpaceBetweenSameStyle, value)

    @property
    def page_break_before(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.PageBreakBefore))

    @page_break_before.setter
    def page_break_before(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.PageBreakBefore, value)

    @property
    def right_indent(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.RightIndent))
        )

    @right_indent.setter
    def right_indent(self, value: float) -> None:
        self.__parent.remove_para_attr(paraattr.RightIndentUnits)
        self.__parent.set_para_attr(paraattr.RightIndent, convertutilcore.point_to_twip(value))

    @property
    def side_by_side(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.SideBySide))

    @side_by_side.setter
    def side_by_side(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.SideBySide, value)

    @property
    def space_after(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.SpaceAfter))
        )

    @space_after.setter
    def space_after(self, value: float) -> None:
        # WORDSNET-19480 Added validation.
        argumentutil.validate_range(value, 0, 0, 1584, 1584, True, "SpaceAfter")

        self.__parent.remove_para_attr(paraattr.SpaceAfterUnits)
        self.__parent.set_para_attr(paraattr.SpaceAfter, convertutilcore.point_to_twip(value))

    @property
    def space_after_auto(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.SpaceAfterAuto))

    @space_after_auto.setter
    def space_after_auto(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.SpaceAfterAuto, value)

    @property
    def space_before(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.SpaceBefore))
        )

    @space_before.setter
    def space_before(self, value: float) -> None:
        argumentutil.validate_range(value, 0, 0, 1584, 1584, True, "SpaceBefore")

        # AM. Actually Word does not remove units when normal spacing/indent set but
        # lets postpone till customer requests.
        self.__parent.remove_para_attr(paraattr.SpaceBeforeUnits)
        self.__parent.set_para_attr(paraattr.SpaceBefore, convertutilcore.point_to_twip(value))

    @property
    def space_before_auto(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.SpaceBeforeAuto))

    @space_before_auto.setter
    def space_before_auto(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.SpaceBeforeAuto, value)

    @property
    def suppress_auto_hyphens(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.SuppressAutoHyphens))

    @suppress_auto_hyphens.setter
    def suppress_auto_hyphens(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.SuppressAutoHyphens, value)

    @property
    def suppress_line_numbers(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.SuppressLineNumbers))

    @suppress_line_numbers.setter
    def suppress_line_numbers(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.SuppressLineNumbers, value)

    @property
    def top_line_punctuation(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.TopLinePunctuation))

    @top_line_punctuation.setter
    def top_line_punctuation(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.TopLinePunctuation, value)

    @property
    def widow_control(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.WidowControl))

    @widow_control.setter
    def widow_control(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.WidowControl, value)

    @property
    def word_wrap(self) -> bool:
        return bool(self.__parent.fetch_para_attr(paraattr.WordWrap))

    @word_wrap.setter
    def word_wrap(self, value: bool) -> None:
        self.__parent.set_para_attr(paraattr.WordWrap, value)