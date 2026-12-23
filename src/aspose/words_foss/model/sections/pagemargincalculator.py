from __future__ import annotations

from enum import IntEnum
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.sections.orientation import Orientation
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from dotnet.drawing import Point
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.sections.gutterbehavior import GutterBehavior
    from aspose.words_foss.model.settings.multiplepagestype import MultiplePagesType
    from aspose.words_foss.model.sections.pageside import PageSide
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing', 'Point')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    GutterBehavior = _lazy_import(globals(), 'GutterBehavior', 'aspose.words_foss.model.sections.gutterbehavior', 'GutterBehavior')
    MultiplePagesType = _lazy_import(globals(), 'MultiplePagesType', 'aspose.words_foss.model.settings.multiplepagestype', 'MultiplePagesType')
    PageSide = _lazy_import(globals(), 'PageSide', 'aspose.words_foss.model.sections.pageside', 'PageSide')

if TYPE_CHECKING:
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.formatting.isectionattrsource import ISectionAttrSource
    from aspose.words_foss.model.sections.pageproperties import PageProperties
    from aspose.words_foss.model.sections.sectpr import SectPr


class PageMarginCalculator:

    class GutterHandling(IntEnum):
        SideGutterNormal = 0
        AddSideGutterForDoubleGutterCase = 0
        DisregardSideGutterForDoubleGutterCase = 1

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    @overload
    def __init__(self, pageProperties: PageProperties, /) -> None: ...
    @overload
    def __init__(self, section: ISectionAttrSource, docPr: DocPr, firstSectionOrientation: Orientation, /) -> None: ...
    def __init__(self, pageProperties: PageProperties | ISectionAttrSource, docPr: DocPr = ..., firstSectionOrientation: Orientation = ..., /) -> None:
        if docPr is ...:
            left_margin = pageProperties.left_margin
            right_margin = pageProperties.right_margin

            # Negative margin is treated as positive for content positioning. Word behavior.
            # See PagePart.ContentTop for how negative margin is different from positive.
            top_margin = abs(pageProperties.top_margin)
            bottom_margin = abs(pageProperties.bottom_margin)

            gutter = pageProperties.gutter

            multiple_pages = pageProperties.multiple_pages
            different_odd_even_page_header = pageProperties.different_odd_even_page_header

            orientation = pageProperties.orientation
            orientation_matches_first_section = pageProperties.orientation_matches_first_section

            is_gutter_at_top_set = pageProperties.is_gutter_at_top_set
            is_rtl_gutter = pageProperties.is_rtl_gutter
        else:
            section = pageProperties

            # There is a unit difference between the two constructors.
            # This one actually gets margins in twips, and the other one in lis.
            # I think this is not a problem as long as the units match in the instance.
            left_margin = int(section.fetch_section_attr(sectattr.LeftMargin))
            right_margin = int(section.fetch_section_attr(sectattr.RightMargin))

            # Negative margin is treated as positive for content positioning. Word behavior.
            # See PagePart.ContentTop for how negative margin is different from positive.
            top_margin = abs(int(section.fetch_section_attr(sectattr.TopMargin)))
            bottom_margin = abs(int(section.fetch_section_attr(sectattr.BottomMargin)))

            gutter = int(section.fetch_section_attr(sectattr.Gutter))

            multiple_pages = docPr.MultiplePages
            different_odd_even_page_header = docPr.EvenAndOddHeaders

            orientation = Orientation(section.fetch_section_attr(sectattr.Orientation))
            orientation_matches_first_section = (orientation == firstSectionOrientation)

            is_gutter_at_top_set = docPr.GutterAtTop
            is_rtl_gutter = bool(section.fetch_section_attr(sectattr.RtlGutter))

        self.__left_margin: int = left_margin
        self.__right_margin: int = right_margin
        self.__top_margin: int = top_margin
        self.__bottom_margin: int = bottom_margin
        self.__gutter: int = gutter
        self.__is_gutter_at_top_set: bool = is_gutter_at_top_set
        self.__is_rtl_gutter: bool = is_rtl_gutter
        self.__multiple_pages: MultiplePagesType = multiple_pages
        self.__orientation: Orientation = orientation
        self.__orientation_matches_first_section: bool = orientation_matches_first_section
        self.__different_odd_even_page_header: bool = different_odd_even_page_header

    def get_bottom_margin(self, isOddPage: bool) -> int:
        # When top-bottom is mirrored, "outside", that is, bottom margin is used for odd pages.
        mirror_top = self.is_top_bottom_margin_mirrored and isOddPage
        bottom_margin = self.__top_margin if mirror_top else self.__bottom_margin
        return bottom_margin

    def get_effective_gutter(self, side: PageSide, isOddPage: bool, gutterBehavior: PageMarginCalculator.GutterHandling) -> int:
        multiple_pages = self.__multiple_pages

        if multiple_pages in (MultiplePagesType.Normal, MultiplePagesType.MirrorMargins):
            if self.__orientation_matches_first_section:
                page_has_top_bottom_gutter = self.__is_gutter_at_top_set
            else:
                page_has_top_bottom_gutter = not self.__is_gutter_at_top_set

            if page_has_top_bottom_gutter:
                gutter_on_top = self.__orientation_matches_first_section or (self.__orientation == Orientation.Landscape)

                gutter_position = PageSide.Top if gutter_on_top else PageSide.Bottom

                add_gutter = (side == gutter_position)
            else:
                is_side_gutter_mirrored = self.__different_odd_even_page_header or (multiple_pages == MultiplePagesType.MirrorMargins)

                # This is for left-to-right documents (left gutter is the default).
                is_left_gutter = isOddPage or not is_side_gutter_mirrored

                if self.__is_rtl_gutter:
                    # Everything is vice versa for Right gutter, which is normally set for RTL sections.
                    is_left_gutter = not is_left_gutter

                gutter_position = PageSide.Left if is_left_gutter else PageSide.Right

                add_gutter = (side == gutter_position)

        elif multiple_pages in (MultiplePagesType.TwoPagesPerSheet, MultiplePagesType.BookFoldPrinting, MultiplePagesType.BookFoldPrintingReverse):
            if self.__orientation == Orientation.Portrait:
                # Gutter is on the top and it is mirrored on even pages.
                gutter_position = PageSide.Top if isOddPage else PageSide.Bottom

                add_gutter = (side == gutter_position)
            else:
                # Side gutter mirrors the same way for two pages per sheet and book fold.
                # It is the other way around for reverse book fold.
                if multiple_pages != MultiplePagesType.BookFoldPrintingReverse:
                    is_side_gutter_mirrored = isOddPage
                else:
                    is_side_gutter_mirrored = not isOddPage

                gutter_position = PageSide.Left if is_side_gutter_mirrored else PageSide.Right

                # Below is an implementation of a special MS Word behavior which looks like a glitch,
                # The gutter is placed both on top and on the side.
                if multiple_pages == MultiplePagesType.TwoPagesPerSheet:
                    second_gutter_at_top = self.__orientation_matches_first_section and self.__is_gutter_at_top_set
                else:
                    second_gutter_at_top = not self.__orientation_matches_first_section
                # It is strange that gutterAtTop only affects 2 pages per sheet setup, but it seems MS Word works this way.

                # For column width calculation in presence of two gutters side gutter is disregarded.
                is_side_gutter_present = not (second_gutter_at_top and (gutterBehavior == PageMarginCalculator.GutterHandling.DisregardSideGutterForDoubleGutterCase))
                add_gutter = (second_gutter_at_top and (side == PageSide.Top)) or (is_side_gutter_present and (side == gutter_position))
        else:
            raise InvalidOperationException("Unexpected multiple page setup value.")

        return self.__gutter if add_gutter else 0

    def get_left_margin(self, isOddPage: bool) -> int:
        mirror_side = self.is_side_margin_mirrored(isOddPage)
        left_margin = self.__right_margin if mirror_side else self.__left_margin
        return left_margin

    def get_margin_with_gutter(self, side: PageSide, isOddPage: bool) -> int:
        if side == PageSide.Top:
            margin = self.get_top_margin(isOddPage)
        elif side == PageSide.Bottom:
            margin = self.get_bottom_margin(isOddPage)
        elif side == PageSide.Left:
            margin = self.get_left_margin(isOddPage)
        elif side == PageSide.Right:
            margin = self.get_right_margin(isOddPage)
        else:
            raise InvalidOperationException("Unexpected page side value.")

        effective_gutter = self.get_effective_gutter(side, isOddPage, PageMarginCalculator.GutterHandling.SideGutterNormal)
        return margin + effective_gutter

    @staticmethod
    def get_page_has_side_gutter(sectionPr: SectPr, docPr: DocPr, firstSectionOrientation: Orientation) -> bool:
        calculator = PageMarginCalculator(sectionPr, docPr, firstSectionOrientation)

        any_page = True
        side_gutter = (
            calculator.get_effective_gutter(PageSide.Left, any_page, PageMarginCalculator.GutterHandling.DisregardSideGutterForDoubleGutterCase)
            + calculator.get_effective_gutter(PageSide.Right, any_page, PageMarginCalculator.GutterHandling.DisregardSideGutterForDoubleGutterCase)
        )

        return side_gutter > 0

    def get_right_margin(self, isOddPage: bool) -> int:
        # When left-right is mirrored, left margin goes to the right for even pages.
        mirror_side = self.is_side_margin_mirrored(isOddPage)
        right_margin = self.__left_margin if mirror_side else self.__right_margin
        return right_margin

    def get_top_margin(self, isOddPage: bool) -> int:
        # When top-bottom is mirrored, "outside" (bottom) margin is used for odd pages.
        mirror_top = self.is_top_bottom_margin_mirrored and isOddPage
        top_margin = self.__bottom_margin if mirror_top else self.__top_margin
        return top_margin

    @overload
    def get_width_metrics(self, gutterBehaviorContext: GutterBehavior, pageWidth: int, isOddPage: bool, isWord2013OrLaterCompatible: bool, /) -> Point: ...
    @overload
    def get_width_metrics(self, pageWidth: int, isOddPage: bool, /) -> Point: ...
    def get_width_metrics(self, gutterBehaviorContext: GutterBehavior | int, pageWidth: int | bool, isOddPage: bool = ..., isWord2013OrLaterCompatible: bool = ..., /) -> Point:
        if isWord2013OrLaterCompatible is ...:
            # The two-argument overload: (pageWidth, isOddPage).
            page_width = gutterBehaviorContext
            is_odd_page = pageWidth
        else:
            page_width = pageWidth
            is_odd_page = isOddPage

            if gutterBehaviorContext == GutterBehavior.Normal:
                disregard_side_gutter = False
            elif gutterBehaviorContext == GutterBehavior.Column:
                disregard_side_gutter = True
            elif gutterBehaviorContext == GutterBehavior.HeaderFooter:
                # Side gutter is disregarded in compatibility mode when there is a gutter on top as well.
                disregard_side_gutter = not isWord2013OrLaterCompatible
            elif gutterBehaviorContext == GutterBehavior.FloatingShapePositioning:
                # Side gutter is disregarded in 2013 mode when there is a gutter on top as well.
                disregard_side_gutter = isWord2013OrLaterCompatible
            else:
                raise InvalidOperationException("Unknown gutter behavior")

            if disregard_side_gutter:
                return self.get_width_metrics_with_special_gutter_condition(page_width, is_odd_page)

        left_margin = self.get_margin_with_gutter(PageSide.Left, is_odd_page)
        right_margin = self.get_margin_with_gutter(PageSide.Right, is_odd_page)

        return Point(left_margin, page_width - right_margin)

    def get_width_metrics_with_special_gutter_condition(self, pageWidth: int, isOddPage: bool) -> Point:
        left_margin = self.get_left_margin(isOddPage)
        right_margin = self.get_right_margin(isOddPage)

        left_gutter = self.get_effective_gutter(PageSide.Left, isOddPage, PageMarginCalculator.GutterHandling.DisregardSideGutterForDoubleGutterCase)
        right_gutter = self.get_effective_gutter(PageSide.Right, isOddPage, PageMarginCalculator.GutterHandling.DisregardSideGutterForDoubleGutterCase)

        left_gutter_normal = self.get_effective_gutter(PageSide.Left, isOddPage, PageMarginCalculator.GutterHandling.AddSideGutterForDoubleGutterCase)

        content_left = left_margin + left_gutter_normal
        actual_content_width = pageWidth - (left_margin + left_gutter + right_margin + right_gutter)
        content_right = content_left + actual_content_width

        return Point(content_left, content_right)

    def is_side_margin_mirrored(self, isOddPage: bool) -> bool:
        multiple_pages = self.__multiple_pages

        if multiple_pages == MultiplePagesType.Normal:
            is_mirrored = False
        elif multiple_pages == MultiplePagesType.MirrorMargins:
            # Left margin goes to the right for even pages.
            is_mirrored = self.__orientation_matches_first_section and not isOddPage
        elif multiple_pages in (MultiplePagesType.TwoPagesPerSheet, MultiplePagesType.BookFoldPrinting):
            # Side margins are mirrored for landscape orientation on odd pages.
            is_mirrored = (self.__orientation == Orientation.Landscape) and isOddPage
        elif multiple_pages == MultiplePagesType.BookFoldPrintingReverse:
            # Side margins are mirrored for landscape orientation on even pages.
            is_mirrored = (self.__orientation == Orientation.Landscape) and not isOddPage
        else:
            raise InvalidOperationException("Unexpected multiple page setup value.")

        return is_mirrored

    @property
    def is_top_bottom_margin_mirrored(self) -> bool:
        multiple_pages = self.__multiple_pages

        if multiple_pages in (MultiplePagesType.Normal, MultiplePagesType.MirrorMargins):
            is_mirrored = False
        elif multiple_pages in (MultiplePagesType.TwoPagesPerSheet, MultiplePagesType.BookFoldPrinting, MultiplePagesType.BookFoldPrintingReverse):
            # Top-bottom margins are mirrored in portrait.
            # It means, the page that holds two sheets is portrait, but each sheet may be a landscape.
            is_mirrored = (self.__orientation == Orientation.Portrait)
        else:
            raise InvalidOperationException("Unexpected multiple page setup value.")

        return is_mirrored
