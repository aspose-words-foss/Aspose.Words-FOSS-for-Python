from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.docx.reader.docxhyperlinkreader import DocxHyperlinkReader
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader
    from aspose.words_foss.rw.docx.reader.docxsmarttagreader import DocxSmartTagReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.sections.textcolumn import TextColumn
    from aspose.words_foss.model.sections.textcolumncollectioninternal import TextColumnCollectionInternal
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.nrx import nrxsectenum
    from aspose.words_foss.rw.nrx.reader import nrxsettingsreader
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.sections import textfloworientationconverter
    from aspose.words_foss.rw.nrx import wmlenum
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DocxHyperlinkReader = _lazy_import(globals(), 'DocxHyperlinkReader', 'aspose.words_foss.rw.docx.reader.docxhyperlinkreader', 'DocxHyperlinkReader')
    DocxInlineReader = _lazy_import(globals(), 'DocxInlineReader', 'aspose.words_foss.rw.docx.reader.docxinlinereader', 'DocxInlineReader')
    DocxParaReader = _lazy_import(globals(), 'DocxParaReader', 'aspose.words_foss.rw.docx.reader.docxparareader', 'DocxParaReader')
    DocxSmartTagReader = _lazy_import(globals(), 'DocxSmartTagReader', 'aspose.words_foss.rw.docx.reader.docxsmarttagreader', 'DocxSmartTagReader')
    NrxRunReaderBase = _lazy_import(globals(), 'NrxRunReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxrunreaderbase', 'NrxRunReaderBase')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    TextColumn = _lazy_import(globals(), 'TextColumn', 'aspose.words_foss.model.sections.textcolumn', 'TextColumn')
    TextColumnCollectionInternal = _lazy_import(globals(), 'TextColumnCollectionInternal', 'aspose.words_foss.model.sections.textcolumncollectioninternal', 'TextColumnCollectionInternal')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    nrxsectenum = _lazy_import(globals(), 'nrxsectenum', 'aspose.words_foss.rw.nrx', 'nrxsectenum')
    nrxsettingsreader = _lazy_import(globals(), 'nrxsettingsreader', 'aspose.words_foss.rw.nrx.reader', 'nrxsettingsreader')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    textfloworientationconverter = _lazy_import(globals(), 'textfloworientationconverter', 'aspose.words_foss.model.sections', 'textfloworientationconverter')
    wmlenum = _lazy_import(globals(), 'wmlenum', 'aspose.words_foss.rw.nrx', 'wmlenum')


