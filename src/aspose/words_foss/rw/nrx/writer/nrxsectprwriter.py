from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.sections.orientation import Orientation
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.sections.textflow import TextFlow
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.sections.chapterpageseparator import ChapterPageSeparator
    from aspose.words_foss.model.nrx.docxenum import number_style_to_docx
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.sections.linenumberrestartmode import LineNumberRestartMode
    from aspose.words_foss.rw.nrx.nrxsectenum import chapter_page_separator_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import doc_grid_type_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import line_number_restart_mode_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import orientation_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import page_border_applies_to_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import page_border_distance_from_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import page_vertical_alignment_to_xml
    from aspose.words_foss.rw.nrx.nrxsectenum import section_start_to_xml
    from aspose.words_foss.model.nrx.nrxxmlutil import int_to_hex
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.sections.pageborderappliesto import PageBorderAppliesTo
    from aspose.words_foss.model.sections.pageborderdistancefrom import PageBorderDistanceFrom
    from aspose.words_foss.model.sections.pageverticalalignment import PageVerticalAlignment
    from aspose.words_foss.model.sections.sectionlayoutmode import SectionLayoutMode
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.styles.styleconvertutil import text_orientation_to_xml
    from aspose.words_foss.model.sections.textfloworientationconverter import from_text_flow
    from aspose.words_foss.rw.nrx.wmlenum import number_style_to_wml
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ChapterPageSeparator = _lazy_import(globals(), 'ChapterPageSeparator', 'aspose.words_foss.model.sections.chapterpageseparator', 'ChapterPageSeparator')
    number_style_to_docx = _lazy_import(globals(), 'number_style_to_docx', 'aspose.words_foss.model.nrx.docxenum', 'number_style_to_docx')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    LineNumberRestartMode = _lazy_import(globals(), 'LineNumberRestartMode', 'aspose.words_foss.model.sections.linenumberrestartmode', 'LineNumberRestartMode')
    chapter_page_separator_to_xml = _lazy_import(globals(), 'chapter_page_separator_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'chapter_page_separator_to_xml')
    doc_grid_type_to_xml = _lazy_import(globals(), 'doc_grid_type_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'doc_grid_type_to_xml')
    line_number_restart_mode_to_xml = _lazy_import(globals(), 'line_number_restart_mode_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'line_number_restart_mode_to_xml')
    orientation_to_xml = _lazy_import(globals(), 'orientation_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'orientation_to_xml')
    page_border_applies_to_to_xml = _lazy_import(globals(), 'page_border_applies_to_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'page_border_applies_to_to_xml')
    page_border_distance_from_to_xml = _lazy_import(globals(), 'page_border_distance_from_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'page_border_distance_from_to_xml')
    page_vertical_alignment_to_xml = _lazy_import(globals(), 'page_vertical_alignment_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'page_vertical_alignment_to_xml')
    section_start_to_xml = _lazy_import(globals(), 'section_start_to_xml', 'aspose.words_foss.rw.nrx.nrxsectenum', 'section_start_to_xml')
    int_to_hex = _lazy_import(globals(), 'int_to_hex', 'aspose.words_foss.model.nrx.nrxxmlutil', 'int_to_hex')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    PageBorderAppliesTo = _lazy_import(globals(), 'PageBorderAppliesTo', 'aspose.words_foss.model.sections.pageborderappliesto', 'PageBorderAppliesTo')
    PageBorderDistanceFrom = _lazy_import(globals(), 'PageBorderDistanceFrom', 'aspose.words_foss.model.sections.pageborderdistancefrom', 'PageBorderDistanceFrom')
    PageVerticalAlignment = _lazy_import(globals(), 'PageVerticalAlignment', 'aspose.words_foss.model.sections.pageverticalalignment', 'PageVerticalAlignment')
    SectionLayoutMode = _lazy_import(globals(), 'SectionLayoutMode', 'aspose.words_foss.model.sections.sectionlayoutmode', 'SectionLayoutMode')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')
    text_orientation_to_xml = _lazy_import(globals(), 'text_orientation_to_xml', 'aspose.words_foss.model.styles.styleconvertutil', 'text_orientation_to_xml')
    from_text_flow = _lazy_import(globals(), 'from_text_flow', 'aspose.words_foss.model.sections.textfloworientationconverter', 'from_text_flow')
    number_style_to_wml = _lazy_import(globals(), 'number_style_to_wml', 'aspose.words_foss.rw.nrx.wmlenum', 'number_style_to_wml')


class NrxSectPrWriter:
    def __init__(self) -> None:
        pass

    @staticmethod
    def calculate_before_changes_delta(before: SectPr, after: SectPr) -> SectPr:
        newSectPr = SectPr()
        keys = [2030, 2210, 2260, 2270, 2370]

        for key in keys:
            beforeValue = before.fetch_attr(key)
            afterValue = after.fetch_attr(key)

            # Little trick, at this moment newSectPr contains default value for given key.
            defaultValue = newSectPr.fetch_attr(key)

            if (beforeValue != afterValue) and (afterValue != defaultValue) and (beforeValue == defaultValue):
                newSectPr.set_attr(key, defaultValue)

        return newSectPr

    @staticmethod
    def col_spacing_hack(sectPr: SectPr, afterChanges: SectPr) -> SectPr:
        key = sectattr.ColumnsSpacing
        if sectPr.contains_key(key) and afterChanges.contains_key(key) and sectPr[key] == afterChanges[key]:
            sectPr = clone(sectPr)
            sectPr.remove(key)

        return sectPr

    @staticmethod
    def write(section: Section, writer: INrxWriterContext) -> None:
        sectPr = section.sect_pr
        builder = writer.builder

        builder.start_element("w:sectPr")

        if writer.is_docx:
            builder.write_attribute("w:rsidSect", int_to_hex(sectPr[sectattr.Rsid]))

        if sectPr.format_revision is not None:
            # Write header/footer references.
            NrxSectPrWriter.write_headers_footers(section, writer)

            # Write the AfterChanges attribute collection.
            afterChanges = clone(sectPr)
            afterChanges.accept_format_revision()
            NrxSectPrWriter.write_props(afterChanges, False, writer)

            # Write BeforeChanges attribute collection.
            builder.write_revision_start(sectPr.format_revision, "w:sectPrChange", writer.get_next_annotation_id())

            builder.start_element("w:sectPr")
            if writer.is_docx:
                builder.write_attribute("w:rsidSect", int_to_hex(sectPr[sectattr.Rsid]))

            # WORDSNET-25040 Check if we need to additional handling for certain revised attributes.
            deltaSectPr = NrxSectPrWriter.calculate_before_changes_delta(sectPr, afterChanges)
            if deltaSectPr.count > 0:
                sectPr = clone(sectPr)
                deltaSectPr.expand_to(sectPr)

            sectPr = NrxSectPrWriter.col_spacing_hack(sectPr, afterChanges)

            # Save BeforeChanges attribute collection.
            NrxSectPrWriter.write_props(sectPr, True, writer)

            builder.end_element()  # w:sectPr

            builder.write_revision_end()
        else:
            NrxSectPrWriter.write_headers_footers(section, writer)
            NrxSectPrWriter.write_props(sectPr, False, writer)

        builder.end_element("w:sectPr")

    @staticmethod
    def write_header_footer(section: Section, headerFooterType: HeaderFooterType, writer: INrxWriterContext) -> None:
        headerFooter = section.headers_footers[headerFooterType]
        if (headerFooter is not None) and (not headerFooter.is_linked_to_previous):
            writer.write_header_footer(headerFooter)

    @staticmethod
    def write_headers_footers(section: Section, writer: INrxWriterContext) -> None:
        NrxSectPrWriter.write_header_footer(section, HeaderFooterType.HeaderEven, writer)
        NrxSectPrWriter.write_header_footer(section, HeaderFooterType.HeaderPrimary, writer)
        NrxSectPrWriter.write_header_footer(section, HeaderFooterType.FooterEven, writer)
        NrxSectPrWriter.write_header_footer(section, HeaderFooterType.FooterPrimary, writer)
        NrxSectPrWriter.write_header_footer(section, HeaderFooterType.HeaderFirst, writer)
        NrxSectPrWriter.write_header_footer(section, HeaderFooterType.FooterFirst, writer)

    @staticmethod
    def write_props(attrs: AttrCollection, isChange: bool, writer: INrxWriterContext) -> None:
        # Attributes with null values are not written by the Builder.WriteXXX methods. Null check is performed in the builder.
        builder = writer.builder
        isDocx = writer.is_docx

        pageWidth = None
        pageHeight = None
        orientation = None
        paperCode = None

        marginTop = None
        marginRight = None
        marginBottom = None
        marginLeft = None
        marginHeader = None
        marginFooter = None
        marginGutter = None

        trayFirst = None
        trayOther = None

        bordersZOrder = None
        bordersDisplay = None
        bordersOffset = None
        borderTop = None
        borderLeft = None
        borderBottom = None
        borderRight = None

        lineNumberCountBy = None
        lineNumberStart = None
        lineNumberDistance = None
        lineNumberRestart = None

        pageNumberFormat = None
        pageNumberStart = None
        chapStyle = None
        chapSeparator = None

        colEqualWidth = None
        colSpace = None
        colNum = None
        colSep = None
        columns = None

        gridType = None
        linePitch = None
        charSpace = None

        sectionStart = None
        vertAlign = None

        bidi = None
        rtlGutter = None
        titlePg = None
        formProt = None
        noEndnote = None
        textDirection = None
        footnoteColumns = None

        # This is the main loop to collect the properties.
        for k in range(attrs.count):
            key = attrs.get_key(k)
            value = attrs.get_by_index(k)

            if key == sectattr.Bidi:
                bidi = value
            elif key == sectattr.RtlGutter:
                rtlGutter = value
            elif key == sectattr.DifferentFirstPageHeaderFooter:
                titlePg = value
            elif key == sectattr.Unlocked:
                # WORDSNET-20831 Value that should be written to DOCX should be !SectAttr.Unlocked.
                formProt = not bool(value)
            elif key == sectattr.SuppressEndnotes:
                noEndnote = value
            elif key == sectattr.SectionStart:
                sectionStart = section_start_to_xml(SectionStart(value), isDocx)
            elif key == sectattr.VerticalAlignment:
                vertAlign = page_vertical_alignment_to_xml(PageVerticalAlignment(value))
            elif key == sectattr.TextFlow:
                textDirection = text_orientation_to_xml(
                    from_text_flow(TextFlow(value)),
                    isDocx,
                    writer.compliance,
                )
            # docGrid attributes
            elif key == sectattr.GridType:
                gridType = doc_grid_type_to_xml(SectionLayoutMode(value), isDocx)
            elif key == sectattr.LinePitch:
                linePitch = formatterpal.int_to_xml(int(value))
            elif key == sectattr.CharSpace:
                charSpace = formatterpal.int_to_xml(int(value))
            # pgSz attributes
            elif key == sectattr.PageWidth:
                pageWidth = formatterpal.int_to_xml(int(value))
            elif key == sectattr.PageHeight:
                pageHeight = formatterpal.int_to_xml(int(value))
            elif key == sectattr.Orientation:
                orientation = orientation_to_xml(Orientation(value))
            elif key == sectattr.PaperCode:
                paperCode = formatterpal.int_to_xml(int(value))
            # pgMar attributes
            elif key == sectattr.TopMargin:
                marginTop = formatterpal.int_to_xml(int(value))
            elif key == sectattr.RightMargin:
                marginRight = formatterpal.int_to_xml(int(value))
            elif key == sectattr.BottomMargin:
                marginBottom = formatterpal.int_to_xml(int(value))
            elif key == sectattr.LeftMargin:
                marginLeft = formatterpal.int_to_xml(int(value))
            elif key == sectattr.HeaderDistance:
                # WORDSNET-24518 Write distance as "ushort" value.
                marginHeader = formatterpal.int_to_xml(
                    (mathutil.cast_int_to_short(int(value)) & 0xFFFF)
                )
            elif key == sectattr.FooterDistance:
                marginFooter = formatterpal.int_to_xml(
                    (mathutil.cast_int_to_short(int(value)) & 0xFFFF)
                )
            elif key == sectattr.Gutter:
                marginGutter = formatterpal.int_to_xml(int(value))
            # paperSrc attributes
            elif key == sectattr.FirstPageTray:
                # Written as int number in WordML.
                trayFirst = formatterpal.int_to_xml(int(value))
            elif key == sectattr.OtherPagesTray:
                # Written as int number in WordML.
                trayOther = formatterpal.int_to_xml(int(value))
            # pgBorders attributes
            elif key == sectattr.BorderAlwaysInFront:
                if bool(value):
                    bordersZOrder = "front"
                else:
                    bordersZOrder = "back"
            elif key == sectattr.BorderAppliesTo:
                bordersDisplay = page_border_applies_to_to_xml(PageBorderAppliesTo(value), isDocx)
            elif key == sectattr.BorderDistanceFrom:
                bordersOffset = page_border_distance_from_to_xml(PageBorderDistanceFrom(value))
            elif key == sectattr.BorderTop:
                borderTop = value
            elif key == sectattr.BorderLeft:
                borderLeft = value
            elif key == sectattr.BorderBottom:
                borderBottom = value
            elif key == sectattr.BorderRight:
                borderRight = value
            # lnNumType attributes
            elif key == sectattr.LineNumberCountBy:
                lineNumberCountBy = formatterpal.int_to_xml(int(value))
            elif key == sectattr.LineStartingNumber:
                lineNumberStart = formatterpal.int_to_xml(int(value) - 1)
            elif key == sectattr.LineNumberDistanceFromText:
                lineNumberDistance = formatterpal.int_to_xml(int(value))
            elif key == sectattr.LineNumberRestartMode:
                lineNumberRestart = line_number_restart_mode_to_xml(LineNumberRestartMode(value), isDocx)
            # pgNumType attributes
            elif key == sectattr.PageNumberStyle:
                if isDocx:
                    pageNumberFormat = number_style_to_docx(NumberStyle(value))
                else:
                    pageNumberFormat = number_style_to_wml(NumberStyle(value))
            elif key == sectattr.PageStartingNumber:
                isRestart = bool(attrs.fetch_attr(sectattr.RestartPageNumbering))
                if isRestart:
                    pageNumberStart = formatterpal.int_to_xml(int(value))
            elif key == sectattr.RestartPageNumbering:
                defaultRestartPageNumber = 1
                if (pageNumberStart is None) and bool(value):
                    pageNumberStart = formatterpal.int_to_xml(defaultRestartPageNumber)
            elif key == sectattr.HeadingLevelForChapter:
                chapStyle = formatterpal.int_to_xml(int(value))
            elif key == sectattr.ChapterPageSeparator:
                chapSeparator = chapter_page_separator_to_xml(ChapterPageSeparator(value), isDocx)
            # cols attributes
            elif key == sectattr.ColumnsEvenlySpaced:
                colEqualWidth = value
            elif key == sectattr.ColumnsSpacing:
                colSpace = formatterpal.int_to_xml(int(value))
            elif key == sectattr.ColumnsCount:
                colNum = formatterpal.int_to_xml(int(value))
            elif key == sectattr.ColumnsLineBetween:
                colSep = value
            elif key == sectattr.Columns:
                columns = value
            elif key == sectattr.FootnoteColumns:
                footnoteColumns = int(value)
            # default: do nothing

        if not isChange:
            # Seems that MS Word writes default values in WordML even if they are not set explicitly in DOC.
            # But only in the main attribute set. Change should not contain them.
            if marginHeader is None:
                marginHeader = formatterpal.int_to_xml(
                    int(SectPr.fetch_default_attr(sectattr.HeaderDistance))
                )

            if marginFooter is None:
                marginFooter = formatterpal.int_to_xml(
                    int(SectPr.fetch_default_attr(sectattr.FooterDistance))
                )

            if colSpace is None:
                colSpace = formatterpal.int_to_xml(
                    int(SectPr.fetch_default_attr(sectattr.ColumnsSpacing))
                )

        writer.write_footnote_pr(attrs, False)

        builder.write_val("w:type", sectionStart)

        builder.write_element_with_attributes(
            "w:pgSz",
            "w:w", pageWidth,
            "w:h", pageHeight,
            "w:orient", orientation,
            "w:code", paperCode)

        builder.write_element_with_attributes(
            "w:pgMar",
            "w:top", marginTop,
            "w:right", marginRight,
            "w:bottom", marginBottom,
            "w:left", marginLeft,
            "w:header", marginHeader,
            "w:footer", marginFooter,
            "w:gutter", marginGutter)

        builder.write_element_with_attributes(
            "w:paperSrc",
            "w:first", trayFirst,
            "w:other", trayOther)

        if borderTop is not None or borderLeft is not None or borderBottom is not None or borderRight is not None:
            builder.start_element("w:pgBorders")
            builder.write_attribute("w:zOrder" if isDocx else "w:z-order", bordersZOrder)
            builder.write_attribute("w:display", bordersDisplay)
            builder.write_attribute("w:offsetFrom" if isDocx else "w:offset-from", bordersOffset)
            builder.write_border("w:top", borderTop)
            builder.write_border("w:left", borderLeft)
            builder.write_border("w:bottom", borderBottom)
            builder.write_border("w:right", borderRight)
            builder.end_element()  # w:pgBorders

        builder.write_element_with_attributes(
            "w:lnNumType",
            ("w:countBy" if isDocx else "w:count-by"), lineNumberCountBy,
            "w:start", lineNumberStart,
            "w:distance", lineNumberDistance,
            "w:restart", lineNumberRestart)

        builder.write_element_with_attributes(
            "w:pgNumType",
            "w:fmt", pageNumberFormat,
            "w:start", pageNumberStart,
            ("w:chapStyle" if isDocx else "w:chap-style"), chapStyle,
            ("w:chapSep" if isDocx else "w:chap-sep"), chapSeparator)

        # TODO 6139. See "[MS-OI29500] 2.1.212 Part 1 Section 17.6.4, cols (Column Definitions)".
        # Word restricts the value of the num attribute to a value between 1 and 45.
        if builder.write_element_with_attributes_start(
            "w:cols",
            "w:num", colNum,
            "w:sep", colSep,
            "w:space", colSpace,
            # WORDSNET-28007 Let's do not write the 'equalWidth' attribute if it contains the default value ('true').
            "w:equalWidth", (None if (isinstance(colEqualWidth, bool) and colEqualWidth) else colEqualWidth)):
            if (columns is not None) and columns.has_data:
                for i in range(columns.count):
                    column = columns[i]
                    builder.write_element_with_attributes(
                        "w:col",
                        "w:w", (column.raw_width if column.raw_width > 0 else None),
                        # WORDSNET-24120 Google Docs cannot open a document in the edit mode, if the space attribute
                        # is not defined when cols/equalWidth is false. Let's always write the attribute.
                        "w:space", column.raw_space_after)

            builder.end_element()  # w:cols

        builder.write_val("w:formProt", formProt)

        builder.write_val("w:vAlign", vertAlign)

        builder.write_val("w:noEndnote", noEndnote)

        builder.write_val("w:titlePg", titlePg)

        builder.write_val("w:textDirection" if isDocx else "w:textFlow", textDirection)

        builder.write_val("w:bidi", bidi)

        builder.write_val("w:rtlGutter", rtlGutter)

        builder.write_element_with_attributes(
            "w:docGrid",
            "w:type", gridType,
            ("w:linePitch" if isDocx else "w:line-pitch"), linePitch,
            ("w:charSpace" if isDocx else "w:char-space"), charSpace)

        if isDocx and writer.compliance != OoxmlComplianceCore.Ecma376:
            builder.write_element_with_attributes("w15:footnoteColumns", "w:val", footnoteColumns)