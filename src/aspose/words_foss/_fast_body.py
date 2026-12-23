"""Fast paths of the port's readers of the document body structure."""
from __future__ import annotations

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_attrs, _fast_styles

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_next_text_child = _fast_paths.next_text_child
_on_element = _fast_styles._on_element
_hex_int = _fast_styles._hex_int
_pr_ok = _fast_attrs.pr_ok
_set_attr = _fast_attrs.set_attr
_INT_MIN = -2147483648

_DocxParaReader = None
_DocxInlineReader = _DocxRunReader = _DocxCellReader = _DocxDocumentReaderBase = None
_RunBase = _CellBase = _CellPrBase = None
_Paragraph = _RunPr = _Cell = _Row = _Attr = None
_PARAGRAPH = _CELL = _ROW = None
_STYLE_PARAGRAPH = None
_ENDNOTE = _FOOTNOTE = None
_K_RSID_P = _K_RSID_R = _K_RSID_R_PR = _K_RSID_TR = 0
_clone = _formatrevisionutil = _docxreaderfactory = _docxbookmarkreader = _docxcommentsreader = None
_docxrowreader = _docxrowprreader = _docxtableprreader = _docxtablereader = _nrxtablegrid = None
_TAB = _PARAGRAPH_BREAK = _OPTIONAL_HYPHEN = _NON_BREAKING_HYPHEN = None
_FOOTNOTE_REF = _SEPARATOR = _CONTINUATION = _ANNOTATION_REF = None
_CRLF = _SPACE = _LF_CHAR = _LF = _CR = _DEFAULT_TEXT_INPUT = None
_TEXT_STRIP = None

_PA_PARA_ID, _PA_TEXT_ID, _PA_RSID_P, _PA_RSID_R, _PA_RSID_R_DEFAULT, _PA_RSID_R_PR = range(6)
_P_ATTRS = {"paraId": _PA_PARA_ID, "textId": _PA_TEXT_ID, "rsidP": _PA_RSID_P, "rsidR": _PA_RSID_R,
            "rsidRDefault": _PA_RSID_R_DEFAULT, "rsidRPr": _PA_RSID_R_PR}

(_R_RPR, _R_FONTS, _R_RUBY, _R_TEXT, _R_FLD_CHAR, _R_TAB, _R_CR, _R_SOFT_HYPHEN, _R_NB_HYPHEN, _R_SYM, _R_ENDNOTE,
 _R_FOOTNOTE, _R_NOTE_REF, _R_SEPARATOR, _R_CONTINUATION, _R_COMMENT, _R_ANNOTATION_REF, _R_PG_NUM, _R_ALTERNATE,
 _R_PTAB, _R_COMMENT_START, _R_COMMENT_END, _R_BR) = range(23)
_R_CHILDREN = {
    "rPr": _R_RPR, "rFonts": _R_FONTS, "ruby": _R_RUBY, "t": _R_TEXT, "instrText": _R_TEXT, "delText": _R_TEXT,
    "delInstrText": _R_TEXT, "fldChar": _R_FLD_CHAR, "tab": _R_TAB, "cr": _R_CR, "softHyphen": _R_SOFT_HYPHEN,
    "noBreakHyphen": _R_NB_HYPHEN, "sym": _R_SYM, "endnoteReference": _R_ENDNOTE, "endnote": _R_ENDNOTE,
    "footnoteReference": _R_FOOTNOTE, "footnote": _R_FOOTNOTE, "footnoteRef": _R_NOTE_REF,
    "endnoteRef": _R_NOTE_REF, "separator": _R_SEPARATOR, "continuationSeparator": _R_CONTINUATION,
    "commentReference": _R_COMMENT, "annotation": _R_COMMENT, "content": _R_COMMENT,
    "annotationRef": _R_ANNOTATION_REF, "pgNum": _R_PG_NUM, "AlternateContent": _R_ALTERNATE, "ptab": _R_PTAB,
    "commentRangeStart": _R_COMMENT_START, "commentRangeEnd": _R_COMMENT_END,
    # not in the port's dispatch: read_text_level_element reads it
    "br": _R_BR,
}
# Elements the port passes over (it recurses into them, which does nothing when they are empty).
_PASSED_OVER = frozenset(("proofErr", "lastRenderedPageBreak"))


