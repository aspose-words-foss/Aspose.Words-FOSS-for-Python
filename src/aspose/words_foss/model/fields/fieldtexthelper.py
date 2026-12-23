from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from aspose.foundation.base import debug
from aspose.foundation.bidi.ibidiparagraphchardatamodifier import IBidiParagraphCharDataModifier
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.ifieldrunprprovider import IFieldRunPrProvider
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrboolex
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidichardata import BidiCharData
    from aspose.foundation.bidi.bidiparagraph import BidiParagraph
    from aspose.foundation.bidi.constantbidiparagraphleveloverride import ConstantBidiParagraphLevelOverride
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.document.paragraphbreakcharreplacement import ParagraphBreakCharReplacement
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrboolex = _lazy_import(globals(), 'attrboolex', 'aspose.words_foss.model.formatting', 'attrboolex')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    BidiParagraph = _lazy_import(globals(), 'BidiParagraph', 'aspose.foundation.bidi.bidiparagraph', 'BidiParagraph')
    ConstantBidiParagraphLevelOverride = _lazy_import(globals(), 'ConstantBidiParagraphLevelOverride', 'aspose.foundation.bidi.constantbidiparagraphleveloverride', 'ConstantBidiParagraphLevelOverride')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldFormattingResult = _lazy_import(globals(), 'FieldFormattingResult', 'aspose.words_foss.model.fields.format.fieldformattingresult', 'FieldFormattingResult')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ParagraphBreakCharReplacement = _lazy_import(globals(), 'ParagraphBreakCharReplacement', 'aspose.words_foss.model.document.paragraphbreakcharreplacement', 'ParagraphBreakCharReplacement')


