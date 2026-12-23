from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatter import FontFormatter
    from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatter import ParagraphFormatter
    from aspose.words_foss.model.styles.style import Style
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')


class StyleFormatter:
    def __init__(self, document: Document, cssStyleTracker: CssStyleTracker, paragraphFormatter: ParagraphFormatter, fontFormatter: FontFormatter) -> None:
        self.__character_styles: list[Style] = []

        self._document: Document = document
        self._css_style_tracker: CssStyleTracker = cssStyleTracker
        self._paragraph_formatter: ParagraphFormatter = paragraphFormatter
        self._font_formatter: FontFormatter = fontFormatter

    def get_model_style(self, styleType: StyleType) -> Style:
        raise NotImplementedError

    def get_parent_character_style(self) -> Style:
        return stackextension.top(self.__character_styles)

    def handle_paragraph_start(self) -> None:
        pass

    def handle_span_end(self) -> None:
        self.__character_styles.pop()

    def handle_span_start(self) -> None:
        style = self.get_model_style(StyleType.Character)
        if style is None:
            style = self.get_parent_character_style()
        self.__character_styles.append(style)

    def post_update_styles(self) -> None:
        pass

    @property
    def style_without_declarations(self) -> Style:
        raise NotImplementedError

    def update_predefined_styles(self) -> None:
        raise NotImplementedError