def _bind():
    """Take the port's classes, functions and keys (first call)."""
    global _DocxParaReader, _DocxInlineReader, _DocxRunReader, _DocxCellReader, _DocxDocumentReaderBase
    global _RunBase, _CellBase, _CellPrBase, _Paragraph, _RunPr, _Cell, _Row, _Attr, _PARAGRAPH, _CELL, _ROW
    global _STYLE_PARAGRAPH, _ENDNOTE, _FOOTNOTE, _K_RSID_P, _K_RSID_R, _K_RSID_R_PR, _K_RSID_TR
    global _clone, _formatrevisionutil, _docxreaderfactory, _docxbookmarkreader, _docxcommentsreader
    global _docxrowreader, _docxrowprreader, _docxtableprreader, _docxtablereader, _nrxtablegrid
    global _TAB, _PARAGRAPH_BREAK, _OPTIONAL_HYPHEN, _NON_BREAKING_HYPHEN, _FOOTNOTE_REF, _SEPARATOR, _CONTINUATION
    global _ANNOTATION_REF, _CRLF, _SPACE, _LF_CHAR, _LF, _CR, _DEFAULT_TEXT_INPUT, _TEXT_STRIP
    from dotnet.xml.xmltextreader import _Attr as Attr
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.formatting import attrcollectionextension, fontattr, paraattr, tableattr
    from aspose.words_foss.model.nodes.nodetype import NodeType
    from aspose.words_foss.model.styles.styletype import StyleType
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.text import controlchar as cc
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.rw import formatrevisionutil
    from aspose.words_foss.rw.docx.reader import (docxbookmarkreader, docxcommentsreader, docxreaderfactory,
                                                  docxrowprreader, docxrowreader, docxtableprreader, docxtablereader)
    from aspose.words_foss.rw.docx.reader.docxcellreader import DocxCellReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader
    from aspose.words_foss.rw.docx.reader.docxrunreader import DocxRunReader
    from aspose.words_foss.rw.nrx import nrxtablegrid
    from aspose.words_foss.rw.nrx.reader.nrxcellprreaderbase import NrxCellPrReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxcellreaderbase import NrxCellReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    _DocxInlineReader, _DocxRunReader, _DocxCellReader = DocxInlineReader, DocxRunReader, DocxCellReader
    _DocxDocumentReaderBase = DocxDocumentReaderBase
    _RunBase, _CellBase, _CellPrBase = NrxRunReaderBase, NrxCellReaderBase, NrxCellPrReaderBase
    _Paragraph, _RunPr, _Cell, _Row, _Attr = Paragraph, RunPr, Cell, Row, Attr
    _PARAGRAPH, _CELL, _ROW = NodeType.Paragraph, NodeType.Cell, NodeType.Row
    _STYLE_PARAGRAPH = StyleType.Paragraph
    _ENDNOTE, _FOOTNOTE = FootnoteType.Endnote, FootnoteType.Footnote
    _K_RSID_P, _K_RSID_R, _K_RSID_R_PR = paraattr.RsidP, fontattr.RsidR, fontattr.RsidRPr
    _K_RSID_TR = tableattr.RsidTr
    _clone, _formatrevisionutil = attrcollectionextension.clone, formatrevisionutil
    _docxreaderfactory, _docxbookmarkreader, _docxcommentsreader = docxreaderfactory, docxbookmarkreader, \
        docxcommentsreader
    _docxrowreader, _docxrowprreader, _docxtableprreader = docxrowreader, docxrowprreader, docxtableprreader
    _docxtablereader, _nrxtablegrid = docxtablereader, nrxtablegrid
    _TAB, _PARAGRAPH_BREAK, _OPTIONAL_HYPHEN, _NON_BREAKING_HYPHEN = (cc.Tab, cc.ParagraphBreak, cc.OptionalHyphen,
                                                                      cc.NonBreakingHyphen)
    _FOOTNOTE_REF, _SEPARATOR = cc.FootnoteRefChar, cc.FootnoteSeparatorChar
    _CONTINUATION, _ANNOTATION_REF = cc.FootnoteContinuationChar, cc.AnnotationRefChar
    _CRLF, _SPACE, _LF_CHAR, _LF, _CR = cc.CrLf, cc.Space, cc.LineFeedChar, cc.Lf, cc.Cr
    _DEFAULT_TEXT_INPUT = cc.DefaultTextInputChar
    _TEXT_STRIP = "".join(NrxRunReaderBase._NrxRunReaderBase__whitespace_chars)
    _DocxParaReader = DocxParaReader
    return DocxParaReader


