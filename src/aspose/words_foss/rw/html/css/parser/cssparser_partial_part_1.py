from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssfontfacerule import CssFontFaceRule
    from aspose.words_foss.rw.html.css.rules.cssimportrule import CssImportRule
    from aspose.words_foss.rw.html.css.rules.csslistrule import CssListRule
    from aspose.words_foss.rw.html.css.rules.csslistruleprelude import CssListRulePrelude
    from aspose.words_foss.rw.html.css.parser.csslisttokensource import CssListTokenSource
    from aspose.words_foss.rw.html.css.rules.cssmediaquerylist import CssMediaQueryList
    from aspose.words_foss.rw.html.css.rules.cssmediarule import CssMediaRule
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.css.rules.csspagerule import CssPageRule
    from aspose.words_foss.rw.html.css.rules.csspageselector import CssPageSelector
    from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokensource import CssTokenSource
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssFontFaceRule = _lazy_import(globals(), 'CssFontFaceRule', 'aspose.words_foss.rw.html.css.rules.cssfontfacerule', 'CssFontFaceRule')
    CssImportRule = _lazy_import(globals(), 'CssImportRule', 'aspose.words_foss.rw.html.css.rules.cssimportrule', 'CssImportRule')
    CssListRule = _lazy_import(globals(), 'CssListRule', 'aspose.words_foss.rw.html.css.rules.csslistrule', 'CssListRule')
    CssListRulePrelude = _lazy_import(globals(), 'CssListRulePrelude', 'aspose.words_foss.rw.html.css.rules.csslistruleprelude', 'CssListRulePrelude')
    CssListTokenSource = _lazy_import(globals(), 'CssListTokenSource', 'aspose.words_foss.rw.html.css.parser.csslisttokensource', 'CssListTokenSource')
    CssMediaQueryList = _lazy_import(globals(), 'CssMediaQueryList', 'aspose.words_foss.rw.html.css.rules.cssmediaquerylist', 'CssMediaQueryList')
    CssMediaRule = _lazy_import(globals(), 'CssMediaRule', 'aspose.words_foss.rw.html.css.rules.cssmediarule', 'CssMediaRule')
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')
    CssPageRule = _lazy_import(globals(), 'CssPageRule', 'aspose.words_foss.rw.html.css.rules.csspagerule', 'CssPageRule')
    CssPageSelector = _lazy_import(globals(), 'CssPageSelector', 'aspose.words_foss.rw.html.css.rules.csspageselector', 'CssPageSelector')
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssParser_partial_part_1:
    def add_rule_to_current_list(self, rule: CssRule) -> None:
        if rule is None:
            return

        self._CssParser__rule_lists.current_rule_list.append(rule)

        # Note that we don't check for @charset here, because our parser doesn't support @charset rules
        # and always ignores them.
        if self._CssParser__rule_lists.is_top_level and not isinstance(rule, CssImportRule):
            # @import rules must precede other well-formed rules except @charset and other @import rules.
            self._CssParser__can_process_more_import_rules = False
            # @namespace rules must precede other well-formed rules except @charset, @import, and other @namespace rules.
            self._CssParser__can_process_more_namespace_rules = False

    def begin_nested_media_rule(self, prelude: list[CssToken]) -> None:
        media_query_list = self.consume_media_query_list(CssListTokenSource(prelude))
        self._CssParser__rule_lists.begin_nested_media_rule(media_query_list)

        # @import and @namespace rules must precede any well-formed @media rules.
        self._CssParser__can_process_more_import_rules = False
        self._CssParser__can_process_more_namespace_rules = False

    @staticmethod
    def build_media_rule(mediaQueryList: CssMediaQueryList, nestedRules: list[CssRule]) -> CssMediaRule:
        # Inside @media rules, we allow only style, @page, and other @media rules. Remove rules of other types.
        filtered_out_rule_count = 0
        for inner_rule in nestedRules:
            if not CssParser_partial_part_1.is_allowed_inside_media_rule(inner_rule.type_):
                filtered_out_rule_count += 1

        # Place filtered rules into an array.
        nested_rules_array: list[CssRule] = [None] * (len(nestedRules) - filtered_out_rule_count)
        rule_index = 0
        for inner_rule in nestedRules:
            if CssParser_partial_part_1.is_allowed_inside_media_rule(inner_rule.type_):
                nested_rules_array[rule_index] = inner_rule
                rule_index += 1

        return CssMediaRule(mediaQueryList, nested_rules_array)

    def consume_at_rule(self, tokenSource: CssTokenSource, isTopLevel: bool) -> CssRule:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        # at-rule names are ASCII case-insensitive.
        name = tokenSource.consume().text
        name = stringutil.ascii_lower_case(name)

        prelude = self.consume_at_rule_prelude(tokenSource)
        block_start_token = tokenSource.consume()  # ';', '}', or EOF.

        # Consume the block if there is any.
        block = None
        if block_start_token.type_ == CssTokenType.BlockBracketLeft:
            block = []
            CssParser.consume_block(tokenSource, block)

        at_rule = self.parse_at_rule(name, prelude, block, isTopLevel)
        return at_rule

    @staticmethod
    def consume_at_rule_prelude(tokenSource: CssTokenSource) -> list[CssToken]:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        prelude: list[CssToken] = []
        token = tokenSource.consume()
        while (
            (token.type_ != CssTokenType.Eof)
            and (token.type_ != CssTokenType.Semicolon)
            and (token.type_ != CssTokenType.BlockBracketLeft)
        ):
            tokenSource.reconsume()
            CssParser.consume_component(tokenSource, prelude)
            token = tokenSource.consume()
        tokenSource.reconsume()
        return prelude

    @staticmethod
    def consume_media_query_list(tokenSource: CssTokenSource) -> CssMediaQueryList:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        token = tokenSource.consume_whitespace_and_token()
        if token.is_eof():
            # Empty media query list is valid and is equivalent to the "all" media type.
            return CssMediaQueryList(True)
        tokenSource.reconsume()

        media_type_tokens: list[CssToken] = []

        media_type = None
        found_supported_media_type = False
        while True:
            token = tokenSource.consume_whitespace_and_token()

            if token.is_eof() or (token.type_ == CssTokenType.Comma):
                if (media_type == "all") or (media_type == "screen"):
                    found_supported_media_type = True

                if token.is_eof():
                    # The list is well-formed and contains only supported media types.
                    return CssMediaQueryList(found_supported_media_type)

                # Comma separator. Start parsing a new list item.
                media_type = None
            else:
                tokenSource.reconsume()
                media_type_tokens.clear()
                CssParser.consume_component(tokenSource, media_type_tokens)

                if (
                    (media_type is None)
                    and (len(media_type_tokens) == 1)
                    and (media_type_tokens[0].type_ == CssTokenType.Ident)
                ):
                    # Media types are ASCII case-insensitive.
                    media_type = stringutil.ascii_lower_case(token.text)
                else:
                    # Unexpected token. The current list item contains anything other than one indent and optional
                    # whitespace. This media query is not supported.
                    media_type = ""

    def consume_style_rule(self, tokenSource: CssTokenSource) -> CssStyleRule:
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        selector_tokens: list[CssToken] = []
        reached_eof = False
        while not reached_eof:
            token = tokenSource.consume()
            if token.type_ == CssTokenType.Eof:
                tokenSource.reconsume()
                reached_eof = True
            elif token.type_ == CssTokenType.BlockBracketLeft:
                declaration_tokens: list[CssToken] = []
                CssParser.consume_block(tokenSource, declaration_tokens)
                return self.build_style_rule(selector_tokens, declaration_tokens)
            else:
                tokenSource.reconsume()
                CssParser.consume_component(tokenSource, selector_tokens)

        # Reached end of file.
        return None

    def end_nested_media_rule(self) -> None:
        media_rule = self.build_media_rule(
            self._CssParser__rule_lists.current_media_query_list,
            self._CssParser__rule_lists.current_rule_list,
        )
        self._CssParser__rule_lists.end_nested_media_rule()
        self.add_rule_to_current_list(media_rule)

    @staticmethod
    def is_allowed_inside_media_rule(ruleType: CssRuleType) -> bool:
        return (
            (ruleType == CssRuleType.Style)
            or (ruleType == CssRuleType.Media)
            or (ruleType == CssRuleType.Page)
        )

    def parse_and_process_namespace_rule(self, preludeTokens: list[CssToken], blockTokens: list[CssToken]) -> None:
        # @namespace rules cannot have a block.
        if blockTokens is not None:
            return

        stream = CssListTokenSource(preludeTokens)
        token = stream.consume_whitespace_and_token()

        # Optional prefix.
        prefix = ""
        if token.type_ == CssTokenType.Ident:
            # Namespace prefixes are case-sensitive.
            prefix = token.text

            token = stream.consume_whitespace_and_token()

        # Namespace name.
        if (token.type_ != CssTokenType.String) and (token.type_ != CssTokenType.Url):
            return
        name = token.text

        token = stream.consume_whitespace_and_token()
        if not token.is_eof():
            return

        declared_namespaces = self._CssParser__declared_namespaces
        resolver = self._CssParser__multiple_stylesheet_namespace_prefix_resover

        # Get a prefix that will be unique among all parsed stylesheets.
        # Individual stylesheets may use same namespace prefixes for different namespaces. If we're going to combine
        # rules imported from different stylesheets, we need to make sure all namespace names use unique prefixes.
        if stringutil.has_chars(prefix):
            redefined_namespace = declared_namespaces.get_namespace(prefix)
        else:
            redefined_namespace = declared_namespaces.default_namespace_for_elements

        if (redefined_namespace is not None) and redefined_namespace.is_specific:
            # If we have already processed a namespace with the same prefix in this stylesheet, re-use the unique prefix
            # that we've computed for that existing namespace.
            if resolver is not None:
                unique_prefix = resolver.redefine_prefix(redefined_namespace.name, name)
            else:
                unique_prefix = redefined_namespace.prefix
        else:
            # We haven't yet processed a namespace with this prefix in this stylesheet but we might have met the same
            # prefix in other stylesheets. Make sure different namespaces don't have the same prefix in parsed rules.
            if resolver is not None:
                unique_prefix = resolver.get_prefix(name, prefix)
            else:
                unique_prefix = prefix

        # If the namespace rule is well-formed, remember the namespace.
        # Note that "prefix" is unique to this stylesheet only and "uniquePrefix" is unique among all stylesheets processed
        # by this instance of the CSS parser.
        declared_namespaces.set_namespace(prefix, CssNamespace(unique_prefix, name))

        # @import rules must precede other well-formed rules except @charset and other @import rules.
        # We've just parsed and processed a well-formed @namespace rule, so we cannot accept @import rules any more.
        self._CssParser__can_process_more_import_rules = False

    def parse_at_rule(
        self,
        name: str,
        preludeTokens: list[CssToken],
        blockTokens: list[CssToken],
        isTopLevel: bool,
    ) -> CssRule:
        # at-rule names are ASCII case-insensitive.

        if name == "import":
            if self._CssParser__can_process_more_import_rules:
                return self.parse_import_rule(
                    preludeTokens, blockTokens, self._CssParser__stylesheet_base_uri
                )
            # @import rules are ignored if they come after other rules.
            return None

        if name == "namespace":
            # Note that @namespace rules are processed internally by the parser in order to make declared
            # namespaces available to parsing of style rules.
            # @namespace rules cannot be nested inside other at-rules and thus they are ignored if we're parsing
            # a nested (not top-level) stylesheet.
            if self._CssParser__can_process_more_namespace_rules and isTopLevel:
                self.parse_and_process_namespace_rule(preludeTokens, blockTokens)
            # Note that we always return "null" here even if we successfully process the @namespace rule. That's because
            # @namespace rules are fully processed inside the parser and don't become visible to the calling code.
            return None

        if name == "page":
            return self.parse_page_rule(preludeTokens, blockTokens)

        if name == "font-face":
            return self.parse_font_face_rule(blockTokens)

        if name == "list":
            return self.parse_list_rule(preludeTokens, blockTokens)

        # Unsupported at-rule.
        return None

    def parse_font_face_rule(self, blockTokens: list[CssToken]) -> CssFontFaceRule:
        declarations = self.consume_declaration_list(CssListTokenSource(blockTokens), False)
        return CssFontFaceRule(declarations)

    @staticmethod
    def parse_import_rule(
        preludeTokens: list[CssToken],
        blockTokens: list[CssToken],
        baseUri: str,
    ) -> CssImportRule:
        # @import rules cannot have a block.
        if blockTokens is not None:
            return None

        token_source = CssListTokenSource(preludeTokens)

        # URL of the stylesheet to import.
        token = token_source.consume_whitespace_and_token()
        if (token.type_ != CssTokenType.String) and (token.type_ != CssTokenType.Url):
            return None
        from aspose.words_foss.rw.html.css.parser.cssparser import CssParser

        url = CssParser.resolve_relative_uri(baseUri, token.text)

        # If we don't support the media query, the @import rule is still considered well-formed and it must not be ignored.
        media_query_list = CssParser_partial_part_1.consume_media_query_list(token_source)
        return CssImportRule(url, media_query_list)

    def parse_list_rule(self, preludeTokens: list[CssToken], blockTokens: list[CssToken]) -> CssListRule:
        prelude_token_source = CssListTokenSource(preludeTokens)

        token = prelude_token_source.consume_whitespace_and_token()
        if (token.type_ != CssTokenType.Ident) or (token.type_ == CssTokenType.Eof):
            return None

        list_def_name = token.text

        list_level_name = ""
        token = prelude_token_source.consume_whitespace_and_token()
        if token.type_ == CssTokenType.Colon:
            token = prelude_token_source.consume_whitespace_and_token()
            list_level_name = token.text if (token.type_ == CssTokenType.Ident) else ""

            token = prelude_token_source.consume_whitespace_and_token()

        lfo_name = token.text if (token.type_ == CssTokenType.Ident) else ""

        token = prelude_token_source.consume_whitespace_and_token()
        if token.type_ != CssTokenType.Eof:
            return None

        list_rule_prelude = CssListRulePrelude(list_def_name, list_level_name, lfo_name)
        declarations = self.consume_declaration_list(CssListTokenSource(blockTokens), False)
        return CssListRule(list_rule_prelude, declarations)

    @staticmethod
    def parse_page_name(tokenSource: CssTokenSource) -> str:
        token = tokenSource.consume()
        page_name = None

        if token.type_ == CssTokenType.Ident:
            # Page names are case sensitive.
            page_name = token.text

            # According to the specification, the "auto" keyword (case-insensitive) is a valid page name that, however,
            # matches no pages. The reason is that "auto" is the default value of the "page" CSS property. In other words,
            # "auto" is the default page name in CSS.
            if stringutil.ascii_lower_case(page_name) == "auto":
                # Mark the page name as "recognized but not supported".
                page_name = ""

            token = tokenSource.consume()

        # There may be more than one pseudo-class. Parse them all.
        while token.type_ == CssTokenType.Colon:
            # Currently, we don't support @page pseudo-classes. That's why we mark the page name
            # as "recognized but not supported".
            page_name = ""

            # Parse the name of the pseudo-class.
            token = tokenSource.consume()
            if token.type_ != CssTokenType.Ident:
                # Parsing error. Unexpected token.
                return None

            # Check if the pseudo-class is recognized.
            pseudo_class_name = stringutil.ascii_lower_case(token.text)
            pseudo_class_is_recognized = (
                (pseudo_class_name == "first")
                or (pseudo_class_name == "left")
                or (pseudo_class_name == "right")
                or (pseudo_class_name == "blank")
            )
            if not pseudo_class_is_recognized:
                # If a pseudo-class is not recognized, the whole page name list is considered invalid.
                return None

            token = tokenSource.consume()

        tokenSource.reconsume()
        return page_name

    def parse_page_rule(self, preludeTokens: list[CssToken], blockTokens: list[CssToken]) -> CssPageRule:
        prelude_token_source = CssListTokenSource(preludeTokens)
        selector = self.parse_page_selector(prelude_token_source)
        if selector is None:
            # Parsing error.
            return None

        # Declarations of @page rules may contain nested margin at-rules. We don't support them but we must parse them.
        declarations = self.consume_declaration_list(CssListTokenSource(blockTokens), True)

        return CssPageRule(selector, declarations)

    @staticmethod
    def parse_page_selector(tokenSource: CssTokenSource) -> CssPageSelector:
        token = tokenSource.consume_whitespace_and_token()
        if token.is_eof():
            # Empty selector list. The rule is supported and it matches any page.
            return CssPageSelector(None)
        tokenSource.reconsume()

        page_names: list[str] = []
        current_page_name = None
        while True:
            token = tokenSource.consume_whitespace_and_token()

            if (token.type_ == CssTokenType.Comma) or (token.type_ == CssTokenType.Eof):
                # A list item has ended. If it's a supported page name, add it to the result.
                if current_page_name is None:
                    # A list item has not been recognized. The list is malformed.
                    return None

                # A page name will be empty if it is recognized but not supported.
                if current_page_name != "":
                    page_names.append(current_page_name)
                current_page_name = None

                # If the all list has been parsed and it is well-formed, return it. Note that the list of pages may
                # be empty if we recognize but don't support any of page selectors.
                if token.is_eof():
                    return CssPageSelector(list(page_names))
            elif (token.type_ == CssTokenType.Ident) or (token.type_ == CssTokenType.Colon):
                # Try to parse a page name.
                if current_page_name is None:
                    tokenSource.reconsume()
                    current_page_name = CssParser_partial_part_1.parse_page_name(tokenSource)
                else:
                    # Parsing error. We have already parsed this list item as a page name. The list is malformed.
                    return None
            else:
                # Unexpected token. Malformed list.
                return None

    def parse_rule_list(self, tokenSource: CssTokenSource) -> list[CssRule]:
        while tokenSource.has_more_tokens():
            token = tokenSource.consume()

            if self._CssParser__rule_lists.is_top_level and (
                (token.type_ == CssTokenType.Cdc) or (token.type_ == CssTokenType.Cdo)
            ):
                # HTML comment tokens '<--' and '-->' are ignored at the top level of stylesheets.
                continue

            if (not self._CssParser__rule_lists.is_top_level) and (
                token.type_ == CssTokenType.BlockBracketRight
            ):
                # Closing block brackets end nested rule lists if they appear at a nested level (not at the top level).
                self.end_nested_media_rule()
                continue

            if token.type_ == CssTokenType.Whitespace:
                # Skip whitespace.
                pass
            elif token.type_ == CssTokenType.AtKeyword:
                # at-rule names are ASCII case-insensitive.
                name = token.text
                name = stringutil.ascii_lower_case(name)

                # WORDSNET-24021 @media rules are processed in a special way, because they contain nested rule
                # lists. In order to avoid stack overflow exceptions we cannot parse those nested rule lists
                # recursively and we have to use an iterative approach.
                if name == "media":
                    prelude = self.consume_at_rule_prelude(tokenSource)
                    block_start_token = tokenSource.consume()  # ';', '{', or EOF.

                    # Semicolon and EOF tokens end a @media rule right away. Such a rule is malformed since it has
                    # no block, so we skip it. We process only @media rules that do have a block.
                    if block_start_token.type_ == CssTokenType.BlockBracketLeft:
                        self.begin_nested_media_rule(prelude)
                else:
                    tokenSource.reconsume()
                    at_rule = self.consume_at_rule(tokenSource, self._CssParser__rule_lists.is_top_level)
                    self.add_rule_to_current_list(at_rule)
            else:
                tokenSource.reconsume()
                style_rule = self.consume_style_rule(tokenSource)
                self.add_rule_to_current_list(style_rule)

        # At EOF, CSS parsers silently close all nested rule lists that are not closed correctly and don't have closing
        # '}' brackets.
        while not self._CssParser__rule_lists.is_top_level:
            self.end_nested_media_rule()

        return self._CssParser__rule_lists.current_rule_list