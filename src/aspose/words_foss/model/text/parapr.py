from __future__ import annotations
from aspose.words_foss.model.text.parapr_partial_part_1 import ParaPr_partial_part_1
from aspose.words_foss.model.text.parapr_partial_part_2 import ParaPr_partial_part_2

from dotnet.collections import SortedList

from aspose.words_foss.model.formatting import revisionattr
from aspose.words_foss.model.text.baselinealignment import BaselineAlignment
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
from aspose.words_foss.model.text.linespacing import LineSpacing
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.text.textboxtightwrap import TextboxTightWrap
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.model.text.height import Height
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    Height = _lazy_import(globals(), 'Height', 'aspose.words_foss.model.text.height', 'Height')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class ParaPr(ParaPr_partial_part_1, ParaPr_partial_part_2, WordAttrCollection, IParaAttrSource):
    FloatingAttrs: list[int] = [1440, 1450, 1290, 1300, 1292, 1302, 1310, 1430, 1320, 1330, 1340, 1480, 1500, 1490, 1520]
    BorderAttrs: list[int] = [1350, 1360, 1370, 1380, 1390, 1400]
    PossibleBorderKeys: SortedList[BorderType, int] = SortedList()
    __defaults: ParaPr
    __revision_preserved_attributes: list[int] = [revisionattr.NumberRevision]
    __doc_max_indent: int = 31679
    __rtf_max_indent: int = 31681

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = ParaPr()
        defaults = cls.__defaults

        defaults.add(paraattr.Istd, styleindex.Normal)
        defaults.add(paraattr.Alignment, ParagraphAlignment.Left)

        defaults.add(paraattr.NoSpaceBetweenSameStyle, False)
        defaults.add(paraattr.SideBySide, False)
        defaults.add(paraattr.KeepTogether, False)
        defaults.add(paraattr.KeepWithNext, False)
        defaults.add(paraattr.PageBreakBefore, False)
        defaults.add(paraattr.SuppressLineNumbers, False)
        defaults.add(paraattr.SuppressAutoHyphens, False)
        defaults.add(paraattr.WidowControl, True)
        defaults.add(paraattr.MirrorIndents, False)

        # As per OOXML Part 4, 2.3.1.16
        defaults.add(paraattr.FarEastLineBreakControl, True)
        # As per OOXML Part 4, 2.3.1.45
        defaults.add(paraattr.WordWrap, True)
        # As per OOXML Part 4, 2.3.1.21
        defaults.add(paraattr.HangingPunctuation, True)
        defaults.add(paraattr.TopLinePunctuation, False)
        # Default value for all formats except RTF and ODT.
        defaults.add(paraattr.AddSpaceBetweenFarEastAndAlpha, True)
        # Default value for all formats except RTF and ODT.
        defaults.add(paraattr.AddSpaceBetweenFarEastAndDigit, True)
        # See "part 1 reference c051463_ISOIEC 29500-1_2008(E) 17.3.1.1 adjustRightInd"
        defaults.add(paraattr.AutoAdjustRightIndent, True)
        defaults.add(paraattr.BaselineAlignment, BaselineAlignment.Auto)
        defaults.add(paraattr.SnapToGrid, True)
        defaults.add(paraattr.Bidi, False)
        defaults.add(paraattr.RsidP, 0)

        defaults.add(paraattr.ListLevel, 0)
        defaults.add(paraattr.ListId, 0)
        defaults.add(paraattr.OutlineLevel, OutlineLevel.BodyText)

        defaults.add(paraattr.LeftIndent, 0)
        defaults.add(paraattr.RightIndent, 0)
        defaults.add(paraattr.FirstLineIndent, 0)
        defaults.add(paraattr.SpaceBeforeAuto, False)
        defaults.add(paraattr.SpaceAfterAuto, False)
        defaults.add(paraattr.SpaceBefore, 0)
        defaults.add(paraattr.SpaceAfter, 0)
        defaults.add(paraattr.SpaceBeforeUnits, 0)
        defaults.add(paraattr.SpaceAfterUnits, 0)
        defaults.add(paraattr.LeftIndentUnits, 0)
        defaults.add(paraattr.RightIndentUnits, 0)
        defaults.add(paraattr.FirstLineIndentUnits, 0)

        # These are complex attributes. Be careful not to modify the actual values in them.
        defaults.add(paraattr.TabStops, TabStopCollection())
        defaults.add(paraattr.BorderTop, Border())
        defaults.add(paraattr.BorderLeft, Border())
        defaults.add(paraattr.BorderBottom, Border())
        defaults.add(paraattr.BorderRight, Border())
        defaults.add(paraattr.BorderBetween, Border())
        defaults.add(paraattr.BorderBar, Border())
        defaults.add(paraattr.Shading, Shading())

        defaults.add(paraattr.FrameWidth, 0)
        defaults.add(paraattr.FrameHeight, Height(HeightRule.Auto, 0))
        defaults.add(paraattr.FrameLeft, 0)
        defaults.add(paraattr.FrameTop, 0)
        defaults.add(paraattr.FrameHorizontalAlignment, HorizontalAlignment.None_)
        defaults.add(paraattr.FrameVerticalAlignment, VerticalAlignment.None_)
        defaults.add(paraattr.FrameLockAnchor, False)
        defaults.add(paraattr.FrameRelativeHorizontalPosition, RelativeHorizontalPosition.Default)
        defaults.add(paraattr.FrameRelativeVerticalPosition, RelativeVerticalPosition.TableDefault)
        defaults.add(paraattr.FrameWrapType, WrapType.Inline)
        defaults.add(paraattr.FrameHorizontalDistanceFromText, 0)
        defaults.add(paraattr.FrameVerticalDistanceFromText, 0)
        defaults.add(paraattr.DropCapLinesToDrop, 0)
        defaults.add(paraattr.DropCapPosition, DropCapPosition.None_)
        defaults.add(paraattr.FrameTextOrientation, TextOrientation.Horizontal)
        defaults.add(paraattr.FrameSuppressOverlap, False)
        defaults.add(paraattr.HtmlBlockId, 0)
        defaults.add(paraattr.TextboxTightWrap, TextboxTightWrap.None_)
        defaults.add(paraattr.HtmlMarginLeft, 0)
        defaults.add(paraattr.HtmlMarginRight, 0)
        defaults.add(paraattr.HtmlMarginTop, 0)
        defaults.add(paraattr.HtmlMarginBottom, 0)

        defaults.add(paraattr.LineSpacing, LineSpacing(240, LineSpacingRule.Multiple))

        # Need to have defaults for these so we can collapse during RTF import.
        defaults.add(paraattr.Sys_Alignment97, ParagraphAlignment.Left)
        defaults.add(paraattr.Sys_FirstLineIndent97, 0)
        defaults.add(paraattr.Sys_LeftIndent97, 0)
        defaults.add(paraattr.Sys_RightIndent97, 0)

        defaults.add(paraattr.Collapsed, False)

        cls.PossibleBorderKeys.add(BorderType.Top, paraattr.BorderTop)
        cls.PossibleBorderKeys.add(BorderType.Left, paraattr.BorderLeft)
        cls.PossibleBorderKeys.add(BorderType.Bottom, paraattr.BorderBottom)
        cls.PossibleBorderKeys.add(BorderType.Right, paraattr.BorderRight)
        cls.PossibleBorderKeys.add(BorderType.Horizontal, paraattr.BorderBetween)
        cls.PossibleBorderKeys.add(BorderType.Vertical, paraattr.BorderBar)

    @property
    def alignment(self) -> ParagraphAlignment:
        return self.fetch_attr(paraattr.Alignment)

    @alignment.setter
    def alignment(self, value: ParagraphAlignment) -> None:
        self.set_attr(paraattr.Alignment, value)

    @property
    def first_line_indent(self) -> int:
        return self.fetch_attr(paraattr.FirstLineIndent)

    @first_line_indent.setter
    def first_line_indent(self, value: int) -> None:
        self.set_attr(paraattr.FirstLineIndent, value)

    @property
    def has_number_revision(self) -> bool:
        return self.number_revision is not None

    @property
    def istd(self) -> int:
        return self.fetch_attr(paraattr.Istd)

    @istd.setter
    def istd(self, value: int) -> None:
        self.set_attr(paraattr.Istd, value)

    @property
    def keep_together(self) -> bool:
        return self.fetch_attr(paraattr.KeepTogether)

    @keep_together.setter
    def keep_together(self, value: bool) -> None:
        self.set_attr(paraattr.KeepTogether, value)

    @property
    def keep_with_next(self) -> bool:
        return self.fetch_attr(paraattr.KeepWithNext)

    @keep_with_next.setter
    def keep_with_next(self, value: bool) -> None:
        self.set_attr(paraattr.KeepWithNext, value)

    @property
    def kinsoku(self) -> bool:
        return self.fetch_attr(paraattr.FarEastLineBreakControl)

    @kinsoku.setter
    def kinsoku(self, value: bool) -> None:
        self.set_attr(paraattr.FarEastLineBreakControl, value)

    @property
    def left_indent(self) -> int:
        return self.fetch_attr(paraattr.LeftIndent)

    @left_indent.setter
    def left_indent(self, value: int) -> None:
        self.set_attr(paraattr.LeftIndent, value)

    @property
    def line_spacing(self) -> int:
        return self.fetch_attr(paraattr.LineSpacing).value

    @line_spacing.setter
    def line_spacing(self, value: int) -> None:
        self.get_or_create_complex_attr(paraattr.LineSpacing).value = value

    @property
    def line_spacing_rule(self) -> LineSpacingRule:
        return self.fetch_attr(paraattr.LineSpacing).rule

    @line_spacing_rule.setter
    def line_spacing_rule(self, value: LineSpacingRule) -> None:
        self.get_or_create_complex_attr(paraattr.LineSpacing).rule = value

    @property
    def list_level(self) -> int:
        return self.fetch_attr(paraattr.ListLevel)

    @list_level.setter
    def list_level(self, value: int) -> None:
        from aspose.words_foss.model.lists.listlevel import ListLevel

        # WORDSNET-807 list level 10 is specified.
        # Ideally, all setting value in the model should go through one place to make validation in one place only.
        value = ListLevel.make_level_number_valid(value)

        self.set_attr(paraattr.ListLevel, value)

    @property
    def no_space_between_same_style(self) -> bool:
        return self.fetch_attr(paraattr.NoSpaceBetweenSameStyle)

    @no_space_between_same_style.setter
    def no_space_between_same_style(self, value: bool) -> None:
        self.set_attr(paraattr.NoSpaceBetweenSameStyle, value)

    @property
    def number_revision(self) -> "ParagraphNumberRevision":
        return self.get_direct_attr(revisionattr.NumberRevision)

    @number_revision.setter
    def number_revision(self, value: "ParagraphNumberRevision") -> None:
        self.set_attr(revisionattr.NumberRevision, value)

    @property
    def overflow_punctuation(self) -> bool:
        return self.fetch_attr(paraattr.HangingPunctuation)

    @overflow_punctuation.setter
    def overflow_punctuation(self, value: bool) -> None:
        self.set_attr(paraattr.HangingPunctuation, value)

    @property
    def page_break_before(self) -> bool:
        return self.fetch_attr(paraattr.PageBreakBefore)

    @page_break_before.setter
    def page_break_before(self, value: bool) -> None:
        self.set_attr(paraattr.PageBreakBefore, value)

    @property
    def right_indent(self) -> int:
        return self.fetch_attr(paraattr.RightIndent)

    @right_indent.setter
    def right_indent(self, value: int) -> None:
        self.set_attr(paraattr.RightIndent, value)

    @property
    def side_by_side(self) -> bool:
        return self.fetch_attr(paraattr.SideBySide)

    @side_by_side.setter
    def side_by_side(self, value: bool) -> None:
        self.set_attr(paraattr.SideBySide, value)

    @property
    def space_after(self) -> int:
        return self.fetch_attr(paraattr.SpaceAfter)

    @space_after.setter
    def space_after(self, value: int) -> None:
        self.set_attr(paraattr.SpaceAfter, value)

    @property
    def space_before(self) -> int:
        return self.fetch_attr(paraattr.SpaceBefore)

    @space_before.setter
    def space_before(self, value: int) -> None:
        self.set_attr(paraattr.SpaceBefore, value)

    @property
    def space_before_auto(self) -> bool:
        return self.fetch_attr(paraattr.SpaceBeforeAuto)

    @space_before_auto.setter
    def space_before_auto(self, value: bool) -> None:
        self.set_attr(paraattr.SpaceBeforeAuto, value)

    @property
    def suppress_line_numbers(self) -> bool:
        return self.fetch_attr(paraattr.SuppressLineNumbers)

    @suppress_line_numbers.setter
    def suppress_line_numbers(self, value: bool) -> None:
        self.set_attr(paraattr.SuppressLineNumbers, value)

    @property
    def tab_stops(self) -> TabStopCollection:
        return self.get_direct_attr(paraattr.TabStops)

    @tab_stops.setter
    def tab_stops(self, value: TabStopCollection) -> None:
        self.set_attr(paraattr.TabStops, value)

    @property
    def top_line_punctuation(self) -> bool:
        return self.fetch_attr(paraattr.TopLinePunctuation)

    @top_line_punctuation.setter
    def top_line_punctuation(self, value: bool) -> None:
        self.set_attr(paraattr.TopLinePunctuation, value)

    @property
    def word_wrap(self) -> bool:
        return self.fetch_attr(paraattr.WordWrap)

    @word_wrap.setter
    def word_wrap(self, value: bool) -> None:
        self.set_attr(paraattr.WordWrap, value)


ParaPr._static_init()