def _bound() -> bool:
    if _DocxParaReader is None:
        _bind()
    return True


def _on_node(xml_reader):
    """The ``XmlTextReader`` for a children loop that starts with ``move_to_element()``."""
    inner = _on_element(xml_reader)
    if inner is not None:
        return inner
    if type(xml_reader) is not _fast_styles._DocxXmlReader:
        return None
    if xml_reader._AnyXmlReader__use_full_element_name is not False:
        return None
    inner = xml_reader._AnyXmlReader__reader
    if type(inner) is not _fast_styles._XmlTextReader:
        return None
    view = inner._view
    at = inner._at
    attrs = inner._attrs
    if _Attr is None:
        _bind()
    if type(view) is not _Attr or type(at) is not int or not 0 <= at < len(attrs) or attrs[at] is not view:
        return None
    inner._at = -1
    inner._view = None
    return inner


def _end_on_last(inner) -> None:
    """The reader where the port's attribute loop leaves it."""
    attrs = inner._attrs
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]


def read_p_attributes(reader, para):
    """Fast path of ``DocxParaReader.read_p_element_attributes``."""
    if _DocxDocumentReaderBase is None:
        _bind()
    if not isinstance(reader, _DocxDocumentReaderBase):
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    para_pr = para.para_pr
    break_pr = para.paragraph_break_run_pr
    if not _pr_ok(para_pr) or not _pr_ok(break_pr):
        return _DECLINED
    kinds = _P_ATTRS
    for a in inner._attrs:
        if a.prefix == "xmlns":
            continue
        kind = kinds.get(a.local)
        if kind is None:
            continue
        v = _hex_int(a.value)
        if kind == _PA_PARA_ID:
            if v > 0:
                reader.map_para_id(v, para)
        elif kind == _PA_TEXT_ID:
            para.text_id = v
        elif v != _INT_MIN:
            if kind == _PA_RSID_P:
                _set_attr(para_pr, _K_RSID_P, v)
            elif kind == _PA_RSID_R:
                _set_attr(break_pr, _K_RSID_R, v)
            elif kind == _PA_RSID_R_DEFAULT:
                xml_reader.rsid_r_default = v
            else:
                _set_attr(break_pr, _K_RSID_R_PR, v)
    _end_on_last(inner)
    return None


