from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.rw.markdown.writer.markdowninlinecodewriter import MarkdownInlineCodeWriter
    from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterstate import MarkdownEmphasisWriterState
    from aspose.words_foss.rw.markdown.writer.markdownsubscriptemphasiswriter import MarkdownSubscriptEmphasisWriter
    from aspose.words_foss.rw.markdown.writer.markdownsuperscriptemphasiswriter import MarkdownSuperscriptEmphasisWriter
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    MarkdownInlineCodeWriter = _lazy_import(globals(), 'MarkdownInlineCodeWriter', 'aspose.words_foss.rw.markdown.writer.markdowninlinecodewriter', 'MarkdownInlineCodeWriter')
    MarkdownEmphasisWriterState = _lazy_import(globals(), 'MarkdownEmphasisWriterState', 'aspose.words_foss.rw.markdown.writer.markdownemphasiswriterstate', 'MarkdownEmphasisWriterState')
    MarkdownSubscriptEmphasisWriter = _lazy_import(globals(), 'MarkdownSubscriptEmphasisWriter', 'aspose.words_foss.rw.markdown.writer.markdownsubscriptemphasiswriter', 'MarkdownSubscriptEmphasisWriter')
    MarkdownSuperscriptEmphasisWriter = _lazy_import(globals(), 'MarkdownSuperscriptEmphasisWriter', 'aspose.words_foss.rw.markdown.writer.markdownsuperscriptemphasiswriter', 'MarkdownSuperscriptEmphasisWriter')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterbase import MarkdownEmphasisWriterBase
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines


