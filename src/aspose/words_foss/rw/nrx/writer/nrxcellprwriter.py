from __future__ import annotations

from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.tables import cellmerge
    from aspose.words_foss.model.tables import cellverticalalignment
    from aspose.words_foss.rw.nrx import nrxtableenum
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from aspose.words_foss.model.tables import preferredwidth
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.text import textorientation
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    cellmerge = _lazy_import(globals(), 'cellmerge', 'aspose.words_foss.model.tables', 'cellmerge')
    cellverticalalignment = _lazy_import(globals(), 'cellverticalalignment', 'aspose.words_foss.model.tables', 'cellverticalalignment')
    nrxtableenum = _lazy_import(globals(), 'nrxtableenum', 'aspose.words_foss.rw.nrx', 'nrxtableenum')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')
    preferredwidth = _lazy_import(globals(), 'preferredwidth', 'aspose.words_foss.model.tables', 'preferredwidth')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    textorientation = _lazy_import(globals(), 'textorientation', 'aspose.words_foss.model.text', 'textorientation')


def write(cellPr: CellPr, context: INrxWriterContext) -> None:
    if cellPr is None:
        return

    if cellPr.count == 0:
        return

    attrs = cellPr
    builder = context.builder

    builder.start_element("w:tcPr")

    if attrs.format_revision is not None:
        # Calculate and write the AfterChanges attribute collection.
        after_changes = attrcollectionextension.clone(attrs)
        after_changes.accept_format_revision()
        write_props(after_changes, context)

        # IN. It seems that MS Word writes edit revision for cells twice.
        # One time in cellPr and second time in revised cellPr.
        delete_revision = attrs.delete_revision
        edit_revision = delete_revision if delete_revision is not None else attrs.insert_revision
        if edit_revision is not None:
            builder.write_cell_revision(edit_revision, context.get_next_annotation_id())

        # Write the revision
        builder.write_revision_start(attrs.format_revision, "w:tcPrChange", context.get_next_annotation_id())

        # Write the BeforeChanges attribute collection.
        if context.is_docx:
            builder.start_element("w:tcPr")

        write_props(attrs, context)

        if edit_revision is not None:
            builder.write_cell_revision(edit_revision, context.get_next_annotation_id())

        if context.is_docx:
            builder.end_element()  # w:tcPr

        builder.write_revision_end()
    else:
        delete_revision = attrs.delete_revision
        edit_revision = delete_revision if delete_revision is not None else attrs.insert_revision
        if edit_revision is not None:
            builder.write_cell_revision(edit_revision, context.get_next_annotation_id())

        write_props(attrs, context)

    builder.end_element()


