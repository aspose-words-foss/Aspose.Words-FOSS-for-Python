from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.sections.orientation import Orientation
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatter import SectionFormatter
from aspose.words_foss.model.sections.sectionstart import SectionStart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.sections.textcolumncollection import TextColumnCollection
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')


class SectionFormatterWordRules(SectionFormatter):
    def __init__(self, document: Document, cssStyleTracker: CssStyleTracker) -> None:
        super().__init__(document, cssStyleTracker)

    def apply_page_setup_formatting(self, section: Section, pageDeclarations: CssDeclarationCollection) -> None:
        sect_pr = section.sect_pr

        # The title page value is case-insensitive.
        if pageDeclarations.contains_identifier("mso-title-page", "yes"):
            sect_pr.different_first_page_header_footer = True

        # Max margin value allowed by MS Word. Note that although MS Word's document's model can store greater margin
        # values (up to 22 inches), when loading from MHTML, the max value is 15 inches.
        max_margin_in_points = 1080.0

        header_margin = pageDeclarations.get_length("mso-header-margin")
        if not mathutil.is_min_value(header_margin):
            sect_pr.header_distance = convertutilcore.point_to_twip(
                mathutil.fit_to_range(header_margin, 0.0, max_margin_in_points))
        footer_margin = pageDeclarations.get_length("mso-footer-margin")
        if not mathutil.is_min_value(footer_margin):
            sect_pr.footer_distance = convertutilcore.point_to_twip(
                mathutil.fit_to_range(footer_margin, 0.0, max_margin_in_points))

        gutter_margin = pageDeclarations.get_length("mso-gutter-margin")
        if not mathutil.is_min_value(gutter_margin):
            sect_pr.gutter = convertutilcore.point_to_twip(
                mathutil.fit_to_range(gutter_margin, 0.0, max_margin_in_points))

        section.page_setup.odd_and_even_pages_header_footer = pageDeclarations.contains_identifier(
            "mso-facing-pages", "yes")

        size_declaration = pageDeclarations["size"]
        if size_declaration is not None:
            if size_declaration.value.count == 1:
                value = size_declaration.value.first_value

                size = self.parse_page_size(value)
                if size > 0:
                    sect_pr.page_height = size
                    sect_pr.page_width = size
                # Note that this comparison is case-insensitive.
                elif value.equals(CssIdentifierValue("landscape")):
                    sect_pr.orientation = Orientation.Landscape

                    # Swap page width and height.
                    width = sect_pr.page_width
                    sect_pr.page_width = sect_pr.page_height
                    sect_pr.page_height = width
            elif size_declaration.value.count == 2:
                width_value = self.parse_page_size(size_declaration.value[0])
                height_value = self.parse_page_size(size_declaration.value[1])
                if (width_value > 0) and (height_value > 0):
                    sect_pr.page_width = width_value
                    sect_pr.page_height = height_value

        # Note that this comparison is case-insensitive.
        if pageDeclarations.contains_identifier("mso-page-orientation", "landscape"):
            # Note that this declaration affects orientation only and doesn't swap page width and height.
            sect_pr.orientation = Orientation.Landscape

        self.apply_text_columns_formatting(section.page_setup.text_columns, pageDeclarations)

    def apply_special_formatting(self, section: Section) -> None:
        element_declarations = self.css_style_tracker.element_declarations
        if element_declarations["page"] is None:
            # MS Word doesn't recognize DIV elements as sections if they have no 'page' declarations.
            return

        if element_declarations.contains_identifier("direction", "rtl"):
            section.sect_pr.bidi = True

    @staticmethod
    def apply_text_columns_formatting(textColumns: TextColumnCollection, pageDeclarations: CssDeclarationCollection) -> None:

        mso_columns_declaration = pageDeclarations["mso-columns"]
        if mso_columns_declaration is None:
            return

        column_count = SectionFormatterWordRules.get_column_count(mso_columns_declaration)
        if column_count == -2147483648:
            return

        textColumns.set_count(column_count)

        evenly_spaced_identifier = SectionFormatterWordRules.get_column_evenly_spaced_identifier(mso_columns_declaration)
        if not stringutil.has_chars(evenly_spaced_identifier):
            return

        evenly_spaced_identifier = evenly_spaced_identifier.lower()
        if (evenly_spaced_identifier != "even") and (evenly_spaced_identifier != "not-even"):
            return

        if evenly_spaced_identifier == "even":
            # MS Word doesn't write 'w:equalWidth="1"' attribute for 'w:cols' element, but we need to set this
            # property here, so AW model correctly handle this case.
            textColumns.evenly_spaced = True
        elif evenly_spaced_identifier == "not-even":
            textColumns.evenly_spaced = False
        else:
            return

        if textColumns.evenly_spaced:
            spacing = SectionFormatterWordRules.get_column_spacing(mso_columns_declaration, 2)
            if mathutil.is_min_value(spacing):
                return

            textColumns.spacing = spacing
        else:
            value_index = 2
            for i in range(textColumns.count):
                column = textColumns[i]

                width = SectionFormatterWordRules.get_column_width(mso_columns_declaration, value_index)
                if mathutil.is_min_value(width):
                    return

                column.width = width
                value_index += 1

                if i < (column_count - 1):
                    spacing = SectionFormatterWordRules.get_column_spacing(mso_columns_declaration, value_index)
                    if mathutil.is_min_value(spacing):
                        return

                    column.space_after = spacing
                    value_index += 1

        # MS Word writes 'w:space="-1"' attribute for 'w:col' element for all columns except last two ones
        # regardless of the actual value.
        for i in range(textColumns.count - 2):
            textColumns[i].raw_space_after = -1

        mso_column_separator_declaration = pageDeclarations["mso-column-separator"]
        if mso_column_separator_declaration is None:
            return

        column_separator_identifier = SectionFormatterWordRules.get_column_separator_identifier(
            mso_column_separator_declaration)
        # The C# source checks evenlySpacedIdentifier at this point; kept as written.
        if not stringutil.has_chars(evenly_spaced_identifier):
            return

        column_separator_identifier = column_separator_identifier.lower()
        if (column_separator_identifier != "none") and (column_separator_identifier != "solid"):
            return

        if column_separator_identifier == "none":
            # MS Word doesn't write 'w:sep="0"' attribute for 'w:cols' element.
            pass
        elif column_separator_identifier == "solid":
            textColumns.line_between = True
        else:
            return

    @staticmethod
    def clear_section_attributes(sectPr: SectPr) -> None:
        # DocumentBuilder creates a new section by cloning current section, but MS Word creates a new section
        # with default properties. So here we clear all section's attributes, but preserve SectAttr.SectionStart
        # attribute if any.
        section_start_attribute = sectPr.get_direct_section_attr(sectattr.SectionStart)

        sectPr.clear_section_attrs()

        if section_start_attribute is not None:
            section_start = SectionStart(section_start_attribute)

            # MS Word doesn't write 'w:val="nextPage"' attribute for 'w:type' element.
            if section_start != SectionStart.NewPage:
                sectPr.section_start = section_start

    @staticmethod
    def get_column_count(msoColumnsDeclaration: CssDeclaration) -> int:
        if msoColumnsDeclaration.value.count < 1:
            return -1

        value = msoColumnsDeclaration.value[0]
        if value.value_type != CssValueType.Number:
            return -2147483648

        number_value: CssNumberValue = value
        if mathutil.is_min_value(number_value.double_value):
            return -2147483648

        return mathutil.double_to_int(number_value.double_value)

    @staticmethod
    def get_column_evenly_spaced_identifier(msoColumnsDeclaration: CssDeclaration) -> str:
        if msoColumnsDeclaration.value.count < 2:
            return ""

        value = msoColumnsDeclaration.value[1]
        if value.value_type != CssValueType.Identifier:
            return ""

        identifier_value: CssIdentifierValue = value
        return identifier_value.value

    @staticmethod
    def get_column_separator_identifier(msoColumnSeparatorDeclaration: CssDeclaration) -> str:
        if not msoColumnSeparatorDeclaration.has_single_value_of_type(CssValueType.Identifier):
            return ""

        value = msoColumnSeparatorDeclaration.value.first_value
        identifier_value: CssIdentifierValue = value
        return identifier_value.value

    @staticmethod
    def get_column_spacing(msoColumnsDeclaration: CssDeclaration, valueIndex: int) -> float:
        if msoColumnsDeclaration.value.count < (valueIndex + 1):
            return -1.7976931348623157e308

        value = msoColumnsDeclaration.value[valueIndex]
        if value.value_type != CssValueType.Length:
            return -1.7976931348623157e308

        spacing_value: CssLengthValue = value
        return spacing_value.get_length(CssUnit.Pt)

    @staticmethod
    def get_column_width(msoColumnsDeclaration: CssDeclaration, valueIndex: int) -> float:
        if msoColumnsDeclaration.value.count < (valueIndex + 1):
            return -1.7976931348623157e308

        value = msoColumnsDeclaration.value[valueIndex]
        if value.value_type != CssValueType.Length:
            return -1.7976931348623157e308

        width_value: CssLengthValue = value
        return width_value.get_length(CssUnit.Pt)

    @staticmethod
    def parse_page_size(value: CssValue) -> int:
        result = 0
        if value.is_length(True):
            size_in_points = cssutil.length_to_point(value)
            if not mathutil.is_min_value(size_in_points):
                # Note that this conversion may overflow, but this happens in MS Word too.
                size_in_twips = convertutilcore.point_to_twip(size_in_points)
                # Min page size that MS Word uses is 0.1 inches.
                min_size_twip = 144
                result = mathutil.fit_to_range(size_in_twips, min_size_twip, convertutilcore.MaxSizeTwip)
        return result

    def update_default_section_properties(self, section: Section) -> None:
        sect_pr = section.sect_pr
        self.clear_section_attributes(sect_pr)

        sect_pr.set_default_page_size()

        if section.is_first_section:
            sect_pr[sectattr.LinePitch] = 360

        keys = [2330, 2320, 2312, 2370, 2300, 2290, 2310, 2280]
        for key in keys:
            sect_pr[key] = SectPr.fetch_default_attr(key)