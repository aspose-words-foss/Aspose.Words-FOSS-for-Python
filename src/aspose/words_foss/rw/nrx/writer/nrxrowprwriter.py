from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.rw.nrx.nrxtableutil import nrx_to_table_style_options
from aspose.words_foss.model.nrx.nrxxmlutil import hex_to_int
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.rw.nrx.writer.nrxrowprattrcontainer import NrxRowPrAttrContainer
    from aspose.words_foss.rw.nrx.nrxtableutil import table_style_options_to_nrx
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.formatting import tableattr
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    NrxRowPrAttrContainer = _lazy_import(globals(), 'NrxRowPrAttrContainer', 'aspose.words_foss.rw.nrx.writer.nrxrowprattrcontainer', 'NrxRowPrAttrContainer')
    table_style_options_to_nrx = _lazy_import(globals(), 'table_style_options_to_nrx', 'aspose.words_foss.rw.nrx.nrxtableutil', 'table_style_options_to_nrx')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


def clear_missing_final_attr(source: TablePr, dest: TablePr, attr: int) -> None:
    if source.revised_pr.get_direct_attr(attr, RevisionsView.Final) is None:
        dest.remove(attr)


def get_after_changes(attrs: TablePr) -> TablePr:
    afterChanges = clone(attrs)
    afterChanges.accept_format_revision()

    # AcceptFormatRevision above does not handle the case
    # when an attribute is present in the original version,
    # and is removed in the revised version.
    # This is a straightforward workaround that fixes the problem for TestJira6363.
    # WithBefore present in the revision is removed in the final version.
    clear_missing_final_attr(attrs, afterChanges, tableattr.WidthBefore)
    clear_missing_final_attr(attrs, afterChanges, tableattr.WidthAfter)

    return afterChanges


def get_before_changes(attrs: TablePr) -> TablePr:
    if attrs.has_format_revision:
        # Calculate delta between accepted revision and formatting before changes.
        # If nothing was changed do not write format revision.
        rejectedDelta = clone(attrs)
        accepted = get_after_changes(attrs)

        rejectedDelta.remove_equals(accepted)

        # We do not need format revision because we already calculated delta.
        rejectedDelta.remove(revisionattr.FormatRevision)

        # Do not write format revision if there is nothing to write.
        if rejectedDelta.count > 0:
            # If there were insert or delete revisions they would be preserved.
            rejectedDelta.format_revision = attrs.format_revision
            return rejectedDelta
    elif attrs.has_delete_revision or attrs.has_insert_revision:
        return attrs
    return None


def write(attrs: TablePr, isTblPr: bool, isStyle: bool, context: INrxWriterContext) -> None:
    if attrs is None:
        return

    builder = context.builder

    attrContainer = NrxRowPrAttrContainer(get_after_changes(attrs), isStyle, context)

    beforeChanges = get_before_changes(attrs)

    # AM. Here I handle AllowAutoFit difference between model and DOCX default in revision.
    # We surely have to put unified support for such handling somewhere.
    if beforeChanges is not None:
        if attrContainer.AllowAutoFit is not None and bool(attrContainer.AllowAutoFit):
            beforeChanges.allow_auto_fit = True

    if isTblPr:
        write_table_pr(attrContainer, beforeChanges, builder, isStyle, context, True)
    else:
        if attrContainer.IsDocx:
            # We are writing row properties.
            builder.write_attribute("w:rsidR", attrContainer.rsidR)
            builder.write_attribute("w:rsidTr", attrContainer.rsidTr)

        write_table_pr_ex(attrContainer, beforeChanges, builder, isStyle, context, True)

        write_row_pr(attrContainer, beforeChanges, builder, isStyle, context, True)