def write_props(attrs: AttrCollection, context: INrxWriterContext) -> None:
    is_docx = context.is_docx
    is_iso_strict = is_docx and (context.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict)
    builder = context.builder

    preferred_width = None

    m_h_merge = None
    m_v_merge = None

    bdr_top = None
    bdr_left = None
    bdr_bottom = None
    bdr_right = None
    bdr_tlbr = None
    bdr_trbl = None
    bdr_inside_h = None
    bdr_inside_v = None

    m_shading = None
    m_no_wrap = None

    margin_top = None
    margin_left = None
    margin_bottom = None
    margin_right = None

    text_direction = None
    fit_text = None
    v_align = None
    hide_mark = None

    grid_span = None

    # This is the main loop to collect the properties.
    for k in range(attrs.count):
        key = attrs.get_key(k)
        value = attrs.get_by_index(k)

        if key == cellattr.PreferredWidth:
            preferred_width = value
        elif key == cellattr.HorizontalMerge:
            m_h_merge = nrxtableenum.cell_merge_to_xml(cellmerge.CellMerge(value))
        elif key == cellattr.VerticalMerge:
            m_v_merge = nrxtableenum.cell_merge_to_xml(cellmerge.CellMerge(value))
        elif key == cellattr.BorderTop:
            bdr_top = value
        elif key == cellattr.BorderLeft:
            bdr_left = value
        elif key == cellattr.BorderBottom:
            bdr_bottom = value
        elif key == cellattr.BorderRight:
            bdr_right = value
        elif key == cellattr.BorderDiagonalDown:
            bdr_tlbr = value
        elif key == cellattr.BorderDiagonalUp:
            bdr_trbl = value
        elif key == cellattr.BorderHorizontal:
            bdr_inside_h = value
        elif key == cellattr.BorderVertical:
            bdr_inside_v = value
        elif key == cellattr.Shading:
            m_shading = value
        elif key == cellattr.TopPadding:
            margin_top = preferredwidth.PreferredWidth.from_twips_safe(int(value))
        elif key == cellattr.LeftPadding:
            margin_left = preferredwidth.PreferredWidth.from_twips_safe(int(value))
        elif key == cellattr.BottomPadding:
            margin_bottom = preferredwidth.PreferredWidth.from_twips_safe(int(value))
        elif key == cellattr.RightPadding:
            margin_right = preferredwidth.PreferredWidth.from_twips_safe(int(value))
        elif key == cellattr.WrapText:
            m_no_wrap = not bool(value)
        elif key == cellattr.HideMark:
            if bool(value):
                hide_mark = True
        elif key == cellattr.FitText:
            fit_text = bool(value)
        elif key == cellattr.Orientation:
            text_direction = styleconvertutil.text_orientation_to_xml(
                textorientation.TextOrientation(value),
                is_docx,
                context.compliance)
        elif key == cellattr.VerticalAlignment:
            v_align = nrxtableenum.cell_vertical_alignment_to_xml(
                cellverticalalignment.CellVerticalAlignment(value))
        elif key == revisionattr.FormatRevision:
            # RK It looks like we are not writing table revisions yet?
            pass
        elif key == cellattr.Sys_CellSpan:
            grid_span = int(value)
        else:
            pass

    # RK We do not write w:cnfStyle. It is a calculated attribute to help consumers.

    builder.write_length("w:tcW", preferred_width, is_iso_strict)

    # RK We do not output both gridSpan and hmerge on the same cell because is is wrong.
    # andrnosk: WORDSNET-4633 Do not output gridspan if hmerge is restart.
    # Such situation occurs when read ODT with horizontally merged cells.
    if m_h_merge != "restart" and grid_span is not None and int(grid_span) > 1:
        builder.write_val("w:gridSpan", grid_span)

    h_merge_elem = "w:hMerge" if is_docx else "w:hmerge"
    if m_h_merge == "continue":
        builder.write_empty_element(h_merge_elem)
    else:
        builder.write_val(h_merge_elem, m_h_merge)

    v_merge_elem = "w:vMerge" if is_docx else "w:vmerge"
    if m_v_merge == "continue":
        builder.write_empty_element(v_merge_elem)
    else:
        builder.write_val(v_merge_elem, m_v_merge)

    builder.write_borders(
        "w:tcBorders",
        "w:top", bdr_top,
        "w:start" if is_iso_strict else "w:left", bdr_left,
        "w:bottom", bdr_bottom,
        "w:end" if is_iso_strict else "w:right", bdr_right,
        "w:insideH", bdr_inside_h,
        "w:insideV", bdr_inside_v,
        "w:tl2br", bdr_tlbr,
        "w:tr2bl", bdr_trbl)

    builder.write_shd(m_shading)

    builder.write_val("w:noWrap", m_no_wrap)
    builder.write_margins("w:tcMar", margin_top, margin_left, margin_bottom, margin_right, is_iso_strict)
    builder.write_val("w:textDirection" if is_docx else "w:textFlow", text_direction)
    builder.write_val("w:tcFitText", fit_text)
    builder.write_val("w:vAlign", v_align)
    builder.write_val("w:hideMark", hide_mark)