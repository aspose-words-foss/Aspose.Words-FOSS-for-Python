from __future__ import annotations
from abc import ABC, abstractmethod
from typing import overload

from aspose.words_foss.model.text import controlchar
from aspose.foundation.base import debug
from aspose.foundation.base.language import Language
from dotnet.exceptions import Exception
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_body
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.rw.docx.reader import docxbookmarkreader
    from aspose.words_foss.rw.docx.reader import docxcommentsreader
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw import formatrevisionutil
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.rw import miscrwutil
    from aspose.words_foss.model.nrx import nrxrunenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.foundation.charset import codepage
    from aspose.foundation.fonts import fontutil
    from aspose.foundation.xml import anyxmltexthandlingconsts
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.absolutepositiontab import AbsolutePositionTab
    from aspose.words_foss.model.document.alternatecontent import AlternateContent
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.rw.docx.reader.docxmathreader import DocxMathReader
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.rw.nrx.reader.inrxvmlreader import INrxVmlReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxfldcharreaderbase import NrxFldCharReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxfldsimplereader import NrxFldSimpleReader
    from aspose.words_foss.rw.nrx.reader.nrxhyperlinkreaderbase import NrxHyperlinkReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxparareaderbase import NrxParaReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxrunprreaderbase import NrxRunPrReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxstoryreaderbase import NrxStoryReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    docxbookmarkreader = _lazy_import(globals(), 'docxbookmarkreader', 'aspose.words_foss.rw.docx.reader', 'docxbookmarkreader')
    docxcommentsreader = _lazy_import(globals(), 'docxcommentsreader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsreader')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    formatrevisionutil = _lazy_import(globals(), 'formatrevisionutil', 'aspose.words_foss.rw', 'formatrevisionutil')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    miscrwutil = _lazy_import(globals(), 'miscrwutil', 'aspose.words_foss.rw', 'miscrwutil')
    nrxrunenum = _lazy_import(globals(), 'nrxrunenum', 'aspose.words_foss.model.nrx', 'nrxrunenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    codepage = _lazy_import(globals(), 'codepage', 'aspose.foundation.charset', 'codepage')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    anyxmltexthandlingconsts = _lazy_import(globals(), 'anyxmltexthandlingconsts', 'aspose.foundation.xml', 'anyxmltexthandlingconsts')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    AbsolutePositionTab = _lazy_import(globals(), 'AbsolutePositionTab', 'aspose.words_foss.model.text.absolutepositiontab', 'AbsolutePositionTab')
    AlternateContent = _lazy_import(globals(), 'AlternateContent', 'aspose.words_foss.model.document.alternatecontent', 'AlternateContent')
    DocxMathReader = _lazy_import(globals(), 'DocxMathReader', 'aspose.words_foss.rw.docx.reader.docxmathreader', 'DocxMathReader')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    SpecialChar = _lazy_import(globals(), 'SpecialChar', 'aspose.words_foss.model.text.specialchar', 'SpecialChar')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class NrxRunReaderBase(ABC):
    __whitespace_chars: list[str] = [controlchar.SpaceChar, controlchar.TabChar]
    __read_fallback_err_tmpl: str = "Read 'Fallback' element failed. Error details: {0}"

    def __init__(self, storyReader: NrxStoryReaderBase, runPrReader: NrxRunPrReaderBase, paraReader: NrxParaReaderBase, fldCharReader: NrxFldCharReaderBase, fldSimpleReader: NrxFldSimpleReader, hyperlinkReader: NrxHyperlinkReaderBase, vmlReader: INrxVmlReader) -> None:
        self.__story_reader: NrxStoryReaderBase = storyReader
        self.__run_pr_reader: NrxRunPrReaderBase = runPrReader
        self.__para_reader: NrxParaReaderBase = paraReader
        self.__fld_char_reader: NrxFldCharReaderBase = fldCharReader
        self.__fld_simple_reader: NrxFldSimpleReader = fldSimpleReader
        self.__hyperlink_reader: NrxHyperlinkReaderBase = hyperlinkReader
        self.__vml_reader: INrxVmlReader = vmlReader

    @staticmethod
    def clear_tmp_container(reader: NrxDocumentReaderBase, tmpCont: CompositeNode, prevCont: CompositeNode) -> None:
        if tmpCont is None:
            return
        reader.cur_container = prevCont
        tmpCont.remove()

    @staticmethod
    def flush_run(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xmlReader = reader.xml_reader
        runText = xmlReader.run_text_builder.to_string()
        if stringutil.has_chars(runText) or runPr.contains(fontattr.Ruby):
            run = Run(reader.document, runText, runPr)
            reader.add_child(run)
            if runPr.contains(fontattr.Ruby):
                NrxRunReaderBase.process_ruby(run)
            formatrevisionutil.convert_to_positive_difference(run)
            reader.detect_toggle_issue(run)
            xmlReader.run_text_builder.length = 0

    @abstractmethod
    def get_comment(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> Comment:
        raise NotImplementedError

    @abstractmethod
    def get_footnote(self, reader: NrxDocumentReaderBase, id: int, footnoteType: FootnoteType, runPr: RunPr) -> Footnote:
        raise NotImplementedError

    @staticmethod
    def is_allowed_choice_requirement(nameSpace: str) -> bool:
        return (DocxNamespaces.is_word_2010_namespace(nameSpace)
                or DocxNamespaces.is_word_2016_namespace(nameSpace)
                or DocxNamespaces.is_well_known_namespace(nameSpace))

    @staticmethod
    def is_default_text_input_char(t: str) -> bool:
        return len(t) == 1 and t[0] == controlchar.DefaultTextInputChar

    @staticmethod
    def is_java_woodstox_whitespace(t: str) -> bool:
        if len(t) > 0 and t[0] == '\r':
            return stringutil.contains_only_whitespaces(t)
        return False

    @staticmethod
    def is_reference_mark_chunk(reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        prevNode = reader.cur_container.last_non_annotation_child
        footnote = prevNode if (prevNode is not None and prevNode.node_type == NodeType.Footnote) else None
        if footnote is None or footnote.is_auto or len(footnote.reference_mark.encode("utf-16-le")) // 2 >= 10:
            return False
        footnoteRefStyle = reader.document.styles.get_by_sti(StyleIdentifier.FootnoteReference, False)
        if not runPr.contains(fontattr.Istd) or footnoteRefStyle is None or runPr.istd != footnoteRefStyle.istd:
            return False
        runPrEquals = footnote.run_pr.equals(runPr, RunPr.NonCollapsibleFontKeys)
        return runPrEquals

    @staticmethod
    def process_ruby(rubyRun: Run) -> None:
        size = int(inlinehelper.fetch_attr(rubyRun, fontattr.Size))
        ruby = rubyRun.run_pr[fontattr.Ruby]
        ruby.BaseSize = size
        ruby.validate(rubyRun)

    @overload
    def read(self, reader: NrxDocumentReaderBase, /) -> None: ...
    @overload
    def read(self, reader: NrxDocumentReaderBase, runPr: RunPr, /) -> None: ...
    def read(self, reader: NrxDocumentReaderBase, runPr: RunPr = ..., /) -> None:
        if runPr is ...:
            runPr = None
        self.read_core(reader, runPr)

    @staticmethod
    def read_absolute_position_tab(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xmlReader = reader.xml_reader
        ptab = AbsolutePositionTab(reader.document, runPr)
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "alignment":
                ptab.alignment = docxenum.docx_to_absolute_position_tab_alignment(xmlReader.value)
            elif name == "leader":
                ptab.leader_char = docxenum.docx_to_absolute_position_tab_leader_char(xmlReader.value)
            elif name == "relativeTo":
                ptab.positioning_base = docxenum.docx_to_absolute_position_tab_positioning_base(xmlReader.value)
        reader.add_child(ptab)

    def read_alternate_content(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        alternateContent = None
        xmlReader = reader.xml_reader
        choiceWasRead = False
        reader.IsInAlternateContent = True
        while xmlReader.read_child("AlternateContent"):
            name = xmlReader.local_name
            if name == "Choice":
                alternateContent = self.read_choice(reader, runPr)
                choiceWasRead = True
            elif name == "Fallback":
                self.read_fallback(reader, runPr, alternateContent)
                if not choiceWasRead:
                    return
                reader.compliance_info.mark_as_iso_transitional()
            else:
                xmlReader.ignore_element(WarningType.UnexpectedContent, WarningSource.Nrx, xmlReader.local_name)
        reader.IsInAlternateContent = False

    @staticmethod
    def read_break(xmlReader: NrxXmlReader, runPr: RunPr) -> str:
        br = controlchar.LineBreakChar
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "type":
                br = nrxrunenum.xml_to_break(xmlReader.value)
            elif name == "clear":
                runPr.set_attr(fontattr.LineBreakClear, nrxrunenum.xml_to_line_break_clear(xmlReader.value))
        return br

    def read_choice(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> AlternateContent:
        choiceMatched = False
        alternateContent = AlternateContent()
        xmlReader = reader.xml_reader
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "Requires":
                prefix = xmlReader.value
                if stringutil.has_chars(prefix) and NrxRunReaderBase.is_allowed_choice_requirement(xmlReader.lookup_namespace(prefix)):
                    choiceMatched = True
                    alternateContent.requires = prefix
            else:
                xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Nrx, xmlReader.local_name)
        if choiceMatched:
            curContainer = reader.cur_container
            reader.pop_container(curContainer.node_type)
            curContainer.remove()
            temporaryContainer = curContainer.clone(False)
            reader.add_and_push_container(temporaryContainer)
            self.read_r_children(reader, runPr, False)
            reader.pop_container(temporaryContainer.node_type)
            temporaryContainer.remove()
            reader.add_and_push_container(curContainer)
            while temporaryContainer.has_child_nodes:
                reader.cur_container.append_child(temporaryContainer.first_child)
            return alternateContent
        return None

    def read_comment(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        self.flush_run(reader, runPr)
        warningCallback = reader.load_options.warning_callback
        comment = self.get_comment(reader, runPr)
        if comment is not None:
            if comment.parent_node is None:
                comment.set_run_pr_internal(runPr)
                reader.add_child(comment)
            elif warningCallback is not None:
                warningCallback.warning(WarningInfo(WarningType.DataLoss, WarningSource.Docx, "Custom comment with id={0} was already added".format(str(comment.id))))

    def read_core(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_body.read_run(self, reader, runPr) is not _fast_paths.DECLINED:
                return
        self._read_core_port(reader, runPr)

    def _read_core_port(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        if runPr is None:
            runPr = RunPr()
        xmlReader = reader.xml_reader
        if not reader.load_options.skip_formatting:
            while xmlReader.move_to_next_attribute():
                name = xmlReader.local_name
                if name == "rsidR":
                    rsidR = nrxxmlutil.try_hex_to_int(xmlReader.value)
                    if rsidR != -2147483648 and rsidR != xmlReader.rsid_r_default:
                        runPr.set_attr(fontattr.RsidR, rsidR)
                elif name == "rsidRPr":
                    rsidDpr = nrxxmlutil.try_hex_to_int(xmlReader.value)
                    if rsidDpr != -2147483648:
                        runPr.set_attr(fontattr.RsidRPr, rsidDpr)
        self.read_r_children(reader, runPr, False)
        self.flush_run(reader, runPr)

    @staticmethod
    def read_custom_footnote_mark(reader: NrxDocumentReaderBase, runPr: RunPr, footnote: Footnote, id: int) -> bool:
        xmlReader = reader.xml_reader
        if xmlReader.read_child("r"):
            name = xmlReader.local_name
            if name in ("t", "delText", "instrText"):
                if xmlReader.read_child_with_text_values("t", anyxmltexthandlingconsts.TextAndSignificant) and xmlReader.local_name == "":
                    footnote.reference_mark = xmlReader.value
                else:
                    reader.warn(WarningType.DataLoss, WarningSource.Docx, warningstrings.FootnoteWithEmptyReferenceMark.format(id))
            elif name == "br":
                footnote.reference_mark = NrxRunReaderBase.read_break(xmlReader, runPr)
            elif name == "sym":
                footnote.reference_mark = xmlReader.read_symbol(runPr)
            elif name == "tab":
                footnote.reference_mark = controlchar.Tab
            else:
                raise InvalidOperationException("Unsupported footnote reference mark.")
            return False
        reader.warn(WarningType.DataLoss, WarningSource.Docx, warningstrings.FootnoteWithoutReferenceMark.format(id))
        return True

    @staticmethod
    def read_drawing_ml(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        NrxRunReaderBase.flush_run(reader, runPr)
        drawingML = reader.read_drawing(runPr)
        if drawingML is not None:
            reader.StoryRevisionStack.apply(runPr, drawingML)
            drawingML.run_pr = runPr
            reader.add_to_dml_textboxes_map(drawingML)

    def read_fallback(self, reader: NrxDocumentReaderBase, runPr: RunPr, alternateContent: AlternateContent) -> None:
        if alternateContent is not None:
            self.read_fallback_safe(reader, runPr, alternateContent)
        else:
            self.read_r_children(reader, runPr, False)

    def read_fallback_safe(self, reader: NrxDocumentReaderBase, runPr: RunPr, alternateContent: AlternateContent) -> None:
        xmlReader = reader.xml_reader
        localeName = xmlReader.local_name
        prevContainer = reader.cur_container
        tmpContainer = reader.cur_container.clone(False)
        reader.add_and_push_container(tmpContainer)
        try:
            self.read_r_children(reader, attrcollectionextension.clone(runPr), False)
        except Exception as e:
            while xmlReader.read_child(localeName):
                xmlReader.ignore_element_no_warn()
            NrxRunReaderBase.clear_tmp_container(reader, tmpContainer, prevContainer)
            tmpContainer = None
            msg = self.__read_fallback_err_tmpl.format(e.message)
            reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes, msg)
        alternateContent.fall_back = tmpContainer
        fallbackShape = tmpContainer.first_child if tmpContainer is not None else None
        if isinstance(fallbackShape, ShapeBase):
            fallbackShape.is_fallback = True
        runPr.alternate_content = alternateContent
        NrxRunReaderBase.clear_tmp_container(reader, tmpContainer, prevContainer)

    def read_fld_char(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        self.flush_run(reader, runPr)
        self.__fld_char_reader.read(reader, runPr)

    def read_footnote(self, reader: NrxDocumentReaderBase, runPr: RunPr, footnoteType: FootnoteType) -> bool:
        self.flush_run(reader, runPr)
        id = -1
        suppressRef = False
        xmlReader = reader.xml_reader
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "id":
                id = xmlReader.value_as_int
            elif name == "customMarkFollows" or name == "suppressRef":
                suppressRef = xmlReader.value_as_bool
        footnote = self.get_footnote(reader, id, footnoteType, runPr)
        if footnote is None:
            return False
        footnote.is_auto = not suppressRef
        footnote.set_run_pr_internal(runPr)
        rReadingCompleted = suppressRef and NrxRunReaderBase.read_custom_footnote_mark(reader, runPr, footnote, id)
        reader.add_child(footnote)
        return rReadingCompleted

    @abstractmethod
    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        raise NotImplementedError

    @staticmethod
    def read_legacy_page_number(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        NrxRunReaderBase.flush_run(reader, runPr)
        fieldNodes = miscrwutil.create_page_field(reader.document, runPr)
        for fieldNode in fieldNodes:
            reader.add_child(fieldNode)

    def read_r_children(self, reader: NrxDocumentReaderBase, runPr: RunPr, selfRecursive: bool) -> None:
        if _fast_paths.ENABLED:
            if _fast_body.read_run_children(self, reader, runPr, selfRecursive) is not _fast_paths.DECLINED:
                return
        self._read_r_children_port(reader, runPr, selfRecursive)

    def _read_r_children_port(self, reader: NrxDocumentReaderBase, runPr: RunPr, selfRecursive: bool) -> None:
        xmlReader = reader.xml_reader
        createNewRun = False
        isRunCreated = False
        xmlReader.move_to_element()
        tagName = xmlReader.local_name
        while xmlReader.read_child(tagName):
            rReadingCompleted = False
            name = xmlReader.local_name
            if name == "rPr":
                if createNewRun:
                    self.flush_run(reader, runPr)
                    runPr = RunPr()
                    createNewRun = False
                    isRunCreated = True
                self.__run_pr_reader.read(reader, runPr)
            elif name == "rFonts":
                self.__run_pr_reader.read_fonts(xmlReader, runPr)
            elif name == "ruby":
                self.read_ruby(reader, runPr)
            elif name in ("t", "instrText", "delText", "delInstrText"):
                self.read_text(reader, runPr)
                createNewRun = True
            elif name == "fldChar":
                self.flush_run(reader, runPr)
                runPr = attrcollectionextension.clone(runPr)
                self.read_fld_char(reader, runPr)
                runPr = attrcollectionextension.clone(runPr)
            elif name == "tab":
                if not selfRecursive:
                    xmlReader.run_text_builder.append(controlchar.Tab)
                    createNewRun = True
            elif name == "cr":
                xmlReader.run_text_builder.append(controlchar.ParagraphBreak)
            elif name == "softHyphen":
                xmlReader.run_text_builder.append(controlchar.OptionalHyphen)
            elif name == "noBreakHyphen":
                xmlReader.run_text_builder.append(controlchar.NonBreakingHyphen)
            elif name == "sym":
                self.read_symbol(reader, runPr)
                runPr = attrcollectionextension.clone(runPr)
                isRunCreated = True
            elif name in ("endnoteReference", "endnote"):
                rReadingCompleted = self.read_footnote(reader, runPr, FootnoteType.Endnote)
            elif name in ("footnoteReference", "footnote"):
                rReadingCompleted = self.read_footnote(reader, runPr, FootnoteType.Footnote)
            elif name in ("footnoteRef", "endnoteRef"):
                NrxRunReaderBase.read_special_char(reader, runPr, controlchar.FootnoteRefChar)
            elif name == "separator":
                NrxRunReaderBase.read_special_char(reader, runPr, controlchar.FootnoteSeparatorChar)
            elif name == "continuationSeparator":
                NrxRunReaderBase.read_special_char(reader, runPr, controlchar.FootnoteContinuationChar)
            elif name in ("commentReference", "annotation", "content"):
                if not reader.is_equation_xml_reader:
                    self.read_comment(reader, runPr)
            elif name == "annotationRef":
                NrxRunReaderBase.read_special_char(reader, runPr, controlchar.AnnotationRefChar)
            elif name == "pgNum":
                NrxRunReaderBase.read_legacy_page_number(reader, runPr)
            elif name == "AlternateContent":
                self.read_alternate_content(reader, attrcollectionextension.clone(runPr))
            elif name == "ptab":
                NrxRunReaderBase.read_absolute_position_tab(reader, runPr)
            elif name == "commentRangeStart":
                self.flush_run(reader, runPr)
                docxcommentsreader.read_comment_range_start(reader)
            elif name == "commentRangeEnd":
                self.flush_run(reader, runPr)
                docxcommentsreader.read_comment_range_end(reader)
            else:
                if not self.read_text_level_element(reader, runPr):
                    self.read_r_children(reader, runPr, True)
            if rReadingCompleted:
                break
        if isRunCreated:
            self.flush_run(reader, runPr)

    def read_ruby(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        from aspose.words_foss.model.text.ruby import Ruby
        ruby = Ruby()
        runPr.set_attr(fontattr.Ruby, ruby)
        xmlReader = reader.xml_reader
        while xmlReader.read_child("ruby"):
            name = xmlReader.local_name
            if name == "rubyPr":
                NrxRunReaderBase.read_ruby_pr(reader, ruby)
            elif name == "rt":
                self.read_ruby_run(reader, ruby.top)
            elif name == "rubyBase":
                self.read_ruby_run(reader, ruby.base)
            else:
                xmlReader.ignore_element()

    @staticmethod
    def read_ruby_pr(reader: NrxDocumentReaderBase, ruby: 'Ruby') -> None:
        xmlReader = reader.xml_reader
        complianceInfo = reader.compliance_info
        while xmlReader.read_child("rubyPr"):
            name = xmlReader.local_name
            if name == "rubyAlign":
                ruby.Alignment = nrxrunenum.xml_to_ruby_alignment(xmlReader.read_val())
            elif name == "hps":
                ruby.TopSize = xmlReader.read_val_as_half_points(complianceInfo)
            elif name == "hpsRaise":
                ruby.Distance = xmlReader.read_val_as_half_points(complianceInfo)
            elif name == "hpsBaseText":
                ruby.BaseSize = xmlReader.read_val_as_half_points(complianceInfo)
            elif name == "lid":
                lid = xmlReader.read_val()
                language = localeconverter.docx_tag_to_locale(lid) if reader.is_docx else localeconverter.wml_tag_to_locale(lid)
                ruby.Language = Language(language)
            else:
                xmlReader.ignore_element()

    def read_ruby_run(self, reader: NrxDocumentReaderBase, rubyChunks: 'RubyChunkCollection') -> None:
        from aspose.words_foss.model.text.rubychunk import RubyChunk
        xmlReader = reader.xml_reader
        tagName = xmlReader.local_name
        tempContainer = Paragraph(reader.document)
        while xmlReader.read_child(tagName):
            name = xmlReader.local_name
            if name in ("ins", "del", "r"):
                savedContainer = reader.cur_container
                reader.cur_container = tempContainer
                tempContainer.get_child_nodes(NodeType.Any, False).clear()
                self.read(reader)
                run = tempContainer.first_run
                chunk = RubyChunk()
                chunk.Text = run.text
                chunk.RunPr = attrcollectionextension.clone(run.run_pr)
                rubyChunks.add(chunk)
                reader.cur_container = savedContainer
            else:
                xmlReader.ignore_element()

    @staticmethod
    def read_special_char(reader: NrxDocumentReaderBase, runPr: RunPr, c: str) -> None:
        NrxRunReaderBase.flush_run(reader, runPr)
        reader.add_child(SpecialChar(reader.document, c, runPr))

    @staticmethod
    def read_symbol(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        NrxRunReaderBase.flush_run(reader, runPr)
        symbolRunPr = attrcollectionextension.clone(runPr)
        symbolRunPr.remove(fontattr.CharacterCategoryHint)
        sym = reader.xml_reader.read_symbol(symbolRunPr)
        symbolRunPr.set_attr(fontattr.Sys_Symbol, True)
        if ord(sym) != 0xA0:
            fontInfo = reader.document.font_infos[symbolRunPr.name_ascii]
            if fontInfo is not None and fontInfo.charset == codepage.SymbolCharSet:
                sym = fontutil.symbol_to_unicode(sym)
        if NrxRunReaderBase.is_reference_mark_chunk(reader, symbolRunPr):
            footnote = reader.cur_container.last_non_annotation_child
            footnote.reference_mark = (footnote.reference_mark or '') + sym
        else:
            reader.add_child(Run(reader.document, sym, symbolRunPr))

    @abstractmethod
    def read_table(self, reader: NrxDocumentReaderBase) -> None:
        raise NotImplementedError

    def read_text(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_body.read_text(self, reader, runPr) is not _fast_paths.DECLINED:
                return
        self._read_text_port(reader, runPr)

    def _read_text_port(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xmlReader = reader.xml_reader
        elementName = xmlReader.local_name
        preserveSpace = reader.preserve_space or (xmlReader.read_attribute("space", "") == "preserve") or (elementName != "t")
        while xmlReader.read_child_with_text_values(elementName, anyxmltexthandlingconsts.TextAndSignificant):
            name = xmlReader.local_name
            if name == "":
                t = xmlReader.value
                t = t.replace(controlchar.CrLf, controlchar.Space)
                t = t.lstrip(controlchar.LineFeedChar)
                t = t.replace(controlchar.Lf, controlchar.Space)
                t = t.replace(controlchar.Cr, controlchar.Space)
                if not preserveSpace:
                    t = t.strip(''.join(NrxRunReaderBase.__whitespace_chars))
                    t = t.replace('\t', ' ')
                if NrxRunReaderBase.is_default_text_input_char(t):
                    NrxRunReaderBase.read_special_char(reader, runPr, t[0])
                elif not NrxRunReaderBase.is_java_woodstox_whitespace(t):
                    xmlReader.run_text_builder.append(t)
            elif name == "noBreakHyphen":
                xmlReader.run_text_builder.append(controlchar.NonBreakingHyphen)
            elif name == "p":
                self.resilient_para_read(reader, runPr)
            elif name == "tbl":
                self.resilient_table_read(reader)
            else:
                self.read_text_level_element(reader, runPr)

    def read_text_level_element(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        xmlReader = reader.xml_reader
        readElement = True
        name = xmlReader.local_name
        if name in ("pic", "pict", "object"):
            readElement = self.read_vml_object(reader, runPr if reader.IsInAlternateContent else attrcollectionextension.clone(runPr))
        elif name == "drawing":
            NrxRunReaderBase.read_drawing_ml(reader, runPr)
        elif name == "AlternateContent":
            self.read_alternate_content(reader, attrcollectionextension.clone(runPr))
        elif name == "br":
            xmlReader.run_text_builder.append(NrxRunReaderBase.read_break(xmlReader, runPr))
        elif name == "fldChar":
            self.read_fld_char(reader, runPr)
        elif name == "fldSimple":
            self.__fld_simple_reader.read(reader, runPr)
        elif name == "r":
            self.read_core(reader, attrcollectionextension.clone(runPr))
        elif name == "tbl":
            self.resilient_table_read(reader)
        elif name == "body":
            self.resilient_body_read(reader)
        elif name == "rPr":
            self.__run_pr_reader.read(reader, runPr)
        elif name == "p":
            readElement = self.resilient_para_read_inside_inline(reader, runPr)
        elif name == "oMath":
            DocxMathReader.read_o_math(reader)
        elif name in ("hlink", "hyperlink"):
            self.resilient_hyperlink(reader, runPr)
        elif name == "sect":
            self.read_r_children(reader, runPr, False)
        elif name == "sectPr":
            reader.read_global_sect_pr(False)
        elif name == "bookmarkStart":
            self.flush_run(reader, runPr)
            docxbookmarkreader.read_start(reader)
        elif name == "bookmarkEnd":
            self.flush_run(reader, runPr)
            docxbookmarkreader.read_end(reader)
        elif name == "t":
            self.read_text(reader, runPr)
            self.flush_run(reader, runPr)
        else:
            readElement = self.read_format_specific(xmlReader.local_name, reader, runPr)
        return readElement

    def read_vml_object(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        self.flush_run(reader, runPr)
        if self.__vml_reader is None:
            return False
        shapes = self.__vml_reader.read(reader)
        for shapeBase in shapes:
            if shapeBase is not None:
                shapeBase.run_pr = runPr
                if shapeBase.is_image and shapeBase.wrap_type != WrapType.None_:
                    shapeBase.fix_zero_size(reader.is_docx)
                reader.add_child(shapeBase)
        return True

    def resilient_body_read(self, reader: NrxDocumentReaderBase) -> None:
        paragraph = reader.cur_container
        reader.pop_container(NodeType.Paragraph)
        if paragraph.get_child_nodes(NodeType.Any, False).count == 0:
            paragraph.remove()
        self.__story_reader.read_child(reader)
        reader.add_and_push_container(Paragraph(reader.document))

    def resilient_hyperlink(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        self.flush_run(reader, runPr)
        self.__hyperlink_reader.read(reader)

    def resilient_para_read(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        self.flush_run(reader, runPr)
        curParagraph = reader.cur_container
        reader.cur_container = curParagraph.parent_node
        isSectionBreak = self.__para_reader.read(reader)
        readParagraph = reader.cur_container.last_non_annotation_child
        if not isinstance(readParagraph, Paragraph):
            readParagraph = None
        if isSectionBreak:
            reader.start_new_section()
            reader.cur_container.append_child(curParagraph)
        if readParagraph is not None:
            targetParagraph = curParagraph.next_sibling_of_type(NodeType.Paragraph)
            if targetParagraph is None:
                targetParagraph = readParagraph
            while curParagraph.has_child_nodes:
                targetParagraph.prepend_child(curParagraph.last_child)
            readParagraph.insert_next(curParagraph)
            if curParagraph.node_type == NodeType.Paragraph:
                sourceParaPr = curParagraph.para_pr
                for key in sourceParaPr.get_keys():
                    if key == paraattr.Istd or key == paraattr.RsidP:
                        continue
                    readParagraph.para_pr.set_attr_no_override(key, sourceParaPr[key])
        reader.cur_container = curParagraph

    def resilient_para_read_inside_inline(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        nodeType = reader.cur_container.node_type
        if nodeType == NodeType.Paragraph:
            self.resilient_para_read(reader, runPr)
            return True
        if nodeType == NodeType.StructuredDocumentTag:
            self.resilient_para_read_inside_inline_sdt(reader)
            return True
        return False

    def resilient_para_read_inside_inline_sdt(self, reader: NrxDocumentReaderBase) -> None:
        resolver = reader.inline_resolver
        sdt = resolver.top_level_inline
        index = resolver.start_pending_inline(reader.cur_container, NodeType.Paragraph)
        self.__para_reader.read(reader)
        resolver.end_pending_inline(sdt, reader.cur_container.last_non_annotation_child, index)

    def resilient_table_into_para_read(self, reader: NrxDocumentReaderBase) -> None:
        paragraph = reader.cur_container
        reader.pop_container(NodeType.Paragraph)
        self.read_table(reader)
        table = reader.cur_container.last_child
        firstRow = table.first_row
        if firstRow is None or firstRow.first_cell is None:
            table.remove()
            reader.cur_container = paragraph
            return
        firstCellParagraph = firstRow.first_cell.get_child(NodeType.Paragraph, 0, True)
        if firstCellParagraph is not None:
            firstCellParagraph.insert_after(paragraph.first_child, None, None)
            paraPr = attrcollectionextension.clone(paragraph.para_pr)
            firstCellParagraph.para_pr.expand_to(paraPr)
            firstCellParagraph.para_pr = paraPr
        paragraph.remove()
        reader.add_and_push_container(paragraph)

    def resilient_table_into_sdt_read(self, reader: NrxDocumentReaderBase) -> None:
        resolver = reader.inline_resolver
        sdt = resolver.top_level_inline
        index = resolver.start_pending_inline(reader.cur_container, NodeType.Table)
        self.read_table(reader)
        resolver.end_pending_inline(sdt, reader.cur_container.last_non_annotation_child, index)

    def resilient_table_read(self, reader: NrxDocumentReaderBase) -> None:
        nodeType = reader.cur_container.node_type
        if nodeType == NodeType.Paragraph:
            self.resilient_table_into_para_read(reader)
        elif nodeType == NodeType.StructuredDocumentTag:
            self.resilient_table_into_sdt_read(reader)
        else:
            reader.xml_reader.ignore_element_unexpected(reader.is_docx)