def read_paragraph(para_reader, reader):
    """Fast path of ``DocxParaReader.read``."""
    if type(para_reader) is not _DocxParaReader:
        if _DocxParaReader is not None or type(para_reader) is not _bind():
            return _DECLINED
    inline_reader = para_reader._DocxParaReader__inline_reader
    run_reader = _docxreaderfactory.run_reader()
    if type(inline_reader) is not _DocxInlineReader or type(run_reader) is not _DocxRunReader:
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    is_section_break = False
    para = _Paragraph(reader.document)
    reader.add_and_push_container(para)
    _RunBase.flush_run(reader, _RunPr())
    reader.flush_pending_inlines()
    reader.flush_pending_cross_structure_annotations()
    reader.flush_pending_markup(para)
    if reader.GlobalParaPr.count > 0:
        reader.GlobalParaPr.expand_to(para.para_pr)
        reader.GlobalParagraphBreakRunPr.expand_to(para.paragraph_break_run_pr)
        reader.GlobalParaPr.clear()
        reader.GlobalParagraphBreakRunPr.clear()
    if not reader.load_options.skip_formatting:
        if read_p_attributes(reader, para) is _DECLINED:
            _DocxParaReader._read_p_element_attributes_port(reader, para)
    if inner._view is not None:
        inner._at = -1
        inner._view = None
    para_pr_reader = para_reader._DocxParaReader__para_pr_reader
    while _next_child(inner, "p"):
        local = inner._local
        if local == "r":
            run_reader.read_core(reader, _RunPr())
        elif local == "pPr":
            is_section_break = para_pr_reader.read(reader, para.para_pr, para.paragraph_break_run_pr)
        elif local == "rPr":
            run_reader.read_text_level_element(reader, para.paragraph_break_run_pr)
        elif local == "bookmarkStart":
            _docxbookmarkreader.read_start(reader)
        elif local == "bookmarkEnd":
            _docxbookmarkreader.read_end(reader)
        elif local in _PASSED_OVER and inner._empty:
            pass
        else:
            inline_reader.read_child(reader)
    reader.apply_default_style(para.para_pr, _STYLE_PARAGRAPH)
    xml_reader.rsid_r_default = 0
    xml_reader.possible_sdt_end = reader.cur_container
    _formatrevisionutil.convert_to_positive_difference(reader.cur_container)
    reader.pop_container(_PARAGRAPH)
    return is_section_break


def read_run(run_reader, reader, run_pr):
    """Fast path of ``NrxRunReaderBase.read_core``."""
    if type(run_reader) is not _DocxRunReader:
        if _DocxParaReader is not None or not _bound() or type(run_reader) is not _DocxRunReader:
            return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    if run_pr is None:
        run_pr = _RunPr()
    if not _pr_ok(run_pr):
        return _DECLINED
    if not reader.load_options.skip_formatting:
        for a in inner._attrs:
            if a.prefix == "xmlns":
                continue
            local = a.local
            if local == "rsidR":
                v = _hex_int(a.value)
                if v != _INT_MIN and v != xml_reader.rsid_r_default:
                    _set_attr(run_pr, _K_RSID_R, v)
            elif local == "rsidRPr":
                v = _hex_int(a.value)
                if v != _INT_MIN:
                    _set_attr(run_pr, _K_RSID_R_PR, v)
        _end_on_last(inner)
    run_reader.read_r_children(reader, run_pr, False)
    run_reader.flush_run(reader, run_pr)
    return None


