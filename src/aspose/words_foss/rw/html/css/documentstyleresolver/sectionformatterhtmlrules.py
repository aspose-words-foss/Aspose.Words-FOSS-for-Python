from __future__ import annotations
import math

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.sections.orientation import Orientation
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatter import SectionFormatter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.nrx import nrxsectenum
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspageorientation import CssPageOrientation
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue import CssPageSizePropertyValue
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    nrxsectenum = _lazy_import(globals(), 'nrxsectenum', 'aspose.words_foss.rw.nrx', 'nrxsectenum')
    CssPageOrientation = _lazy_import(globals(), 'CssPageOrientation', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspageorientation', 'CssPageOrientation')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    CssPageSizePropertyValue = _lazy_import(globals(), 'CssPageSizePropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue', 'CssPageSizePropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


def _double_to_int32(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


class SectionFormatterHtmlRules(SectionFormatter):
    def __init__(self, document: Document, cssStyleTracker: CssStyleTracker) -> None:
        super().__init__(document, cssStyleTracker)

    def apply_page_setup_formatting(self, section: Section, pageDeclarations: CssDeclarationCollection) -> None:
        size_declaration = pageDeclarations["size"]
        if size_declaration is None:
            return

        value = SectionFormatterHtmlRules.parse_page_size_property_value(size_declaration.value)
        if not isinstance(size_declaration.value, CssPageSizePropertyValue):
            return

        width = cssutil.length_to_point(value.width)
        height = cssutil.length_to_point(value.height)
        page_size_is_specified = not mathutil.is_min_value(width) and not mathutil.is_min_value(height)

        page_setup = section.page_setup

        # Set page orientation first, because the Orientation setter exchanges width and height when page orientation
        # changes.
        if value.orientation == CssPageOrientation.Landscape:
            page_setup.orientation = Orientation.Landscape
        elif value.orientation == CssPageOrientation.Portrait or value.orientation == CssPageOrientation.NotSpecified:
            # WORDSNET-10576 If page size is specified, set page orientation by the longest side of the page.
            # Otherwise, use the portrait orientation.
            if page_size_is_specified and width > height:
                page_setup.orientation = Orientation.Landscape
            else:
                page_setup.orientation = Orientation.Portrait
        else:
            pass

        # Set the page size. Here the width value is always less than or equal to the height value. Otherwise, we would've
        # changed the page orientation.
        if page_size_is_specified:
            if value.orientation == CssPageOrientation.Portrait or value.orientation == CssPageOrientation.NotSpecified:
                page_setup.page_width = width
                page_setup.page_height = height
            else:
                page_setup.page_width = height
                page_setup.page_height = width

        # WORDSNET-22945 Preserve page numbering properties. The code below restores these properties from CSS.

        page_number_style = pageDeclarations.get_identifier(htmlconstants.PageSetupNumberStyle)
        # If the page number style CSS property doesn't exist, the default 'arabic' value is used.
        page_setup.page_number_style = docxenum.docx_to_number_style(page_number_style)

        chapter_page_separator = pageDeclarations.get_identifier(htmlconstants.PageSetupChapterSeparator)
        # If the chapter separator CSS property doesn't exist, the default 'hyphen' value is used.
        page_setup.chapter_page_separator = nrxsectenum.xml_to_chapter_page_separator(chapter_page_separator)

        heading_level_for_chapter = pageDeclarations.get_number(htmlconstants.PageSetupHeadingLevelForChapter)
        page_setup.heading_level_for_chapter = _double_to_int32(
            mathutil.fit_to_range(heading_level_for_chapter, 0, 9))

        page_starting_number = pageDeclarations.get_number(htmlconstants.PageSetupStartingNumber)
        # If the page starting number is omitted, numbering continues from the highest page number in the previous section.
        if mathutil.is_min_value(page_starting_number):
            page_setup.restart_page_numbering = False
        else:
            page_setup.page_starting_number = _double_to_int32(
                mathutil.fit_to_range(page_starting_number, 1, 2147483647))
            page_setup.restart_page_numbering = True

        header_distance = pageDeclarations.get_length(htmlconstants.PageSetupHeaderDistance)
        if not mathutil.is_min_value(header_distance):
            # Limit the header distance value to the range allowed by MS Word.
            page_setup.header_distance = mathutil.fit_to_range(header_distance, 0, convertutilcore.MaxSizePoint)

        footer_distance = pageDeclarations.get_length(htmlconstants.PageSetupFooterDistance)
        if not mathutil.is_min_value(footer_distance):
            # Limit the footer distance value to the range allowed by MS Word.
            page_setup.footer_distance = mathutil.fit_to_range(footer_distance, 0, convertutilcore.MaxSizePoint)

    def apply_special_formatting(self, section: Section) -> None:
        text_flow = cssutil.css_block_flow_direction_to_text_flow(
            self.css_style_tracker.get_block_flow_direction())
        if section.sect_pr.text_flow != text_flow:
            section.sect_pr.text_flow = text_flow

        if self.css_style_tracker.element_declarations.contains_identifier("direction", "rtl"):
            section.sect_pr.bidi = True

    @staticmethod
    def parse_page_size_property_value(propertyValue: CssPropertyValue) -> CssPageSizePropertyValue:
        # Value:    <length>{1,2} | auto | [ <page-size> || [ portrait | landscape] ]
        count = propertyValue.count
        if count == 1:
            value = propertyValue[0]
            if value.equals(CssValue.auto()):
                return CssPageSizePropertyValue.create_auto()
            if value.value_type == CssValueType.Identifier:
                return CssPageSizePropertyValue.create_page_size(value)

            value_as_length = value.to_length(True)
            if value_as_length is not None:
                return CssPageSizePropertyValue.create_length(value_as_length)
        elif count == 2:
            left = propertyValue[0]
            right = propertyValue[1]
            if left.value_type == right.value_type:
                if left.value_type == CssValueType.Length:
                    return CssPageSizePropertyValue.create_length(left, right)
                if left.value_type == CssValueType.Identifier:
                    return CssPageSizePropertyValue.create_page_size(left, right)
        return None

    def update_default_section_properties(self, section: Section) -> None:
        # Nothing to do.
        pass