def write_common_table_attributes(attrContainer: NrxRowPrAttrContainer, builder: NrxXmlBuilder, isStyle: bool) -> None:
    isIsoStrict = attrContainer.IsDocx and (attrContainer.Compliance == OoxmlComplianceCore.IsoStrict)

    builder.write_length("w:tblW", attrContainer.wPrefferedWidth, isIsoStrict)
    builder.write_val("w:jc", attrContainer.wAlignment)
    builder.write_length("w:tblCellSpacing", attrContainer.wCellSpacing, isIsoStrict)
    builder.write_length("w:tblInd", attrContainer.wLeftIndent, isIsoStrict)

    builder.write_borders(
        "w:tblBorders",
        "w:top", attrContainer.wBorderTop,
        "w:start" if isIsoStrict else "w:left", attrContainer.wBorderLeft,
        "w:bottom", attrContainer.wBorderBottom,
        "w:end" if isIsoStrict else "w:right", attrContainer.wBorderRight,
        "w:insideH", attrContainer.wBorderHorizontal,
        "w:insideV", attrContainer.wBorderVertical)

    builder.write_shd(attrContainer.wShading)

    if not isStyle and not bool(attrContainer.AllowAutoFit):
        builder.write_element_with_attributes(
            "w:tblLayout", "w:type", "fixed" if attrContainer.IsDocx else "Fixed")

    builder.write_margins(
        "w:tblCellMar", attrContainer.marginTop, attrContainer.marginLeft,
        attrContainer.marginBottom, attrContainer.marginRight, isIsoStrict)

    write_table_style_look(attrContainer, builder, isStyle)


def write_iso_strict_table_style_look(options: TableStyleOptions, builder: NrxXmlBuilder) -> None:
    if options == TableStyleOptions.None_:
        return

    # WORDSNET-19326 Write turned off values due to default value is turned on.
    builder.start_element("w:tblLook")
    builder.write_attribute("w:firstColumn", (options & TableStyleOptions.FirstColumn) != 0)
    builder.write_attribute("w:firstRow", (options & TableStyleOptions.FirstRow) != 0)
    builder.write_attribute("w:lastColumn", (options & TableStyleOptions.LastColumn) != 0)
    builder.write_attribute("w:lastRow", (options & TableStyleOptions.LastRow) != 0)
    # In the model this is inverted.
    builder.write_attribute("w:noHBand", (options & TableStyleOptions.RowBands) == 0)
    # In the model this is inverted.
    builder.write_attribute("w:noVBand", (options & TableStyleOptions.ColumnBands) == 0)
    builder.end_element()


def write_revisions(tagName: str, beforeChanges: TablePr, builder: NrxXmlBuilder, isStyle: bool, context: INrxWriterContext, notWmlAnnotation: bool) -> None:
    # There can be Delete or Insert revisions that is why we need to check HasFormatRevision before writing.
    if beforeChanges is not None and beforeChanges.has_format_revision:
        attrContainer = NrxRowPrAttrContainer(beforeChanges, isStyle, context)

        if tagName == "w:tblPrChange":
            if attrContainer.TblPrExCount > 0:
                builder.write_revision_start(
                    beforeChanges.format_revision, tagName, context.get_next_annotation_id())
                write_table_pr(attrContainer, None, builder, isStyle, context, notWmlAnnotation)
                builder.write_revision_end()
        elif tagName == "w:tblPrExChange":
            if attrContainer.TblPrExCount > 0:
                builder.write_revision_start(
                    beforeChanges.format_revision, tagName, context.get_next_annotation_id())
                write_table_pr_ex(attrContainer, None, builder, isStyle, context, notWmlAnnotation)
                builder.write_revision_end()
        elif tagName == "w:trPrChange":
            # Do not write revision if there are no changed attributes.
            if attrContainer.TrPrCount > 0:
                builder.write_revision_start(
                    beforeChanges.format_revision, tagName, context.get_next_annotation_id())
                write_row_pr(attrContainer, None, builder, isStyle, context, notWmlAnnotation)
                builder.write_revision_end()
        else:
            raise ArgumentException("Unexpected tag name.")