def read_run_children(run_reader, reader, run_pr, self_recursive):
    """Fast path of ``NrxRunReaderBase.read_r_children``."""
    if type(run_reader) is not _DocxRunReader:
        if _DocxParaReader is not None or not _bound() or type(run_reader) is not _DocxRunReader:
            return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_node(xml_reader)
    if inner is None:
        return _DECLINED
    create_new_run = False
    is_run_created = False
    tag = inner._local
    run_pr_reader = run_reader._NrxRunReaderBase__run_pr_reader
    builder = xml_reader.run_text_builder
    children = _R_CHILDREN
    while _next_child(inner, tag):
        name = inner._local
        kind = children.get(name)
        if kind is None:
            if not run_reader.read_text_level_element(reader, run_pr):
                run_reader.read_r_children(reader, run_pr, True)
        elif kind == _R_TEXT:
            run_reader.read_text(reader, run_pr)
            create_new_run = True
        elif kind == _R_RPR:
            if create_new_run:
                run_reader.flush_run(reader, run_pr)
                run_pr = _RunPr()
                create_new_run = False
                is_run_created = True
            run_pr_reader.read(reader, run_pr)
        elif kind == _R_TAB:
            if not self_recursive:
                builder.append(_TAB)
                create_new_run = True
        elif kind == _R_BR:
            builder.append(_RunBase.read_break(xml_reader, run_pr))
        elif kind == _R_FONTS:
            run_pr_reader.read_fonts(xml_reader, run_pr)
        elif kind == _R_RUBY:
            run_reader.read_ruby(reader, run_pr)
        elif kind == _R_FLD_CHAR:
            run_reader.flush_run(reader, run_pr)
            run_pr = _clone(run_pr)
            run_reader.read_fld_char(reader, run_pr)
            run_pr = _clone(run_pr)
        elif kind == _R_CR:
            builder.append(_PARAGRAPH_BREAK)
        elif kind == _R_SOFT_HYPHEN:
            builder.append(_OPTIONAL_HYPHEN)
        elif kind == _R_NB_HYPHEN:
            builder.append(_NON_BREAKING_HYPHEN)
        elif kind == _R_SYM:
            run_reader.read_symbol(reader, run_pr)
            run_pr = _clone(run_pr)
            is_run_created = True
        elif kind == _R_ENDNOTE:
            if run_reader.read_footnote(reader, run_pr, _ENDNOTE):
                break
        elif kind == _R_FOOTNOTE:
            if run_reader.read_footnote(reader, run_pr, _FOOTNOTE):
                break
        elif kind == _R_NOTE_REF:
            _RunBase.read_special_char(reader, run_pr, _FOOTNOTE_REF)
        elif kind == _R_SEPARATOR:
            _RunBase.read_special_char(reader, run_pr, _SEPARATOR)
        elif kind == _R_CONTINUATION:
            _RunBase.read_special_char(reader, run_pr, _CONTINUATION)
        elif kind == _R_COMMENT:
            if not reader.is_equation_xml_reader:
                run_reader.read_comment(reader, run_pr)
        elif kind == _R_ANNOTATION_REF:
            _RunBase.read_special_char(reader, run_pr, _ANNOTATION_REF)
        elif kind == _R_PG_NUM:
            _RunBase.read_legacy_page_number(reader, run_pr)
        elif kind == _R_ALTERNATE:
            run_reader.read_alternate_content(reader, _clone(run_pr))
        elif kind == _R_PTAB:
            _RunBase.read_absolute_position_tab(reader, run_pr)
        elif kind == _R_COMMENT_START:
            run_reader.flush_run(reader, run_pr)
            _docxcommentsreader.read_comment_range_start(reader)
        else:
            run_reader.flush_run(reader, run_pr)
            _docxcommentsreader.read_comment_range_end(reader)
    if is_run_created:
        run_reader.flush_run(reader, run_pr)
    return None


def read_text(run_reader, reader, run_pr):
    """Fast path of ``NrxRunReaderBase.read_text``."""
    if type(run_reader) is not _DocxRunReader:
        if _DocxParaReader is not None or not _bound() or type(run_reader) is not _DocxRunReader:
            return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    element = inner._local
    preserve = reader.preserve_space
    if not preserve:
        space = ""
        for a in inner._attrs:
            if a.local == "space":
                space = a.value
                break
        preserve = space == "preserve" or element != "t"
    builder = xml_reader.run_text_builder
    while _next_text_child(inner, element):
        name = inner._local
        if name == "":
            t = inner._value
            t = t.replace(_CRLF, _SPACE)
            t = t.lstrip(_LF_CHAR)
            t = t.replace(_LF, _SPACE)
            t = t.replace(_CR, _SPACE)
            if not preserve:
                t = t.strip(_TEXT_STRIP)
                t = t.replace("\t", " ")
            if len(t) == 1 and t[0] == _DEFAULT_TEXT_INPUT:
                _RunBase.read_special_char(reader, run_pr, t[0])
            elif not (t[:1] == "\r" and _RunBase.is_java_woodstox_whitespace(t)):
                builder.append(t)
        elif name == "noBreakHyphen":
            builder.append(_NON_BREAKING_HYPHEN)
        elif name == "p":
            run_reader.resilient_para_read(reader, run_pr)
        elif name == "tbl":
            run_reader.resilient_table_read(reader)
        else:
            run_reader.read_text_level_element(reader, run_pr)
    return None


