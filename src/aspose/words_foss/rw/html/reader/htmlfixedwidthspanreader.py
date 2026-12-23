from __future__ import annotations

from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csstextalignstyleconverter
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections import stackextension
    from aspose.foundation.drawing.fonts.idrfontprovider import IDrFontProvider
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    csstextalignstyleconverter = _lazy_import(globals(), 'csstextalignstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csstextalignstyleconverter')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')


class HtmlFixedWidthSpanReader:

    class FixedWidthSpan:
        def __init__(self, span: HtmlElementNode, width: float) -> None:
            self.__span_element: HtmlElementNode = span
            self.__trailing_empty_space_width: float = width

        def add_text_width(self, width: float) -> None:
            self.__trailing_empty_space_width -= width

        @property
        def span_element(self) -> HtmlElementNode:
            return self.__span_element

        @property
        def trailing_empty_space_width(self) -> float:
            return self.__trailing_empty_space_width

        @trailing_empty_space_width.setter
        def trailing_empty_space_width(self, value: float) -> None:
            self.__trailing_empty_space_width = value

    def __init__(self, loadFormat: LoadFormat, formatter: DocumentFormatter, bidiTextArranger: HtmlBidiTextArranger, fontProvider: IDrFontProvider) -> None:
        # For now we preserve span's width only for MHTML files.
        self.__is_enabled: bool = loadFormat == LoadFormat.Mhtml
        self.__opened_spans: list[HtmlFixedWidthSpanReader.FixedWidthSpan] = []
        self.__formatter: DocumentFormatter = formatter
        self.__bidi_text_arranger: HtmlBidiTextArranger = bidiTextArranger
        self.__font_provider: IDrFontProvider = fontProvider

    def get_text_width(self, text: str, font: Font) -> float:
        drawing_font = self.__font_provider.fetch_dr_font(font.name, float(font.size), font.font_style)
        return drawing_font.get_text_width_points(text)

    def handle_span_end(self, node: HtmlElementNode, font: Font) -> str:
        if not self.is_supported_fixed_width_span():
            return ""

        # WORDSNET-17414 IE opens MHTML documents in IE 5 compatibility mode.
        # It looks like in this mode IE processes fixed-width bidi spans separately from surrounding text.
        self.__bidi_text_arranger.rearrange_and_write_text()

        # We don't need to do anything if we're not currently processing any fixed-width span or if the specified node
        # is not the fixed-width span that we're currently processing.
        span = stackextension.top(self.__opened_spans) if self.__opened_spans else None
        if span is None or span.span_element is not node:
            return ""

        # Forget the current span. We have finished processing it.
        self.__opened_spans.pop()

        # Use space characters to pad the trailing empty space (if any) of the span.
        # WORDSNET-27107 If the font size is explicitly set to zero, the calculation result will not be correct.
        if span.trailing_empty_space_width > 0 and not mathutil.is_zero(font.size):
            space_char_width = self.get_text_width(controlchar.Space, font)
            padding_char_count = mathutil.double_to_int(span.trailing_empty_space_width / space_char_width)
            return controlchar.SpaceChar * padding_char_count

        return ""

    def handle_span_start(self, node: HtmlElementNode) -> None:
        if not self.is_supported_fixed_width_span():
            return

        # WORDSNET-17414 IE opens MHTML documents in IE 5 compatibility mode.
        # It looks like in this mode IE processes fixed-width bidi spans separately from surrounding text.
        self.__bidi_text_arranger.rearrange_and_write_text()

        # Don't write sequence of space characters that pad fixed-width spans if text is not aligned with the start of
        # the span. We only support the case where text is followed by space.
        text_is_aligned_with_span_start = csstextalignstyleconverter.text_is_aligned_with_start(
            self.__formatter.element_declarations,
            self.__formatter.is_block_rtl())
        if not text_is_aligned_with_span_start:
            return

        width = self.__formatter.element_declarations.get_length("width")
        if width <= 0:
            return

        # We start to process a new fixed-width span.
        self.__opened_spans.append(HtmlFixedWidthSpanReader.FixedWidthSpan(node, width))

    def is_supported_fixed_width_span(self) -> bool:
        if not self.__is_enabled:
            return False

        # Normally, "width" has no effect on inline-level elements. However, it can be applied by Internet Explorer when
        # a document is opened in the IE5 compatibility mode, which is used for MHTML documents.
        display_type = self.__formatter.element_display_type
        if display_type != CssDisplayType.Inline and display_type != CssDisplayType.InlineBlock:
            return False

        return self.__formatter.element_declarations["width"] is not None

    def process_text(self, text: str, font: Font) -> None:
        if len(self.__opened_spans) > 0:
            text_width = self.get_text_width(text, font)
            # Add text's width to all fixed-width spans that enclose this text.
            for span in reversed(self.__opened_spans):
                span.add_text_width(text_width)