def write_row_pr(attrContainer: NrxRowPrAttrContainer, beforeChanges: TablePr, builder: NrxXmlBuilder, isStyle: bool, context: INrxWriterContext, notWmlAnnotation: bool) -> None:
    # Start writing 'w:trPr' if there are attributes in it or if there is Insert or delete revision.
    if attrContainer.TrPrCount > 0 or (
            beforeChanges is not None
            and (beforeChanges.has_delete_revision or beforeChanges.has_insert_revision)):
        isIsoStrict = context.compliance == OoxmlComplianceCore.IsoStrict

        # Do not write  'w:trPr' for Wml annotations.
        if notWmlAnnotation:
            builder.start_element("w:trPr")

        builder.write_val("w:divId", attrContainer.htmlBlockId)

        if attrContainer.GridBefore != 0:
            builder.write_val("w:gridBefore", formatterpal.int_to_xml(attrContainer.GridBefore))

        if attrContainer.GridAfter > 0:
            builder.write_val("w:gridAfter", formatterpal.int_to_xml(attrContainer.GridAfter))

        # It appears that MS Word does not write zero values, regardless of the type.
        if PreferredWidth.has_positive_value(attrContainer.WidthBefore):
            builder.write_length("w:wBefore", attrContainer.WidthBefore, isIsoStrict)

        # It appears that MS Word does not write zero values, regardless of the type.
        if PreferredWidth.has_positive_value(attrContainer.WidthAfter):
            builder.write_length("w:wAfter", attrContainer.WidthAfter, isIsoStrict)

        # Note WordML doesn't support this attribute.
        if attrContainer.Hidden:
            builder.write_empty_element("w:hidden")

        # andrnosk: WORDSNET-9806 There can be explicitly set "w:cantSplit" attribute with zero value.
        # In this case we have to preserve this values as is, like MS Word does.
        if attrContainer.AllowBreakAcrossPages is not None:
            if bool(attrContainer.AllowBreakAcrossPages):
                builder.write_val("w:cantSplit", 0)
            else:
                builder.write_empty_element("w:cantSplit")

        builder.write_element_with_attributes(
            "w:trHeight",
            "w:hRule" if attrContainer.IsDocx else "w:h-rule", attrContainer.wRowHeightRule,
            "w:val", attrContainer.wRowHeight)

        if attrContainer.wHeader is not None:
            if bool(attrContainer.wHeader):
                builder.write_empty_element("w:tblHeader")
            else:
                builder.write_val("w:tblHeader", 0)

        builder.write_length("w:tblCellSpacing", attrContainer.wCellSpacing, isIsoStrict)
        builder.write_val("w:jc", attrContainer.wAlignment)

        write_revisions("w:trPrChange", beforeChanges, builder, isStyle, context, context.is_docx)

        if beforeChanges is not None:
            # Write row delete revision.
            if beforeChanges.has_delete_revision:
                builder.write_revision_start(
                    beforeChanges.delete_revision, context.get_next_annotation_id())
                builder.write_revision_end()

            # Write row insert revision.
            if beforeChanges.has_insert_revision:
                builder.write_revision_start(
                    beforeChanges.insert_revision, context.get_next_annotation_id())
                builder.write_revision_end()

        if notWmlAnnotation:
            builder.end_element()