def read_cell(cell_reader, reader):
    """Fast path of ``NrxCellReaderBase.read``."""
    if type(cell_reader) is not _DocxCellReader:
        if _DocxParaReader is not None or not _bound() or type(cell_reader) is not _DocxCellReader:
            return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    cell = _Cell(reader.document)
    reader.add_and_push_container(cell)
    cell_pr_reader = cell_reader._NrxCellReaderBase__cell_pr_reader
    story_reader = cell_reader._NrxCellReaderBase__story_reader
    while _next_child(inner, "tc"):
        local = inner._local
        if local == "tcPr":
            cell_pr_reader.read(reader, cell.cell_pr)
        elif local == "pPr":
            cell_reader._NrxCellReaderBase__para_pr_reader.read(reader, reader.GlobalParaPr,
                                                                reader.GlobalParagraphBreakRunPr)
        elif local == "tcW":
            cell.cell_pr.set_preferred_width_and_width(xml_reader.read_length(reader.compliance_info))
        elif local == "hMerge":
            _CellPrBase.read_h_merge(xml_reader, cell.cell_pr)
        elif (not reader.is_docx
              or not reader.load_options.skip_formatting
              or cell.parent_table.allow_auto_fit
              or not _CellBase.is_continue_h_merging_cell(cell)):
            story_reader.read_child(reader)
    reader.pop_container(_CELL)
    return None


def read_row(reader, table_pr):
    """Fast path of ``docxrowreader.read``."""
    if _DocxParaReader is None:
        _bind()
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    row_pr = _clone(table_pr)
    row = _Row(reader.document, row_pr)
    reader.add_and_push_container(row)
    if not reader.load_options.skip_formatting:
        fast = _pr_ok(row_pr)
        for a in inner._attrs:
            if a.prefix == "xmlns":
                continue
            local = a.local
            if local == "rsidTr":
                v = _hex_int(a.value)
                if v != _INT_MIN:
                    if fast:
                        _set_attr(row_pr, _K_RSID_TR, v)
                    else:
                        row_pr.set_attr(_K_RSID_TR, v)
            elif local == "paraId":
                row.para_id = _hex_int(a.value)
            elif local == "textId":
                row.text_id = _hex_int(a.value)
        _end_on_last(inner)
    _docxrowreader.read_children(reader, row_pr)
    reader.flush_pending_paragraphs(row)
    if reader.GlobalRowPr.count > 0:
        reader.GlobalRowPr.expand_to(row_pr)
        reader.GlobalRowPr.clear()
    reader.pop_container(_ROW)
    if not reader.load_options.skip_formatting:
        _nrxtablegrid.table_grid_to_cell_widths(row, reader.TablesWithMissedTableGrid)
    return None


def read_row_children(reader, row_pr):
    """Fast path of ``docxrowreader.read_children``."""
    if _DocxParaReader is None:
        _bind()
    inner = _on_node(reader.xml_reader)
    if inner is None:
        return _DECLINED
    tag = inner._local
    cell_reader = _docxreaderfactory.cell_reader()
    while _next_child(inner, tag):
        local = inner._local
        if local == "tc":
            cell_reader.read(reader)
            cur = reader.cur_container
            if cur is not None and cur.node_type == _ROW:
                reader.flush_pending_paragraphs(cur.last_cell)
        elif local == "trPr":
            _docxrowprreader.read(reader, row_pr)
        elif local == "tblPrEx":
            _docxtableprreader.read_tbl_pr_ex(reader, row_pr)
        else:
            _docxrowreader.read_child(reader, row_pr)
    return None


def read_table_children(reader, table_pr):
    """Fast path of ``docxtablereader.read_children``."""
    if _DocxParaReader is None:
        _bind()
    inner = _on_node(reader.xml_reader)
    if inner is None:
        return _DECLINED
    tag = inner._local
    while _next_child(inner, tag):
        local = inner._local
        if local == "tr":
            _docxrowreader.read(reader, table_pr)
        elif local == "tblPr":
            _docxtableprreader.read_tbl_pr(reader, table_pr)
        elif local == "tblGrid":
            xml_reader = reader.xml_reader
            if reader.load_options.skip_formatting:
                xml_reader.ignore_element_no_warn()
            else:
                _nrxtablegrid.read_tbl_grid(xml_reader, reader.cur_container.table_pr, reader.compliance_info)
        else:
            _docxtablereader.read_child(reader, table_pr)
    return None