class FieldTextHelper(IBidiParagraphCharDataModifier):
    __instance: FieldTextHelper

    def __init__(self) -> None:
        # Hide from using outside.
        pass

    @staticmethod
    def append_bidi_paragraph_runs(bidiParagraph: BidiParagraph, document: Document, runAppender: FieldTextHelper.IRunAppender, runPrProvider: IFieldRunPrProvider) -> None:
        for bidi_run in bidiParagraph.bidi_runs:
            if not stringutil.has_chars(bidi_run.text):
                continue

            run_pr = runPrProvider.get_run_pr()
            if bidi_run.rtl:
                run_pr.bidi = attrboolex.AttrBoolEx.True_
            else:
                run_pr.remove(fontattr.Bidi)

            run = Run(document, bidi_run.text, run_pr)
            runAppender.append(run)

    @staticmethod
    def append_single_line_text_runs_bidi_aware(text: str, document: Document, runAppender: FieldTextHelper.IRunAppender, runPrProvider: IFieldRunPrProvider, isRtlEmbedding: bool) -> None:
        if BidiParagraph.is_multi_paragraph_string(text):
            raise ArgumentException("A single-line text was expected.", "text")

        if document.field_options.is_bidi_text_supported_on_update:
            # Build and append BIDI-compatible text runs.
            bidi_paragraph = BidiParagraph(text, int(isRtlEmbedding), FieldTextHelper.__instance)
            FieldTextHelper.append_bidi_paragraph_runs(bidi_paragraph, document, runAppender, runPrProvider)
        else:
            # Build and append a single text run regardless of whether the text contains any RTL characters.
            runAppender.append(Run(document, text, runPrProvider.get_run_pr()))

    @staticmethod
    def create_document_builder_adapter(builder: DocumentBuilder) -> FieldTextHelper.DocumentBuilderAdapter:
        return FieldTextHelper.DocumentBuilderAdapter(builder)

    @staticmethod
    def create_run_list_builder() -> FieldTextHelper.RunListBuilder:
        return FieldTextHelper.RunListBuilder()

    @staticmethod
    def create_run_range_builder() -> FieldTextHelper.RunRangeBuilder:
        return FieldTextHelper.RunRangeBuilder()

    @staticmethod
    def get_single_line_text_run_list_bidi_aware(text: str, document: Document, runPrProvider: IFieldRunPrProvider, isRtlEmbedding: bool) -> list[Run]:
        builder = FieldTextHelper.create_run_list_builder()
        FieldTextHelper.append_single_line_text_runs_bidi_aware(text, document, builder, runPrProvider, isRtlEmbedding)
        return builder.get_list()

    @staticmethod
    def get_single_line_text_run_range_bidi_aware(text: str, document: Document, runPrProvider: IFieldRunPrProvider, isRtlEmbedding: bool) -> NodeRange:
        builder = FieldTextHelper.create_run_range_builder()
        FieldTextHelper.append_single_line_text_runs_bidi_aware(text, document, builder, runPrProvider, isRtlEmbedding)
        return builder.get_node_range()

    @overload
    @staticmethod
    def insert_run(builder: DocumentBuilder, text: RichString, /) -> None: ...

    @overload
    @staticmethod
    def insert_run(builder: DocumentBuilder, text: str, runPr: RunPr, /) -> None: ...

    @staticmethod
    def insert_run(builder: DocumentBuilder, text: RichString | str, runPr: RunPr = ..., /) -> None:
        if runPr is ...:
            for chunk in text.to_chunks():
                FieldTextHelper.insert_run(builder, chunk.value, chunk.run_pr)
            return

        runPr = attrcollectionextension.clone(runPr)
        builder.get_run_pr_copy().mirror_to(runPr, fontattr.RsidR, fontattr.RsidRPr)

        new_run_node = Run(builder.document, text, runPr)
        builder.insert_node(new_run_node)

    def modify(self, paragraph: BidiParagraph, textData: list[BidiCharData]) -> None:
        # Change BidiCharData items to produce MS-Word-like BIDI field result.
        embedding_level = paragraph.embedding_level
        for bidi_char in textData:
            if bidi_char.char_type in (BidiCharacterType.AN, BidiCharacterType.EN):
                # Numeric characters take the level of the previous character,
                # or the paragraph's level for the first one.
                bidi_char.emb_level = embedding_level
            else:
                embedding_level = bidi_char.emb_level

    @staticmethod
    def write_bidi_text(field: Field, builder: DocumentBuilder, text: str, isRtlEmbedding: bool) -> None:
        # Write BIDI-compatible text runs and paragraphs.
        level_override = (
            field.get_bidi_paragraph_level_override()
            if field is not None
            else ConstantBidiParagraphLevelOverride.get_instance(isRtlEmbedding)
        )

        bidi_paragraphs = BidiParagraph.split_string_to_paragraphs(text, level_override, FieldTextHelper.__instance)
        adapter = FieldTextHelper.create_document_builder_adapter(builder)

        for bidi_paragraph in bidi_paragraphs:
            FieldTextHelper.append_bidi_paragraph_runs(bidi_paragraph, builder.document, adapter, adapter)
            if stringutil.has_chars(bidi_paragraph.paragraph_separator):
                builder.insert_paragraph()

    @staticmethod
    def write_rich_string(builder: DocumentBuilder, text: RichString) -> None:
        # Adapted copy of the DocumentBuilder.WriteCore method.

        # Convert CrLf and Lf into Crs.
        normalized_text = (
            text.replace_internal(controlchar.CrLf, controlchar.Cr)
            .replace_internal(controlchar.Lf, controlchar.Cr)
        )

        # If text had any Crs insert paragraphs as appropriate.
        para_start = 0
        while para_start <= normalized_text.length:
            para_end = normalized_text.index_of(controlchar.ParagraphBreakChar, para_start)
            if para_end != -1:
                length = para_end - para_start
                if length > 0:
                    FieldTextHelper.insert_run(builder, normalized_text.substring(para_start, length))

                replacement = builder.paragraph_break_char_replacement
                if replacement == ParagraphBreakCharReplacement.Paragraph:
                    last_paragraph = builder.current_paragraph
                    new_paragraph = builder.insert_paragraph()

                    new_paragraph.paragraph_break_run_pr = last_paragraph.paragraph_break_run_pr
                    last_paragraph.paragraph_break_run_pr = normalized_text.get_internal(para_end).run_pr
                elif replacement == ParagraphBreakCharReplacement.ParagraphBreakChar:
                    FieldTextHelper.insert_run(builder, controlchar.ParagraphBreak, normalized_text.get_internal(para_end).run_pr)
                else:
                    raise ArgumentOutOfRangeException()

                para_start = para_end + 1
            else:
                # No more paragraph breaks are found.
                length = normalized_text.length - para_start
                if length > 0:
                    FieldTextHelper.insert_run(builder, normalized_text.substring(para_start, length))

                break

    @overload
    @staticmethod
    def write_text_bidi_aware(field: Field, builder: DocumentBuilder, text: str, /) -> None: ...

    @overload
    @staticmethod
    def write_text_bidi_aware(builder: DocumentBuilder, text: str, isRtlEmbedding: bool, /) -> None: ...

    @overload
    @staticmethod
    def write_text_bidi_aware(field: Field, builder: DocumentBuilder, result: FieldFormattingResult, /) -> None: ...

    @overload
    @staticmethod
    def write_text_bidi_aware(field: Field, builder: DocumentBuilder, text: str, isRtlEmbedding: bool, /) -> None: ...

    @staticmethod
    def write_text_bidi_aware(field: Field | DocumentBuilder, builder: DocumentBuilder | str, text: str | bool | FieldFormattingResult, isRtlEmbedding: bool = ..., /) -> None:
        if isinstance(builder, str):
            # (builder, text, isRtlEmbedding): there is no field.
            field, builder, text, isRtlEmbedding = None, field, builder, text
        elif isRtlEmbedding is ...:
            if isinstance(text, FieldFormattingResult):
                # (field, builder, result)
                result = text
                if not result.preserve_rich_formatting or builder.document.field_options.is_bidi_text_supported_on_update:
                    text = result.text.to_system_string()
                    isRtlEmbedding = False
                else:
                    FieldTextHelper.write_rich_string(builder, result.text)
                    return
            else:
                # (field, builder, text)
                isRtlEmbedding = False

        if not builder.document.field_options.is_bidi_text_supported_on_update:
            builder.write(text)
            return

        FieldTextHelper.write_bidi_text(field, builder, text, isRtlEmbedding)

    class IRunAppender(ABC):
        @abstractmethod
        def append(self, run: Run) -> None:
            raise NotImplementedError

    class DocumentBuilderAdapter(IRunAppender, IFieldRunPrProvider):
        def __init__(self, builder: DocumentBuilder) -> None:
            self.__builder: DocumentBuilder = builder

        def append(self, run: Run) -> None:
            self.__builder.insert_node(run)

        def get_run_pr(self) -> RunPr:
            return self.__builder.get_run_pr_copy()

    class RunListBuilder(IRunAppender):
        def __init__(self) -> None:
            self.__list: list[Run] = []

        def append(self, run: Run) -> None:
            self.__list.append(run)

        def get_list(self) -> list[Run]:
            return self.__list

    class RunRangeBuilder(IRunAppender):
        def __init__(self) -> None:
            self.__start_run: Run = None
            self.__end_run: Run = None

        def append(self, run: Run) -> None:
            if self.__start_run is None:
                self.__start_run = run

            if self.__end_run is None:
                self.__end_run = run
            else:
                parent = self.__end_run.parent_node
                if parent is None:
                    # Multiple runs must be stuck together by a parent node,
                    # so that a node enumerator can move between them.
                    parent = Paragraph(self.__end_run.document)
                    parent.insert_after(self.__end_run, None)

                parent.insert_after(run, self.__end_run)
                self.__end_run = run

        def get_node_range(self) -> NodeRange:
            if self.__start_run is not None and self.__end_run is not None:
                return NodeRange(self.__start_run, self.__end_run)
            return None


FieldTextHelper._FieldTextHelper__instance = FieldTextHelper()