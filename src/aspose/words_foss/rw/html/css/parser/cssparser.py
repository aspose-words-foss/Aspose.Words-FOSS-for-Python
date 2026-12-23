from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.cssparser_partial_part_1 import CssParser_partial_part_1
from aspose.words_foss.rw.html.css.parser.cssparser_partial_part_2 import CssParser_partial_part_2
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.cssdegreevalue import CssDegreeValue
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.parser.csslisttokensource import CssListTokenSource
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixes import CssNamespacePrefixes
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixresolver import CssNamespacePrefixResolver
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.rules.values.csspercentagevalue import CssPercentageValue
    from aspose.words_foss.rw.html.css.properties.csspropertydeffactory import get_property_def
    from aspose.words_foss.rw.html.css.parser.cssruleliststack import CssRuleListStack
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorparser import CssSelectorParser
    from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokenizertokensource import CssTokenizerTokenSource
    from aspose.words_foss.rw.html.css.parser.csstokensource import CssTokenSource
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
    from aspose.words_foss.rw.html.css.parser.csstokentypestack import CssTokenTypeStack
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssurivalue import CssUriValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssDegreeValue = _lazy_import(globals(), 'CssDegreeValue', 'aspose.words_foss.rw.html.css.rules.values.cssdegreevalue', 'CssDegreeValue')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssFunctionValue = _lazy_import(globals(), 'CssFunctionValue', 'aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue', 'CssFunctionValue')
    CssHashValue = _lazy_import(globals(), 'CssHashValue', 'aspose.words_foss.rw.html.css.rules.values.csshashvalue', 'CssHashValue')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssListTokenSource = _lazy_import(globals(), 'CssListTokenSource', 'aspose.words_foss.rw.html.css.parser.csslisttokensource', 'CssListTokenSource')
    CssNamespacePrefixes = _lazy_import(globals(), 'CssNamespacePrefixes', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixes', 'CssNamespacePrefixes')
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssPercentageValue = _lazy_import(globals(), 'CssPercentageValue', 'aspose.words_foss.rw.html.css.rules.values.csspercentagevalue', 'CssPercentageValue')
    get_property_def = _lazy_import(globals(), 'get_property_def', 'aspose.words_foss.rw.html.css.properties.csspropertydeffactory', 'get_property_def')
    CssRuleListStack = _lazy_import(globals(), 'CssRuleListStack', 'aspose.words_foss.rw.html.css.parser.cssruleliststack', 'CssRuleListStack')
    CssSelectorParser = _lazy_import(globals(), 'CssSelectorParser', 'aspose.words_foss.rw.html.css.rules.selectors.cssselectorparser', 'CssSelectorParser')
    CssStringValue = _lazy_import(globals(), 'CssStringValue', 'aspose.words_foss.rw.html.css.rules.values.cssstringvalue', 'CssStringValue')
    CssStyleRule = _lazy_import(globals(), 'CssStyleRule', 'aspose.words_foss.rw.html.css.rules.cssstylerule', 'CssStyleRule')
    CssTokenizerTokenSource = _lazy_import(globals(), 'CssTokenizerTokenSource', 'aspose.words_foss.rw.html.css.parser.csstokenizertokensource', 'CssTokenizerTokenSource')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')
    CssTokenTypeStack = _lazy_import(globals(), 'CssTokenTypeStack', 'aspose.words_foss.rw.html.css.parser.csstokentypestack', 'CssTokenTypeStack')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssUriValue = _lazy_import(globals(), 'CssUriValue', 'aspose.words_foss.rw.html.css.rules.values.cssurivalue', 'CssUriValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssParser(CssParser_partial_part_1, CssParser_partial_part_2):
    def __init__(self, documentMode: CssDocumentMode, stylesheetUri: str, multipleStylesheetNamespacePrefixResolver: CssNamespacePrefixResolver) -> None:
        self.__rule_lists: CssRuleListStack = CssRuleListStack()
        self.__declared_namespaces: CssNamespacePrefixes = CssNamespacePrefixes()
        self.__can_process_more_namespace_rules: bool = True
        self.__can_process_more_import_rules: bool = True
        self.__stylesheet_base_uri: str = None
        if stylesheetUri is not None:
            stylesheet_base_uri = uriutil.get_directory_href(stylesheetUri)
            if stringutil.has_chars(stylesheet_base_uri) and (stylesheet_base_uri != "."):
                self.__stylesheet_base_uri = stylesheet_base_uri
        self.__is_in_quirks_mode: bool = documentMode == CssDocumentMode.Quirks
        self.__multiple_stylesheet_namespace_prefix_resover: CssNamespacePrefixResolver = multipleStylesheetNamespacePrefixResolver

    def build_style_rule(self, selectorTokens: list[CssToken], declarationTokens: list[CssToken]) -> CssStyleRule:
        selectors = self.parse_selectors(selectorTokens)
        if len(selectors) == 0:
            return None
        declarations = self.consume_declaration_list(CssListTokenSource(declarationTokens), False)
        return CssStyleRule(selectors, declarations)

    def consume_and_parse_declaration(self, tokenSource: CssTokenSource, name: str) -> CssDeclarationCollection:

        # A colon character between the name and the value of a property.
        token = tokenSource.consume_whitespace_and_token()
        if token.type_ != CssTokenType.Colon:
            if (token.type_ != CssTokenType.Semicolon) and not token.is_eof():
                tokenSource.reconsume()
            return None

        # Tokens that constitute the value of the property.
        value: list[CssToken] = []
        CssParser.consume_component_sequence(tokenSource, CssTokenType.Semicolon, value)
        tokenSource.consume()  # ';' or EOF

        # Check if the declaration is important. Look for trailing "!important" tokens with optional whitespace and
        # remove them if found.
        is_important = CssParser.parse_and_remove_important_keyword(value)

        return self.parse_declaration(name, value, is_important)

    @staticmethod
    def consume_block(tokenSource: CssTokenSource, result: list[CssToken]) -> None:
        CssParser.consume_component_sequence(tokenSource, CssTokenType.BlockBracketRight, result)
        tokenSource.consume()  # '}' or EOF

    @staticmethod
    def consume_component(tokenSource: CssTokenSource, result: list[CssToken]) -> None:
        token = tokenSource.consume()
        # The calling code must make sure there is a token to consume.

        # If the result is None, the calling code wants to skip the component and is not interested in its value.
        if result is not None:
            result.append(token)

        stop_token_type = CssParser.get_component_stop_token_type(token.type_)
        if stop_token_type != CssTokenType.Eof:
            CssParser.consume_component_sequence(tokenSource, stop_token_type, result)
            if tokenSource.has_more_tokens():
                ending_token = tokenSource.consume()
                if result is not None:
                    result.append(ending_token)

    @staticmethod
    def consume_component_sequence(tokenSource: CssTokenSource, stopTokenType: CssTokenType, result: list[CssToken]) -> None:
        # Since components may be nested, we maintain a stack of stop tokens for each nesting level.
        # Nested components are not common so the stack is allocated lazily.
        nested_stop_tokens = None

        while True:
            token = tokenSource.consume()
            if token.is_eof():
                # Reached the EOF. Stop reading.
                break

            if (nested_stop_tokens is not None) and not nested_stop_tokens.is_empty:
                # Finished reading a nested component value. Forget its stop token.
                if token.type_ == nested_stop_tokens.peek():
                    nested_stop_tokens.pop()
            elif token.type_ == stopTokenType:
                # Encountered the stop token of the whole sequence. Stop reading and leave the stop token unconsumed.
                tokenSource.reconsume()
                break

            # If the result is None, the calling code wants to skip the component and is not interested in its value.
            if result is not None:
                result.append(token)

            nested_stop_token_type = CssParser.get_component_stop_token_type(token.type_)
            if nested_stop_token_type != CssTokenType.Eof:
                # Encountered a nested component value. Allocate the nested stop tokens stack if needed and remember
                # the stop token.
                if nested_stop_tokens is None:
                    nested_stop_tokens = CssTokenTypeStack()
                nested_stop_tokens.push(nested_stop_token_type)

    def consume_declaration_list(self, tokenSource: CssTokenSource, expectNestedAtRules: bool) -> CssDeclarationCollection:
        result = CssDeclarationCollectionBuilder()
        while True:
            token = tokenSource.consume_whitespace_and_token()
            if token.is_eof():
                break

            if expectNestedAtRules and (token.type_ == CssTokenType.AtKeyword):
                # This might be, for example, a margin at-rule (like @top-left) nested in a @page rule.
                # At-rules are not supported in declaration lists, so the rule is skipped.
                CssParser.skip_at_rule(tokenSource)
            else:
                token_type = token.type_
                if token_type == CssTokenType.Semicolon:
                    # Empty declaration. Skip it.
                    pass
                elif token_type == CssTokenType.Ident:
                    declarations = self.consume_and_parse_declaration(tokenSource, token.text)
                    if declarations is not None:
                        result.add_or_replace_if_more_or_equally_important(declarations)
                else:
                    tokenSource.reconsume()
                    while True:
                        next_token = tokenSource.consume()
                        if (next_token.type_ == CssTokenType.Semicolon) or next_token.is_eof():
                            break
                        tokenSource.reconsume()
                        CssParser.consume_component(tokenSource, None)

        return result.get_declarations()

    @staticmethod
    def get_component_stop_token_type(startTokenType: CssTokenType) -> CssTokenType:
        if startTokenType == CssTokenType.BlockBracketLeft:
            return CssTokenType.BlockBracketRight
        if startTokenType == CssTokenType.SquareBracketLeft:
            return CssTokenType.SquareBracketRight
        if (startTokenType == CssTokenType.RoundBracketLeft) or (startTokenType == CssTokenType.Function):
            return CssTokenType.RoundBracketRight
        return CssTokenType.Eof

    @staticmethod
    def parse_and_remove_important_keyword(valueTokens: list[CssToken]) -> bool:
        # Search backward for the "important" keyword.
        i = len(valueTokens) - 1
        while i >= 0:
            value_token = valueTokens[i]
            if value_token.type_ == CssTokenType.Ident:
                ascii_case_insensitive_text = stringutil.ascii_lower_case(value_token.text)
                if ascii_case_insensitive_text == "important":
                    break
            if not value_token.is_whitespace():
                # Stop parsing if we meet anything but "important" or whitespace.
                return False
            i -= 1

        # Return if the value contains only the "important" identifier followed by whitespace.
        i -= 1
        if i < 0:
            return False

        # Search backward for the "!" character.
        while i >= 0:
            value_token = valueTokens[i]
            if value_token.is_delim("!"):
                # Remove the "!important" part from the value.
                del valueTokens[i:]
                return True
            if not value_token.is_whitespace():
                # Stop parsing if we meet anything but "!" or whitespace.
                return False
            i -= 1

        return False

    def parse_declaration(self, propertyName: str, value: list[CssToken], isImportant: bool) -> CssDeclarationCollection:
        # CSS property names contain only ASCII characters and are case-insensitive.
        property_def = get_property_def(stringutil.ascii_lower_case(propertyName))

        css_values = CssParser.parse_space_separated_value_list(CssListTokenSource(value), self.__stylesheet_base_uri)
        if css_values.count != 0:
            return property_def.create_declarations(css_values, isImportant, self.__is_in_quirks_mode)
        return None

    def parse_selectors(self, tokens: list[CssToken]) -> list[CssSelector]:
        selectors: list[CssSelector] = []
        selector_tokens: list[CssToken] = []
        # One step past the end of the token list, so the last token is processed inside the loop.
        for i in range(len(tokens) + 1):
            # If the current token is a selector separator (comma or EOF), parse the selector tokens collected so far.
            if (i >= len(tokens)) or (tokens[i].type_ == CssTokenType.Comma):
                # Remove trailing whitespace.
                if (len(selector_tokens) > 0) and selector_tokens[-1].is_whitespace():
                    selector_tokens.pop()

                selector = CssSelectorParser.parse(selector_tokens, self.__declared_namespaces)
                if selector is not None:
                    selectors.append(selector)
                else:
                    # Parsing error. If any selector cannot be parsed, the whole selector list is considered
                    # malformed, and the whole rule must be ignored.
                    return []

                selector_tokens.clear()
            # Collect tokens of the current selector. Remove leading whitespace.
            elif (len(selector_tokens) > 0) or not tokens[i].is_whitespace():
                selector_tokens.append(tokens[i])
        return selectors

    @staticmethod
    def parse_space_separated_value_list(tokenSource: CssTokenSource, stylesheetBaseUri: str) -> CssValueList:
        result: list[CssValue] = []

        tokenSource.consume_optional_whitespace()

        while tokenSource.has_more_tokens():
            value = CssParser.parse_value(tokenSource, stylesheetBaseUri)
            if value is None:
                # Parsing error.
                return CssValueList()
            result.append(value)

            tokenSource.consume_optional_whitespace()

        return CssValueList(*result)

    @staticmethod
    def parse_unit(value: str) -> CssUnit:
        text = stringutil.ascii_lower_case(value)
        if text == "in":
            return CssUnit.In
        if text == "cm":
            return CssUnit.Cm
        if text == "mm":
            return CssUnit.Mm
        if text == "pt":
            return CssUnit.Pt
        if text == "pc":
            return CssUnit.Pc
        if text == "px":
            return CssUnit.Px
        if text == "em":
            return CssUnit.Em
        if text == "ex":
            return CssUnit.Ex
        if text == "rem":
            return CssUnit.Rem
        return CssUnit.None_

    @overload
    @staticmethod
    def parse_value(css: str, /) -> CssValue: ...
    @overload
    @staticmethod
    def parse_value(tokenSource: CssTokenSource, stylesheetBaseUri: str, /) -> CssValue: ...
    @staticmethod
    def parse_value(css: str | CssTokenSource, stylesheetBaseUri: str = ..., /) -> CssValue:
        if isinstance(css, str):
            # internal static CssValue ParseValue(string css)
            string_token_source = CssTokenizerTokenSource(css)
            string_token_source.consume_optional_whitespace()
            string_value = CssParser.parse_value(string_token_source, "")

            if (string_value is None) or (string_value.value_type == CssValueType.Comma) or (string_value.value_type == CssValueType.Solidus):
                return None

            return string_value if string_token_source.consume_whitespace_and_token().is_eof() else None

        # private static CssValue ParseValue(CssTokenSource tokenSource, string stylesheetBaseUri)
        token_source = css
        stylesheet_base_uri = stylesheetBaseUri
        token = token_source.consume()

        # Is used as a value in the "font" shorthand property.
        if token.is_delim("/"):
            return CssValue.solidus()

        token_type = token.type_
        if token_type == CssTokenType.String:
            return CssStringValue(token.text)
        if token_type == CssTokenType.Comma:
            return CssValue.comma()
        if token_type == CssTokenType.Number:
            return CssNumberValue(token.value)
        if token_type == CssTokenType.Percentage:
            return CssPercentageValue(token.value)
        if token_type == CssTokenType.Dimension:
            if stringutil.ascii_lower_case(token.unit) == "deg":
                return CssDegreeValue(token.value)

            unit = CssParser.parse_unit(token.unit)
            return CssLengthValue(token.value, unit) if unit != CssUnit.None_ else None
        if token_type == CssTokenType.Function:
            # CSS function names are ASCII case-insensitive.
            name = stringutil.ascii_lower_case(token.text)

            parameters: list[CssValue] = []
            while True:
                parameter_token = token_source.consume_whitespace_and_token()
                if parameter_token.is_eof():
                    return None
                if parameter_token.type_ == CssTokenType.RoundBracketRight:
                    return CssFunctionValue(name, CssValueList(*parameters))
                token_source.reconsume()
                # Note that the parameter might be a function too.
                parameter = CssParser.parse_value(token_source, stylesheet_base_uri)
                if parameter is None:
                    return None
                parameters.append(parameter)
        if token_type == CssTokenType.Ident:
            return CssIdentifierValue(token.text)
        if token_type == CssTokenType.Hash:
            return CssHashValue(token.text)
        if token_type == CssTokenType.Url:
            uri = CssParser.resolve_relative_uri(stylesheet_base_uri, token.text)
            return CssUriValue(uri)

        # Parsing error. Unexpected token.
        return None

    @staticmethod
    def resolve_relative_uri(stylesheetBaseUri: str, uri: str) -> str:
        if (stylesheetBaseUri is not None) and not uriutil.is_absolute_href(uri):
            uri = uriutil.construct_absolute_uri(stylesheetBaseUri, uri)
        return uri

    @staticmethod
    def skip_at_rule(tokenSource: CssTokenSource) -> None:
        # Any at-rule starts with an at-token followed by a possibly empty prelude (sequence of components) and is
        # ended with a semicolon, EOF, or a '{'-block.
        at_rule_end_reached = False
        while not at_rule_end_reached:
            token = tokenSource.consume()
            token_type = token.type_
            if (token_type == CssTokenType.Semicolon) or (token_type == CssTokenType.Eof):
                # This at-rule ends with a semicolon or EOF.
                at_rule_end_reached = True
            elif token_type == CssTokenType.BlockBracketLeft:
                # This at-rule ends with a block. Skip it too.
                CssParser.consume_block(tokenSource, None)
                at_rule_end_reached = True
            else:
                # Skip prelude components.
                tokenSource.reconsume()
                CssParser.consume_component(tokenSource, None)