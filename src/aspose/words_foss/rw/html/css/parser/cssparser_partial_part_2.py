from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixresolver import CssNamespacePrefixResolver
    from aspose.words_foss.rw.html.css.parser.csstokenizertokensource import CssTokenizerTokenSource
else:
    CssNamespacePrefixResolver = _lazy_import(globals(), 'CssNamespacePrefixResolver', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixresolver', 'CssNamespacePrefixResolver')
    CssTokenizerTokenSource = _lazy_import(globals(), 'CssTokenizerTokenSource', 'aspose.words_foss.rw.html.css.parser.csstokenizertokensource', 'CssTokenizerTokenSource')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.cssmediaquerylist import CssMediaQueryList
    from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList


class CssParser_partial_part_2:
    @staticmethod
    def parse_declarations(css: str, documentMode: CssDocumentMode) -> CssDeclarationCollection:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        # CSS namespaces are used in CSS selectors only. Since CSS declarations cannot contain selectors, it is okay that
        # here we don't pass any CSS namespace prefix collector to the CSS parser.
        parser = CssParser(
            documentMode,
            "",
            None)

        # Note that if at-rules are expected, they are allowed to end with {}-blocks and have no semicolon character
        # at the end. Most modern browsers, however, don't follow the CSS specification and require all components
        # of a declaration list to be separated by semicolon characters.
        # According to the CSS specification, the following declaration list:
        #   "@media screen { color: blue } color: red"
        # must be equivalent to:
        #   "color: red"
        # However, modern browsers don't follow the specification and consider such a declaration list totally invalid.
        # We mimic the browsers' behavior.
        return parser.consume_declaration_list(CssTokenizerTokenSource(css), False)

    @staticmethod
    def parse_media_query_list(mediaQuery: str) -> CssMediaQueryList:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        return CssParser.consume_media_query_list(CssTokenizerTokenSource(mediaQuery))

    @staticmethod
    def parse_standalone_stylesheet(css: str, documentMode: CssDocumentMode) -> list[CssRule]:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        parser = CssParser(
            documentMode,
            "",
            CssNamespacePrefixResolver())
        return parser.parse_rule_list(CssTokenizerTokenSource(css))

    @staticmethod
    def parse_stylesheet(css: str, documentMode: CssDocumentMode, stylesheetUri: str, multipleStylesheetNamespacePrefixResolver: CssNamespacePrefixResolver) -> list[CssRule]:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        parser = CssParser(
            documentMode,
            stylesheetUri,
            multipleStylesheetNamespacePrefixResolver)
        return parser.parse_rule_list(CssTokenizerTokenSource(css))

    @staticmethod
    def parse_value_list(css: str) -> CssValueList:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        token_source = CssTokenizerTokenSource(css)
        result = CssParser.parse_space_separated_value_list(token_source, "")
        return result