from __future__ import annotations

from typing import TYPE_CHECKING

from dotnet.exceptions import InvalidOperationException
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_runpr
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr


class DocxRunPrReader_partial_part_1:
    def read(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_runpr.read(self, reader, runPr) is not _fast_paths.DECLINED:
                return
        self._read_run_pr_port(reader, runPr)

    def _read_run_pr_port(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        from aspose.words_foss.rw.docx.reader import docxrunprreader

        xml_reader = reader.xml_reader
        if reader.load_options.skip_formatting:
            # WORDSNET-13301 Text that appears directly in an rPr element was not extracted.
            self.read_text_elements_only(reader, runPr)
            return

        while xml_reader.read_child("rPr"):
            if xml_reader.prefix == "w14":
                reader.compliance_info.is_docx_extensions = True
                docxrunprreader.DocxRunPrReader.read_w_14_child(reader, runPr)

            if xml_reader.is_end_element("rPr"):
                break

            self.read_child(reader, runPr, False)

    def read_alternate_content(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xml_reader = reader.xml_reader
        while xml_reader.read_child("AlternateContent"):
            local_name = xml_reader.local_name
            if local_name == "Fallback":
                while xml_reader.read_child("Fallback"):
                    self.read_child(reader, runPr, False)
            else:
                xml_reader.ignore_element()

    def read_child(self, reader: NrxDocumentReaderBase, runPr: RunPr, resiliency: bool) -> None:
        from aspose.words_foss.rw.docx.reader import docxannotationreader
        from aspose.words_foss.model.nrx import docxenum
        from aspose.words_foss.model.nrx import docxnamespace
        from aspose.words_foss.model.nrx import docxnamespaces
        from aspose.words_foss.rw.docx.reader import docxreaderfactory
        from aspose.words_foss.rw.docx.reader import docxrunprreader
        from aspose.words_foss.model.text import fittext
        from aspose.words_foss.model.formatting import fontattr
        from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil
        from aspose.words_foss.model.nrx import nrxrunenum
        from aspose.words_foss.rw.nrx.reader import nrxrunreaderbase
        from aspose.words_foss.model.nrx import nrxxmlreader
        from aspose.words_foss.model.nrx import nrxxmlutil
        from aspose.words_foss.model.saving import ooxmlcompliancecore
        from aspose.words_foss.model.styles import styleindex
        from aspose.words_foss.model.document import warningsource
        from aspose.words_foss.model.document import warningtype

        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        local_name = xml_reader.local_name

        if local_name == "rStyle":
            istd = reader.resolve_style_id_to_istd(
                xml_reader.read_val(), styleindex.DefaultParagraphFont)
            runPr.set_attr(fontattr.Istd, istd)
        elif local_name == "rFonts":
            self.read_fonts(xml_reader, runPr)
        elif local_name == "font":
            if not runPr.contains_key(fontattr.NameAscii):
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameAscii, xml_reader.read_val(), False)
        elif local_name == "b":
            # andrnosk: RESILENCE WORDSNET-7513 Catching InvalidOperationException and write warning if there is incorrect on/off value.
            try:
                ex_val = xml_reader.read_bool_ex_val()
                runPr.set_attr(fontattr.Bold, ex_val)
            except InvalidOperationException as ex:
                xml_reader.warn(
                    warningtype.WarningType.MinorFormattingLoss,
                    warningsource.WarningSource.Docx,
                    ex.message)
        elif local_name == "bCs":
            runPr.set_attr(fontattr.BoldBi, xml_reader.read_bool_ex_val())
        elif local_name == "i":
            runPr.set_attr(fontattr.Italic, xml_reader.read_bool_ex_val())
        elif local_name == "iCs":
            runPr.set_attr(fontattr.ItalicBi, xml_reader.read_bool_ex_val())
        elif local_name == "caps":
            runPr.set_attr(fontattr.AllCaps, xml_reader.read_bool_ex_val())
        elif local_name == "smallCaps":
            runPr.set_attr(fontattr.SmallCaps, xml_reader.read_bool_ex_val())
        elif local_name == "strike":
            runPr.set_attr(fontattr.StrikeThrough, xml_reader.read_bool_ex_val())
        elif local_name == "dstrike":
            runPr.set_attr(fontattr.DoubleStrikeThrough, xml_reader.read_bool_ex_val())
        elif local_name == "outline":
            runPr.set_attr(fontattr.Outline, xml_reader.read_bool_ex_val())
        elif local_name == "shadow":
            # WORDSNET-5431 Ignore w14 markup for shadow.
            if xml_reader.namespace_uri != docxnamespaces.DocxNamespaces.get_namespace(
                    docxnamespace.DocxNamespace.W14Markup,
                    compliance_info.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict):
                runPr.set_attr(fontattr.Shadow, xml_reader.read_bool_ex_val())
        elif local_name == "emboss":
            runPr.set_attr(fontattr.Emboss, xml_reader.read_bool_ex_val())
        elif local_name == "imprint":
            runPr.set_attr(fontattr.Engrave, xml_reader.read_bool_ex_val())
        elif local_name == "noProof":
            runPr.set_attr(fontattr.NoProofing, xml_reader.read_bool_ex_val())
        elif local_name == "vanish":
            runPr.set_attr(fontattr.Hidden, xml_reader.read_bool_ex_val())
        elif local_name == "snapToGrid":
            runPr.set_attr(fontattr.SnapToGrid, xml_reader.read_bool_ex_val())
        elif local_name == "webHidden":
            runPr.set_attr(fontattr.WebHidden, xml_reader.read_bool_ex_val())
        elif local_name == "color":
            docxrunprreader.DocxRunPrReader.read_run_pr_color(xml_reader, runPr)
        elif local_name == "spacing":
            runPr.set_attr(fontattr.Spacing, xml_reader.read_val_as_twips(compliance_info))
        elif local_name == "w":
            # WORDSNET-18712 Empty tag should be ignored, not thrown upon.
            value = xml_reader.read_val()
            if stringutil.has_chars(value):
                runPr.set_attr(
                    fontattr.Scaling,
                    nrxxmlreader.NrxXmlReader.xml_to_percent(value, compliance_info))
        elif local_name == "kern":
            runPr.set_attr(fontattr.Kerning, xml_reader.read_val_as_half_points(compliance_info))
        elif local_name == "position":
            runPr.set_attr(fontattr.Position, xml_reader.read_val_as_half_points(compliance_info))
        elif local_name == "sz":
            if not resiliency:
                runPr.set_attr(fontattr.Size, xml_reader.read_val_as_half_points(compliance_info))
        elif local_name == "szCs":
            if not resiliency:
                runPr.set_attr(fontattr.SizeBi, xml_reader.read_val_as_half_points(compliance_info))
        elif local_name == "highlight":
            runPr.set_attr(
                fontattr.HighlightColor,
                nrxrunenum.xml_to_highlight(xml_reader.read_val()))
        elif local_name == "u":
            docxrunprreader.DocxRunPrReader.read_underline(xml_reader, runPr)
        elif local_name == "effect":
            runPr.set_attr(
                fontattr.TextEffect,
                nrxrunenum.xml_to_text_effect(xml_reader.read_val()))
        elif local_name == "bdr":
            runPr.set_attr(fontattr.Border, xml_reader.read_border())
        elif local_name == "shd":
            runPr.set_attr(fontattr.Shading, xml_reader.read_shading())
        elif local_name == "fitText":
            id_ = xml_reader.read_int_attribute("id", 0)
            val = xml_reader.read_val_as_twips(compliance_info)
            runPr.set_attr(fontattr.FitText, fittext.FitText(val, id_))
        elif local_name == "vertAlign":
            runPr.set_attr(
                fontattr.VerticalAlignment,
                nrxrunenum.xml_to_run_vertical_alignment(xml_reader.read_val()))
        elif local_name == "rtl":
            runPr.set_attr(fontattr.Bidi, xml_reader.read_bool_ex_val())
        elif local_name == "cs":
            runPr.set_attr(fontattr.ComplexScript, xml_reader.read_bool_ex_val())
        elif local_name == "em":
            runPr.set_attr(
                fontattr.EmphasisMark,
                nrxrunenum.xml_to_emphasis_mark(xml_reader.read_val()))
        elif local_name == "lang":
            docxrunprreader.DocxRunPrReader.read_lang(xml_reader, runPr)
        elif local_name == "specVanish":
            runPr.set_attr(fontattr.SpecialHidden, xml_reader.read_bool_ex_val())
        elif local_name == "rPrChange":
            self._DocxRunPrReader__annotation_reader.read_run_pr_revision(reader, runPr)
        elif local_name == "ins":
            docxannotationreader.DocxAnnotationReader.read_run_pr_insertion(xml_reader, runPr)
        elif local_name == "del":
            docxannotationreader.DocxAnnotationReader.read_run_pr_deletion(xml_reader, runPr)
        elif local_name == "moveFrom":
            docxannotationreader.DocxAnnotationReader.read_run_pr_move_from(xml_reader, runPr)
        elif local_name == "moveTo":
            docxannotationreader.DocxAnnotationReader.read_run_pr_move_to(xml_reader, runPr)
        elif local_name == "lit":
            runPr.math_is_literal = xml_reader.read_bool_val()
        elif local_name == "nor":
            runPr.math_is_normal_text = xml_reader.read_bool_val()
        elif local_name == "scr":
            runPr.math_script = docxenum.docx_to_math_script_type(xml_reader.read_val())
        elif local_name == "sty":
            runPr.math_style = docxenum.docx_to_math_style_type(xml_reader.read_val())
        elif local_name == "brk":
            runPr.math_line_break = nrxmathreaderutil.read_math_line_break(xml_reader)
        elif local_name == "aln":
            runPr.math_is_alignment_point = xml_reader.read_bool_val()
        elif local_name == "oMath":
            runPr.is_o_math = xml_reader.read_bool_val()
        elif local_name == "eastAsianLayout":
            docxrunprreader.DocxRunPrReader.read_far_east_layout(runPr, xml_reader)
        elif local_name == "pStyle" or local_name == "textAlignment":
            xml_reader.ignore_element_unexpected(True)
        elif local_name == "instrText" or local_name == "t":
            docxreaderfactory.run_reader().read_text(reader, runPr)
            nrxrunreaderbase.NrxRunReaderBase.flush_run(reader, runPr)
        elif local_name == "rPr":
            self.read(reader, runPr)
        elif local_name == "r":
            docxreaderfactory.run_reader().read_text_level_element(reader, runPr)
        elif local_name == "fldChar":
            if self._DocxRunPrReader__fld_char_reader is not None:
                # RESILIENCY 25828  - a "fldChar" tag is found inside "rPr" element.
                nrxrunreaderbase.NrxRunReaderBase.flush_run(reader, runPr)
                self._DocxRunPrReader__fld_char_reader.read(reader, runPr)
        elif local_name == "AlternateContent":
            # WORDSNET-27021 Handle AlternateContent for run properties.
            self.read_alternate_content(reader, runPr)
        else:
            xml_reader.ignore_element()

    def read_fonts(self, xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_runpr.read_fonts(self, xmlReader, runPr) is not _fast_paths.DECLINED:
                return
        self._read_run_pr_fonts_port(xmlReader, runPr)

    def _read_run_pr_fonts_port(self, xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        from aspose.words_foss.model.formatting import fontattr
        from aspose.words_foss.model.nrx import nrxrunenum
        from aspose.words_foss.model.nrx import nrxxmlutil

        while xmlReader.move_to_next_attribute():
            local_name = xmlReader.local_name
            if local_name == "ascii":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameAscii, xmlReader.value, False)
            elif local_name == "hAnsi":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameOther, xmlReader.value, False)
            elif local_name == "eastAsia":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameFarEast, xmlReader.value, False)
            elif local_name == "cs":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameBi, xmlReader.value, False)
            elif local_name == "hint":
                runPr.set_attr(
                    fontattr.CharacterCategoryHint,
                    nrxrunenum.xml_to_hint(xmlReader.value))
            elif local_name == "asciiTheme":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameAscii, xmlReader.value, True)
            elif local_name == "hAnsiTheme":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameOther, xmlReader.value, True)
            elif local_name == "eastAsiaTheme":
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameFarEast, xmlReader.value, True)
            elif local_name == "cstheme" or local_name == "csTheme":
                # "cstheme" is the correct one; "csTheme" is read too.
                nrxxmlutil.set_font_name_if_has_chars(
                    runPr, fontattr.NameBi, xmlReader.value, True)

    def read_text_elements_only(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xml_reader = reader.xml_reader
        while xml_reader.read_child("rPr"):
            local_name = xml_reader.local_name
            if local_name == "t" or local_name == "r":
                self.read_child(reader, runPr, False)
            else:
                xml_reader.ignore_element_no_warn()