class MarkdownEmphasesWriter:
    @overload
    def __init__(self, contentLines: TxtContentLines, writer: MarkdownWriter, warningCallback: IWarningCallback, /) -> None: ...
    @overload
    def __init__(self, contentLines: TxtContentLines, inline: IInline, writer: MarkdownWriter, /) -> None: ...
    def __init__(self, contentLines: TxtContentLines, writer: MarkdownWriter | IInline, warningCallback: IWarningCallback | MarkdownWriter, /) -> None:
        from aspose.words_foss.rw.markdown.writer.markdownboldemphasiswriter import MarkdownBoldEmphasisWriter
        from aspose.words_foss.rw.markdown.writer.markdownitalicemphasiswriter import MarkdownItalicEmphasisWriter
        from aspose.words_foss.rw.markdown.writer.markdownstrikethroughwriter import MarkdownStrikeThroughWriter

        if writer is None or isinstance(writer, IInline):
            # The overload (contentLines, inline, writer): the writer is the third argument.
            inline = writer
            markdown_writer = warningCallback
            warning_callback = None
            if inline is not None:
                warning_callback = inline.document_i_inline.warning_callback
        else:
            # The overload (contentLines, writer, warningCallback).
            inline = None
            markdown_writer = writer
            warning_callback = warningCallback

        self.__warning_callback: IWarningCallback = warning_callback
        self.__writer: MarkdownWriter = markdown_writer
        self.__emphases_writers: list[MarkdownEmphasisWriterBase] = []

        # Create emphases writers.
        self.__emphases_writers.append(MarkdownBoldEmphasisWriter(contentLines, inline))
        self.__emphases_writers.append(MarkdownItalicEmphasisWriter(contentLines, inline))
        self.__emphases_writers.append(MarkdownStrikeThroughWriter(contentLines, inline))
        self.__emphases_writers.append(MarkdownSubscriptEmphasisWriter(contentLines, inline))
        self.__emphases_writers.append(MarkdownSuperscriptEmphasisWriter(contentLines, inline))
        # WORDSNET-26248 Implemented export of underline formatting.
        if self.__writer.save_options.export_underline_formatting:
            from aspose.words_foss.rw.markdown.writer.markdownunderlinewriter import MarkdownUnderlineWriter
            self.__emphases_writers.append(MarkdownUnderlineWriter(contentLines, inline))

        # Create InlineCode writer.
        self.__inline_code_writer: MarkdownInlineCodeWriter = MarkdownInlineCodeWriter(contentLines, inline)

    def append_emphases(self, src: IInline) -> None:
        self.update_writers_state(src)
        self.write_closing_delimiters()

        # The InlineCode delimiter can be written immediately, because it is not affected by whitespace
        # characters. Also, as InlineCode delimiter is not a whitespace character itself, any other delimiters
        # can be written before InlineCode. So, flush emphases just now in this case.
        if self.__inline_code_writer.state == MarkdownEmphasisWriterState.Opening:
            self.flush_pending_opening_emphases()

            # Note, InlineCode delimiter should be written at the very end.
            # Otherwise, all other delimiters become just literals inside the InlineCode block.
            self.__inline_code_writer.open()

    def clear_opening_queue(self) -> None:
        for writer in self.__emphases_writers:
            if writer.is_pending_for_opening:
                writer.is_pending_for_opening = False
                self.warn_lost_formatting(writer)

    def close(self, closingWriter: MarkdownEmphasisWriterBase) -> bool:

        # The emphasis can be closed successfully, if it has delimiter char different from the opening
        # delimiter of the next following emphasis. Note, that if we here, then there cannot be already
        # opened inner emphases, but there is pending ones in opening queue.
        for openingWriter in self.__emphases_writers:
            if not openingWriter.is_pending_for_opening:
                continue

            # Try to change delimiter to make it to be different with adjacent opening emphasis.
            if closingWriter.is_same_delimiter_char(openingWriter) and not closingWriter.switch_to_underscore():
                # We encounter a pending for opening emphasis that cannot be properly opened.
                # But we still can close the target emphasis.
                closingWriter.close()

                # This can be improved by checking each pending emphasis independently,
                # but for a moment just clear the whole opening queue.
                self.clear_opening_queue()
                return False

        # The emphasis can be successfully closed.
        closingWriter.close()
        return True

    def flush_pending_opening_emphases(self) -> None:
        for writer in self.__emphases_writers:
            if writer.is_pending_for_opening:
                writer.open()

    def get_next_opened(self, writer: MarkdownEmphasisWriterBase) -> MarkdownEmphasisWriterBase:

        next_emphasis = None
        for cur_writer in self.__emphases_writers:
            if cur_writer.is_opened and cur_writer.compare_to(writer) > 0:
                if next_emphasis is None or cur_writer.compare_to(next_emphasis) < 0:
                    next_emphasis = cur_writer

        return next_emphasis

    @property
    def is_in_inline_code(self) -> bool:
        return self.__inline_code_writer.is_opened

    @property
    def is_inline_code_opening(self) -> bool:
        return self.__inline_code_writer.state == MarkdownEmphasisWriterState.Opening

    def try_close_probe_all_closings(self) -> None:
        while True:
            is_success_closed = False
            for writer in self.__emphases_writers:
                if writer.state != MarkdownEmphasisWriterState.Closing:
                    continue

                # There should not be inner opened emphases. Otherwise, they never will be closed.
                if self.get_next_opened(writer) is None:
                    writer.close()
                    is_success_closed = True

            if not is_success_closed:
                break

    def try_close_swapping_openings(self) -> None:
        for writer in self.__emphases_writers:
            if writer.state != MarkdownEmphasisWriterState.Closing:
                continue

            next_opened = self.get_next_opened(writer)
            while writer.swap(next_opened):
                next_opened = self.get_next_opened(writer)

            if next_opened is None:
                writer.close()

    @overload
    def try_close_with_close_open(self) -> None: ...
    @overload
    def try_close_with_close_open(self, writer: MarkdownEmphasisWriterBase, /) -> bool: ...
    def try_close_with_close_open(self, writer: MarkdownEmphasisWriterBase = ..., /) -> None | bool:
        if writer is ...:
            for cur in self.__emphases_writers:
                if cur.state == MarkdownEmphasisWriterState.Closing:
                    self.try_close_with_close_open(cur)
            return None

        if not writer.is_opened:
            return True

        # First try to close still opened inner emphasis.
        next_opened = self.get_next_opened(writer)
        if next_opened is not None:
            if not self.try_close_with_close_open(next_opened):
                return False

        # Check either the emphasis should be just closed (without opening).
        if writer.state == MarkdownEmphasisWriterState.Closing:
            return self.close(writer)

        # Close and then open the emphasis.
        writer.close()
        writer.is_pending_for_opening = True

        return True

    def update_writers_state(self, inline: IInline) -> None:
        for writer in self.__emphases_writers:
            writer.UseHtmlSyntax = self.__writer.use_html_syntax
            writer.update_state(inline)

        self.__inline_code_writer.update_state(inline)

    def warn_lost_formatting(self, emphasis: MarkdownEmphasisWriterBase) -> None:
        if self.__warning_callback is not None:
            description = warningstrings.MarkdownFormattingLost.format(emphasis.get_string())
            self.__warning_callback.warning(
                WarningInfo(WarningType.MajorFormattingLoss, WarningSource.Markdown, description)
            )

    def write_closing_delimiters(self) -> None:
        if self.__inline_code_writer.state == MarkdownEmphasisWriterState.Closing:
            self.__inline_code_writer.close()

        # Tries to close opened emphases using different strategies.
        self.try_close_probe_all_closings()
        self.try_close_swapping_openings()
        self.try_close_with_close_open()