class NrxSectPrReaderBase:
    def read(self, reader: NrxDocumentReaderBase, sectPr: SectPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_sect_pr(self, reader, sectPr) is not _fast_paths.DECLINED:
                return
        self._read_sect_pr_port(reader, sectPr)

    def _read_sect_pr_port(self, reader: NrxDocumentReaderBase, sectPr: SectPr) -> None:
        xmlReader = reader.xml_reader
        complianceInfo = reader.compliance_info

        # andrnosk: The document has several body/sectPr in the middle of the document.
        # MS Word takes HeadersFooters from the first sectPr and the other properties from the last sectPr.
        # That is why we need to preserve HeadersFooters from the first read sectPr.
        # IN. There can be SectPrs without any properties, but having HeaderFooter
        # references (see TestJira8816 for example). We should consider it too.
        # WORDSNET-27383, WORDSNET-27273 If a sectPr element is a direct child of a body, MS Word ignores
        # headers/footers of subsequent sectPr elements.
        hasBlockLevelSectPr = reader.is_block_level_global_sect_pr
        curSection = reader.cur_container.get_ancestor(NodeType.Section)
        hasHeadersFooters = curSection.headers_footers.count > 0

        # If we read DOCX document we need to read section id.
        if reader.is_docx:
            while xmlReader.move_to_next_attribute():
                if xmlReader.local_name == "rsidSect":
                    rsid = nrxxmlutil.try_hex_to_int(xmlReader.value)
                    if rsid != -2147483648:
                        sectPr.set_attr(sectattr.Rsid, rsid)

        while xmlReader.read_child("sectPr"):
            localName = xmlReader.local_name
            if localName == "type":
                sectPr.set_attr(
                    sectattr.SectionStart,
                    nrxsectenum.xml_to_section_start(xmlReader.read_val()))
            elif localName == "pgSz":
                NrxSectPrReaderBase.read_page_size(xmlReader, sectPr, complianceInfo)
            elif localName == "pgMar":
                NrxSectPrReaderBase.read_page_margins(xmlReader, sectPr, complianceInfo)
            elif localName == "paperSrc":
                NrxSectPrReaderBase.read_paper_source(xmlReader, sectPr)
            elif localName == "pgBorders":
                NrxSectPrReaderBase.read_borders(xmlReader, sectPr)
            elif localName == "lnNumType":
                NrxSectPrReaderBase.read_line_number_type(xmlReader, sectPr, complianceInfo)
            elif localName == "pgNumType":
                NrxSectPrReaderBase.read_page_number_type(reader, sectPr)
            elif localName == "cols":
                NrxSectPrReaderBase.read_cols(xmlReader, sectPr, complianceInfo)
            elif localName == "formProt":
                # WORDSNET-20831 SectAttr.Unlocked is true when the section is not protected with forms,
                # but formProt = 0 (false) when the section is not protected (see 2.6.6 in OOXML spec).
                # So the correct value of SectAttr.Unlocked should be !formProt.
                sectPr.set_attr(sectattr.Unlocked, not xmlReader.read_bool_val())
            elif localName == "vAlign":
                sectPr.set_attr(
                    sectattr.VerticalAlignment,
                    nrxsectenum.xml_to_page_vertical_alignment(xmlReader.read_val()))
            elif localName == "noEndnote":
                sectPr.set_attr(sectattr.SuppressEndnotes, xmlReader.read_bool_val())
            elif localName == "titlePg":
                sectPr.set_attr(sectattr.DifferentFirstPageHeaderFooter, xmlReader.read_bool_val())
            elif localName in ("textDirection", "textFlow"):
                # textDirection is DOCX, textFlow is WML.
                orientation = styleconvertutil.xml_to_text_orientation(
                    xmlReader.read_val(), complianceInfo)
                sectPr.set_attr(
                    sectattr.TextFlow,
                    textfloworientationconverter.from_text_orientation(orientation))
            elif localName == "bidi":
                sectPr.set_attr(sectattr.Bidi, xmlReader.read_bool_val())
            elif localName == "rtlGutter":
                sectPr.set_attr(sectattr.RtlGutter, xmlReader.read_bool_val())
            elif localName == "docGrid":
                NrxSectPrReaderBase.read_doc_grid(xmlReader, sectPr)
            elif localName == "br":
                xmlReader.run_text_builder.append(
                    NrxRunReaderBase.read_break(xmlReader, RunPr()))
            elif localName == "footnoteColumns":
                columnCount = xmlReader.read_int_val()
                if columnCount > 0:
                    sectPr.set_attr(sectattr.FootnoteColumns, columnCount)
                    complianceInfo.is_docx_extensions = True
            elif localName == "p":
                # WORDSNET-16627 Resilency. Paragraph is inside w:sectPr.
                NrxSectPrReaderBase.resilent_para_read(reader)
            elif localName == "tbl":
                # WORDSNET-16627 Resilency. Table is inside w:sectPr.
                from aspose.words_foss.rw.docx.reader import docxtablereader
                docxtablereader.read(reader)
            elif localName in ("bookFoldPrinting", "bookFoldRevPrinting", "mirrorMargins", "printTwoOnOne"):
                # WORDSNET-19577 Added reading MultiplePagesType.
                nrxsettingsreader.read_multiple_pages_type(reader, reader.document.doc_pr)
            else:
                self.read_format_specific(localName, reader, sectPr, hasBlockLevelSectPr, hasHeadersFooters)

    @staticmethod
    def read_borders(xmlReader: NrxXmlReader, sectPr: SectPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_sect_borders(xmlReader, sectPr) is not _fast_paths.DECLINED:
                return
        NrxSectPrReaderBase._read_sect_borders_port(xmlReader, sectPr)

    @staticmethod
    def _read_sect_borders_port(xmlReader: NrxXmlReader, sectPr: SectPr) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName in ("zOrder", "z-order"):
                value = xmlReader.value
                if value == "front":
                    sectPr.set_attr(sectattr.BorderAlwaysInFront, True)
                elif value == "back":
                    sectPr.set_attr(sectattr.BorderAlwaysInFront, False)
                else:
                    xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.value)
            elif localName == "display":
                sectPr.set_attr(
                    sectattr.BorderAppliesTo,
                    nrxsectenum.xml_to_page_border_applies_to(xmlReader.value))
            elif localName in ("offsetFrom", "offset-from"):
                sectPr.set_attr(
                    sectattr.BorderDistanceFrom,
                    nrxsectenum.xml_to_page_border_distance_from(xmlReader.value))
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

        while xmlReader.read_child("pgBorders"):
            localName = xmlReader.local_name
            if localName == "top":
                sectPr.set_attr(sectattr.BorderTop, xmlReader.read_border())
            elif localName == "left":
                sectPr.set_attr(sectattr.BorderLeft, xmlReader.read_border())
            elif localName == "bottom":
                sectPr.set_attr(sectattr.BorderBottom, xmlReader.read_border())
            elif localName == "right":
                sectPr.set_attr(sectattr.BorderRight, xmlReader.read_border())
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

    @staticmethod
    def read_col(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> TextColumn:
        col = TextColumn()

        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "w":
                col.raw_width = xmlReader.get_value_as_twips(complianceInfo)
            elif localName == "space":
                col.raw_space_after = xmlReader.get_value_as_twips(complianceInfo)
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

        return col

    @staticmethod
    def read_cols(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_cols(xmlReader, sectPr, complianceInfo) is not _fast_paths.DECLINED:
                return
        NrxSectPrReaderBase._read_cols_port(xmlReader, sectPr, complianceInfo)

    @staticmethod
    def _read_cols_port(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "num":
                sectPr.set_attr(sectattr.ColumnsCount, xmlReader.value_as_int)
            elif localName == "sep":
                sectPr.set_attr(sectattr.ColumnsLineBetween, xmlReader.value_as_bool)
            elif localName == "space":
                sectPr.set_attr(sectattr.ColumnsSpacing, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "equalWidth":
                sectPr.set_attr(sectattr.ColumnsEvenlySpaced, xmlReader.value_as_bool)
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

        cols = TextColumnCollectionInternal()

        while xmlReader.read_child("cols"):
            localName = xmlReader.local_name
            if localName == "col":
                cols.add(NrxSectPrReaderBase.read_col(xmlReader, complianceInfo))
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

        if cols.count > 0:
            sectPr.set_attr(sectattr.Columns, cols)

    @staticmethod
    def read_doc_grid(xmlReader: NrxXmlReader, sectPr: SectPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_doc_grid(xmlReader, sectPr) is not _fast_paths.DECLINED:
                return
        NrxSectPrReaderBase._read_doc_grid_port(xmlReader, sectPr)

    @staticmethod
    def _read_doc_grid_port(xmlReader: NrxXmlReader, sectPr: SectPr) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "type":
                gridType = nrxsectenum.xml_to_doc_grid_type(xmlReader.value)
                sectPr.set_attr(sectattr.GridType, gridType)
            elif localName in ("linePitch", "line-pitch"):
                sectPr.set_attr(sectattr.LinePitch, xmlReader.value_as_int)
            elif localName in ("charSpace", "char-space"):
                sectPr.set_attr(sectattr.CharSpace, xmlReader.value_as_int)
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, sectPr: SectPr, hasSectPr: bool, hasHeadersFooters: bool) -> None:
        raise NotImplementedError

    @staticmethod
    def read_line_number_type(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName in ("countBy", "count-by"):
                sectPr.set_attr(sectattr.LineNumberCountBy, xmlReader.value_as_int)
            elif localName == "start":
                sectPr.set_attr(sectattr.LineStartingNumber, xmlReader.value_as_int + 1)
            elif localName == "distance":
                sectPr.set_attr(
                    sectattr.LineNumberDistanceFromText,
                    xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "restart":
                sectPr.set_attr(
                    sectattr.LineNumberRestartMode,
                    nrxsectenum.xml_to_line_number_restart_mode(xmlReader.value))
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

    @staticmethod
    def read_page_margins(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_page_margins(xmlReader, sectPr, complianceInfo) is not _fast_paths.DECLINED:
                return
        NrxSectPrReaderBase._read_page_margins_port(xmlReader, sectPr, complianceInfo)

    @staticmethod
    def _read_page_margins_port(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "top":
                sectPr.set_attr(sectattr.TopMargin, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "right":
                sectPr.set_attr(sectattr.RightMargin, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "bottom":
                sectPr.set_attr(sectattr.BottomMargin, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "left":
                sectPr.set_attr(sectattr.LeftMargin, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "header":
                sectPr.set_attr(
                    sectattr.HeaderDistance,
                    mathutil.cast_int_to_short(xmlReader.get_value_as_twips(complianceInfo)))
            elif localName == "footer":
                sectPr.set_attr(
                    sectattr.FooterDistance,
                    mathutil.cast_int_to_short(xmlReader.get_value_as_twips(complianceInfo)))
            elif localName == "gutter":
                sectPr.set_attr(sectattr.Gutter, xmlReader.get_value_as_twips(complianceInfo))
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

    @staticmethod
    def read_page_number_type(reader: NrxDocumentReaderBase, sectPr: SectPr) -> None:
        xmlReader = reader.xml_reader
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "fmt":
                if reader.is_docx:
                    sectPr.page_number_style = docxenum.docx_to_number_style(xmlReader.value)
                else:
                    sectPr.page_number_style = wmlenum.wml_to_number_style(xmlReader.value)
            elif localName == "start":
                sectPr.page_starting_number = xmlReader.value_as_int
                sectPr.restart_page_numbering = True
            elif localName in ("chapStyle", "chap-style"):
                sectPr.heading_level_for_chapter = xmlReader.value_as_int
            elif localName in ("chapSep", "chap-sep"):
                sectPr.chapter_page_separator = nrxsectenum.xml_to_chapter_page_separator(xmlReader.value)
            else:
                xmlReader.warn(
                    WarningType.MinorFormattingLoss,
                    WarningSource.Docx if reader.is_docx else WarningSource.WordML,
                    xmlReader.local_name)

    @staticmethod
    def read_page_size(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_page_size(xmlReader, sectPr, complianceInfo) is not _fast_paths.DECLINED:
                return
        NrxSectPrReaderBase._read_page_size_port(xmlReader, sectPr, complianceInfo)

    @staticmethod
    def _read_page_size_port(xmlReader: NrxXmlReader, sectPr: SectPr, complianceInfo: OoxmlComplianceInfo) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "w":
                sectPr.set_attr(sectattr.PageWidth, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "h":
                sectPr.set_attr(sectattr.PageHeight, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "orient":
                sectPr.set_attr(sectattr.Orientation, nrxsectenum.xml_to_orientation(xmlReader.value))
            elif localName == "code":
                sectPr.set_attr(sectattr.PaperCode, xmlReader.value_as_int)
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

    @staticmethod
    def read_paper_source(xmlReader: NrxXmlReader, sectPr: SectPr) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "first":
                sectPr.set_attr(sectattr.FirstPageTray, xmlReader.value_as_int)
            elif localName == "other":
                sectPr.set_attr(sectattr.OtherPagesTray, xmlReader.value_as_int)
            else:
                xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Unknown, xmlReader.local_name)

    @staticmethod
    def resilent_para_read(reader: NrxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        hyperlinkReader = DocxHyperlinkReader()

        smartTagReader = DocxSmartTagReader()

        inlineReader = DocxInlineReader(hyperlinkReader, smartTagReader)
        hyperlinkReader.set_inline_reader(inlineReader)

        paraReader = DocxParaReader(docxreaderfactory.para_pr_reader(), inlineReader)
        paraReader.read(reader)