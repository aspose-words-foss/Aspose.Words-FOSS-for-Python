from __future__ import annotations

import threading
from typing import overload

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmodel import CssBoxModel
    from aspose.words_foss.rw.html.css.csscascadingorderresolver import CssCascadingOrderResolver
    from aspose.words_foss.rw.html.css.csscomputeddeclarationresolver import CssComputedDeclarationResolver
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.cssinterdependencyresolver import CssInterdependencyResolver
    from aspose.words_foss.rw.html.css.cssreader import CssReader
    from aspose.words_foss.rw.html.css.cssresolver import CssResolver
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.cssuseragentformatting import CssUserAgentFormatting
    from aspose.words_foss.rw.html.css.elements.defaultelementstyleresolver import DefaultElementStyleResolver
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html.css.htmlattributeresolver import HtmlAttributeResolver
    from aspose.words_foss.rw.html.css.htmlelementcategorizer import HtmlElementCategorizer
    from aspose.words_foss.rw.html.css.cssfontfaceprovider import CssFontFaceProvider
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.rules.csspagerule import CssPageRule
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    CssBoxModel = _lazy_import(globals(), 'CssBoxModel', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmodel', 'CssBoxModel')
    CssCascadingOrderResolver = _lazy_import(globals(), 'CssCascadingOrderResolver', 'aspose.words_foss.rw.html.css.csscascadingorderresolver', 'CssCascadingOrderResolver')
    CssComputedDeclarationResolver = _lazy_import(globals(), 'CssComputedDeclarationResolver', 'aspose.words_foss.rw.html.css.csscomputeddeclarationresolver', 'CssComputedDeclarationResolver')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssInterdependencyResolver = _lazy_import(globals(), 'CssInterdependencyResolver', 'aspose.words_foss.rw.html.css.cssinterdependencyresolver', 'CssInterdependencyResolver')
    CssReader = _lazy_import(globals(), 'CssReader', 'aspose.words_foss.rw.html.css.cssreader', 'CssReader')
    CssResolver = _lazy_import(globals(), 'CssResolver', 'aspose.words_foss.rw.html.css.cssresolver', 'CssResolver')
    CssStyleTracker = _lazy_import(globals(), 'CssStyleTracker', 'aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker', 'CssStyleTracker')
    CssUserAgentFormatting = _lazy_import(globals(), 'CssUserAgentFormatting', 'aspose.words_foss.rw.html.css.cssuseragentformatting', 'CssUserAgentFormatting')
    DefaultElementStyleResolver = _lazy_import(globals(), 'DefaultElementStyleResolver', 'aspose.words_foss.rw.html.css.elements.defaultelementstyleresolver', 'DefaultElementStyleResolver')
    DocumentFormatter = _lazy_import(globals(), 'DocumentFormatter', 'aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter', 'DocumentFormatter')
    HtmlAttributeResolver = _lazy_import(globals(), 'HtmlAttributeResolver', 'aspose.words_foss.rw.html.css.htmlattributeresolver', 'HtmlAttributeResolver')
    HtmlElementCategorizer = _lazy_import(globals(), 'HtmlElementCategorizer', 'aspose.words_foss.rw.html.css.htmlelementcategorizer', 'HtmlElementCategorizer')


class CssClassFactory:
    __standards_factory: CssClassFactory = None
    __standards_factory_lock: threading.RLock = threading.RLock()

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, documentMode: CssDocumentMode, /) -> None: ...
    @overload
    def __init__(self, documentMode: CssDocumentMode, omittedUserAgentFormatting: CssUserAgentFormatting, defaultQuirksBodyColor: DrColor, applyFormattingAsMsWord: bool, /) -> None: ...
    def __init__(self, documentMode: CssDocumentMode = ..., omittedUserAgentFormatting: CssUserAgentFormatting = ..., defaultQuirksBodyColor: DrColor = ..., applyFormattingAsMsWord: bool = ..., /) -> None:
        if documentMode is ...:
            documentMode = CssDocumentMode.Standards
        if omittedUserAgentFormatting is ...:
            omittedUserAgentFormatting = CssUserAgentFormatting.None_
        if defaultQuirksBodyColor is ...:
            defaultQuirksBodyColor = DrColor.Black
        if applyFormattingAsMsWord is ...:
            applyFormattingAsMsWord = False
        self.__document_mode: CssDocumentMode = documentMode
        self.__omitted_user_agent_formatting: CssUserAgentFormatting = omittedUserAgentFormatting
        self.__default_quirks_body_color: DrColor = defaultQuirksBodyColor
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    def create_cascading_order_resolver(self) -> CssCascadingOrderResolver:
        return CssCascadingOrderResolver()

    def create_computed_declaration_resolver(self) -> CssComputedDeclarationResolver:
        return CssComputedDeclarationResolver(self.__apply_formatting_as_ms_word)

    def create_css_box_model(self) -> CssBoxModel:
        apply_default_paragraph_formatting = (self.__omitted_user_agent_formatting & CssUserAgentFormatting.Paragraph) == 0
        return CssBoxModel(
            self.__document_mode,
            apply_default_paragraph_formatting,
            self.__apply_formatting_as_ms_word)

    def create_css_interdependency_resolver(self) -> CssInterdependencyResolver:
        return CssInterdependencyResolver(self.__omitted_user_agent_formatting)

    def create_css_reader(self, baseUri: str, htmlResourceLoader: HtmlResourceLoader) -> CssReader:
        return CssReader(
            baseUri,
            htmlResourceLoader,
            self.__document_mode,
            self.__apply_formatting_as_ms_word)

    def create_css_resolver(self, documentRules: list[CssStyleRule]) -> CssResolver:
        return CssResolver(
            documentRules,
            self.create_default_element_style_resolver(),
            self.create_cascading_order_resolver(),
            self.create_css_interdependency_resolver(),
            self.create_computed_declaration_resolver(),
            self.__document_mode,
            self.__default_quirks_body_color)

    def create_default_element_style_resolver(self) -> DefaultElementStyleResolver:
        return DefaultElementStyleResolver(
            self.__document_mode,
            self.__omitted_user_agent_formatting,
            self.__apply_formatting_as_ms_word)

    def create_document_formatter(self, document: Document, defaultParagraphIstd: int, defaultFontIstd: int, cssStyleTracker: CssStyleTracker, useHtmlBlocks: bool, cssFontFaceProvider: CssFontFaceProvider) -> DocumentFormatter:
        return DocumentFormatter(
            document,
            defaultParagraphIstd,
            defaultFontIstd,
            self.__omitted_user_agent_formatting,
            cssStyleTracker,
            useHtmlBlocks,
            cssFontFaceProvider)

    def create_html_element_categorizer(self) -> HtmlElementCategorizer:
        return HtmlElementCategorizer(self)

    def create_style_tracker(self, cssReaderRules: list[CssStyleRule], cssReaderPageRules: list[CssPageRule], htmlElementInlineCssStyle: str, bodyElementInlineCssStyle: str, cssResolver: CssResolver, applyFormattingAsMsWord: bool, useHtmlBlocks: bool) -> CssStyleTracker:
        return CssStyleTracker(
            cssReaderRules,
            cssReaderPageRules,
            htmlElementInlineCssStyle,
            bodyElementInlineCssStyle,
            cssResolver,
            HtmlElementCategorizer(self),
            HtmlAttributeResolver(),
            cssResolver.default_element_style_resolver,
            self.create_computed_declaration_resolver(),
            self.create_css_box_model(),
            applyFormattingAsMsWord,
            useHtmlBlocks)

    @staticmethod
    def standards_factory() -> CssClassFactory:
        # Double-checked locking pattern.
        if CssClassFactory.__standards_factory is None:
            with CssClassFactory.__standards_factory_lock:
                if CssClassFactory.__standards_factory is None:
                    CssClassFactory.__standards_factory = CssClassFactory(CssDocumentMode.Standards)
        return CssClassFactory.__standards_factory