def write_table_attributes(attrContainer: NrxRowPrAttrContainer, builder: NrxXmlBuilder, context: INrxWriterContext) -> None:
    builder.write_val("w:tblStyle", attrContainer.styleId)
    builder.write_val("w:tblStyleRowBandSize", attrContainer.styleRowBandSize)
    builder.write_val("w:tblStyleColBandSize", attrContainer.styleColBandSize)

    if attrContainer.IsDocx and (context.compliance != OoxmlComplianceCore.Ecma376):

        # WORDSNET-22105 Word does not open document with table title and compatibilityMode < 12 (12 is Word2007).
        mswVersion = context.document.fetch_document_or_glossary_main().compatibility_options.msw_version
        writeTableCaption = (mswVersion == MsWordVersionCore.Unspecified) or (mswVersion > MsWordVersionCore.Word2003)

        # we're writing ISO29500 compliant document
        if writeTableCaption:
            builder.write_val("w:tblCaption", attrContainer.wTblCaption)
        builder.write_val("w:tblDescription", attrContainer.wTblDescription)

    builder.write_element_with_attributes(
        "w:tblpPr",
        "w:leftFromText", attrContainer.wDistanceFromLeft,
        "w:rightFromText", attrContainer.wDistanceFromRight,
        "w:topFromText", attrContainer.wDistanceFromTop,
        "w:bottomFromText", attrContainer.wDistanceFromBottom,
        "w:vertAnchor", attrContainer.wVertAnchor,
        "w:horzAnchor", attrContainer.wHorzAnchor,
        "w:tblpXSpec", attrContainer.wXSpec,
        "w:tblpX", attrContainer.wX,
        "w:tblpYSpec", attrContainer.wYSpec,
        "w:tblpY", attrContainer.wY)

    if not attrContainer.wAllowOverlap:
        builder.write_val("w:tblOverlap", "never" if attrContainer.IsDocx else "Never")

    if attrContainer.wBidi:
        builder.write_empty_element("w:bidiVisual")


def write_table_pr(attrContainer: NrxRowPrAttrContainer, beforeChanges: TablePr, builder: NrxXmlBuilder, isStyle: bool, context: INrxWriterContext, notWmlAnnotation: bool) -> None:
    # We are writing table properties. Start writing tblPr.
    # Do not write  'w:tblPr' for Wml annotations according to spec.
    if notWmlAnnotation:
        builder.start_element("w:tblPr")

    write_table_attributes(attrContainer, builder, context)

    # Write common attributes for 'w:tblPr'.
    if attrContainer.TblPrExCount > 0:
        write_common_table_attributes(attrContainer, builder, isStyle)

    write_revisions("w:tblPrChange", beforeChanges, builder, isStyle, context, context.is_docx)

    if notWmlAnnotation:
        builder.end_element()


def write_table_pr_ex(attrContainer: NrxRowPrAttrContainer, beforeChanges: TablePr, builder: NrxXmlBuilder, isStyle: bool, context: INrxWriterContext, notWmlAnnotation: bool) -> None:
    # Start writing 'w:tblPrEx' if there are attributes in it.
    # WORDSNET-14969 Style can not contain "w:tblPrEx" element according to OOXML spec.
    if isStyle or attrContainer.TblPrExCount <= 0:
        return

    # Do not write 'w:tblPrEx' for Wml annotations.
    if notWmlAnnotation:
        builder.start_element("w:tblPrEx")

    # Write common attributes for 'w:tblPrEx'
    write_common_table_attributes(attrContainer, builder, isStyle)

    write_revisions("w:tblPrExChange", beforeChanges, builder, isStyle, context, context.is_docx)

    if notWmlAnnotation:
        builder.end_element()


def write_table_style_look(attrContainer: NrxRowPrAttrContainer, builder: NrxXmlBuilder, isStyle: bool) -> None:
    # Table style options default for WML is different than in Model.
    if not attrContainer.IsDocx and not isStyle:
        if attrContainer.wStyleLook is None:
            # In case explicit table style option is missed write model default.
            builder.write_val(
                "w:tblLook",
                formatterpal.int_to_str_x_4(table_style_options_to_nrx(TableStyleOptions.Default)))
        elif attrContainer.wStyleLook != formatterpal.int_to_str_x_4(
                table_style_options_to_nrx(TableStyleOptions.Default2003)):
            # Word doesn't write format default value. So we write only non-default too.
            builder.write_val("w:tblLook", attrContainer.wStyleLook)
    else:
        # DOCX default is the same as Model default so write as usual.
        if attrContainer.wStyleLook is None:
            return

        if attrContainer.IsDocx and (attrContainer.Compliance == OoxmlComplianceCore.IsoStrict):
            options = nrx_to_table_style_options(hex_to_int(attrContainer.wStyleLook))
            write_iso_strict_table_style_look(options, builder)
        else:
            builder.write_val("w:tblLook", attrContainer.wStyleLook)