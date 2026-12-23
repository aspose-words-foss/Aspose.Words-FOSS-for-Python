from __future__ import annotations
from dotnet.exceptions import InvalidOperationException
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatter import StyleFormatter
from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterhtmlrules_partial_part_1 import StyleFormatterHtmlRules_partial_part_1
from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterhtmlrules_partial_part_2 import StyleFormatterHtmlRules_partial_part_2
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatter import FontFormatter
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlselectorstylecache import HtmlSelectorStyleCache
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatter import ParagraphFormatter
    from aspose.words_foss.model.styles.style import Style
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    HtmlSelectorStyleCache = _lazy_import(globals(), 'HtmlSelectorStyleCache', 'aspose.words_foss.rw.html.css.documentstyleresolver.htmlselectorstylecache', 'HtmlSelectorStyleCache')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')


class StyleFormatterHtmlRules(StyleFormatterHtmlRules_partial_part_1, StyleFormatterHtmlRules_partial_part_2, StyleFormatter):
    def __init__(self, document: Document, cssStyleTracker: CssStyleTracker, defaultParagraphIstd: int, defaultFontIstd: int, fontFormatter: FontFormatter, paragraphFormatter: ParagraphFormatter) -> None:
        self.__too_many_styles: bool = False
        self.__style_without_declarations: Style = None
        super().__init__(document, cssStyleTracker, paragraphFormatter, fontFormatter)
        self.__selector_style_cache: HtmlSelectorStyleCache = HtmlSelectorStyleCache()
        self.__default_paragraph_istd: int = defaultParagraphIstd
        self.__default_font_istd: int = defaultFontIstd

    def create_new_style(self, preferredName: str, type: StyleType) -> Style:
        # This method is not designed for creation of list styles.

        if self.__too_many_styles:
            return None

        try:
            istd = self._document.styles.get_next_free_istd()
        except InvalidOperationException:
            self.__too_many_styles = True
            return None

        name = self._document.styles.get_unique_style_name(preferredName)
        style = Style.create(type, istd, StyleIdentifier.User, name)
        self._document.styles.add(style)
        if type != StyleType.Table:
            style.based_on_istd = self.get_default_style_istd(type)
        else:
            style.based_on_istd = styleindex.TableNormal
        return style

    def get_default_style_istd(self, styleType: StyleType) -> int:
        if styleType == StyleType.Paragraph:
            istd = self.__default_paragraph_istd
        elif styleType == StyleType.Character:
            istd = self.__default_font_istd
        elif styleType == StyleType.Table:
            istd = styleindex.Nil
        else:
            istd = styleindex.Nil
        return istd

    def get_predefined_style(self, selector: CssSelector, styleType: StyleType) -> Style:
        if styleType != StyleType.Paragraph:
            return None

        css = selector.to_css()
        if css == "h1":
            sti = StyleIdentifier.Heading1
        elif css == "h2":
            sti = StyleIdentifier.Heading2
        elif css == "h3":
            sti = StyleIdentifier.Heading3
        elif css == "h4":
            sti = StyleIdentifier.Heading4
        elif css == "h5":
            sti = StyleIdentifier.Heading5
        elif css == "h6":
            sti = StyleIdentifier.Heading6
        else:
            sti = StyleIdentifier.Nil

        if sti != StyleIdentifier.Nil:
            return self._document.styles.get_by_sti(sti, True)
        return None

    def get_style_by_element(self, element: IHtmlElementProvider, hrefAttributeValue: str, styleType: StyleType) -> Style:
        style_identifier = StyleIdentifier.Nil
        if styleType == StyleType.Paragraph:
            element_name = element.element_name.lower()
            if element_name == "h1":
                style_identifier = StyleIdentifier.Heading1
            elif element_name == "h2":
                style_identifier = StyleIdentifier.Heading2
            elif element_name == "h3":
                style_identifier = StyleIdentifier.Heading3
            elif element_name == "h4":
                style_identifier = StyleIdentifier.Heading4
            elif element_name == "h5":
                style_identifier = StyleIdentifier.Heading5
            elif element_name == "h6":
                style_identifier = StyleIdentifier.Heading6
            else:
                # Ignore.
                pass

        # WORDSNET-27579 Map <a>, <em>, and <strong> to built-in character styles.
        if styleType == StyleType.Character:
            element_name = element.element_name.lower()
            if element_name == "a":
                # In HTML, an <a> element is a hyperlink only if it has a non-empty "href" attribute.
                if stringutil.has_chars(hrefAttributeValue):
                    style_identifier = StyleIdentifier.Hyperlink
            elif element_name == "em":
                style_identifier = StyleIdentifier.Emphasis
            elif element_name == "strong":
                style_identifier = StyleIdentifier.Strong
            else:
                # Ignore.
                pass

        # Return a built-in style. Create it if needed.
        if style_identifier != StyleIdentifier.Nil:
            return self._document.styles.get_by_sti(style_identifier, True)

        # In MS Word if inline element doesn't have its own style it inherits style from parent span element.
        if styleType == StyleType.Character:
            parent_character_style = self.get_parent_character_style()
            if parent_character_style is not None:
                return parent_character_style

        # Return a default style. Create it if needed.
        istd = self.get_default_style_istd(styleType)
        if istd != styleindex.Nil:
            return self._document.styles.get_by_istd(istd, True)
        return None

    @property
    def style_without_declarations(self) -> Style:
        return self.__style_without_declarations