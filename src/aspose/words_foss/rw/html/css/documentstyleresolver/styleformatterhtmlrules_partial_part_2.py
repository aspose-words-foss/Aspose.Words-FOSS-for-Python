from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssdocumentstylenames
else:
    cssdocumentstylenames = _lazy_import(globals(), 'cssdocumentstylenames', 'aspose.words_foss.rw.html.css', 'cssdocumentstylenames')


class StyleFormatterHtmlRules_partial_part_2:
    def update_predefined_style(self, styleIdentifier: StyleIdentifier) -> None:
        declarations = self._css_style_tracker.get_predefined_style_declarations(styleIdentifier)
        if declarations is not None:
            style = self._document.styles.get_by_sti(styleIdentifier, True)
            self.format(style, declarations)

    def update_predefined_styles(self) -> None:
        # Heading styles.
        # Note that there are 9 built-in heading styles in MS Word but only 6 heading elements in HTML (h1..h6).
        # However, HTML documents can define formating of headings 7..9 using the "-aw-style-name" property.
        sti = StyleIdentifier.Heading1
        while sti <= StyleIdentifier.Heading9:
            heading_style_declarations = self._css_style_tracker.get_predefined_style_declarations(sti)
            if heading_style_declarations is not None:
                style = self._document.styles.get_by_sti(sti, True)
                self.format(style, heading_style_declarations)

                # WORDSNET-9026 Use default font name for heading styles.
                # FOSS: font substitution was removed; the default substitution font name was "Times New Roman".
                if heading_style_declarations["font-family"] is None:
                    style.font.name = "Times New Roman"
                # WORDSNET-8693 By default, <h2> and <h5> elements use normal font, but 'Heading 2' and 'Heading 5' use italic font.
                if heading_style_declarations["font-style"] is None:
                    style.font.italic = False
            sti = StyleIdentifier(sti + 1)

        # WORDSNET-12924 MS Word sets kerning to 18pt on the 'Heading 1' style and so do we. Otherwise text imported
        # from <h1> elements gets longer and may wrap inappropriately.
        # Note that we don't want to create the 'Heading 1' style here unless it's explicitly declared in the document's
        # stylesheet.
        heading1_style = self._document.styles.get_by_sti(StyleIdentifier.Heading1, False)
        if heading1_style is not None:
            heading1_style.font.kerning = 18.0

        # Normal style.
        self.update_predefined_style(StyleIdentifier.Normal)

        # Supported character styles.
        for style_identifier in cssdocumentstylenames.get_character_style_identifiers():
            self.update_predefined_style(style_identifier)