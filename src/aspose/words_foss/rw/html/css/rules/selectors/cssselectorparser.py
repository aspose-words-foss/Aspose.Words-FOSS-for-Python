from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorparser_partial_part_1 import CssSelectorParser_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules import cssindexargumentparser
    from aspose.words_foss.rw.html.css.rules.selectors.cssactiveselector import CssActiveSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributedashprefixselector import CssAttributeDashPrefixSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributenameselector import CssAttributeNameSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributeprefixselector import CssAttributePrefixSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributesubstringselector import CssAttributeSubstringSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributesuffixselector import CssAttributeSuffixSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributevalueselector import CssAttributeValueSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssattributewordselector import CssAttributeWordSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssclassselector import CssClassSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssemptyselector import CssEmptySelector
    from aspose.words_foss.rw.html.css.rules.selectors.csshoverselector import CssHoverSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssidselector import CssIdSelector
    from aspose.words_foss.rw.html.css.rules.cssindexargument import CssIndexArgument
    from aspose.words_foss.rw.html.css.rules.csslangargumentparser import CssLangArgumentParser
    from aspose.words_foss.rw.html.css.rules.selectors.csslangselector import CssLangSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csslinkselector import CssLinkSelector
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixes import CssNamespacePrefixes
    from aspose.words_foss.rw.html.css.rules.selectors.cssnotselector import CssNotSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssnthchildselector import CssNthChildSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssnthlastchildselector import CssNthLastChildSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssnthlastoftypeselector import CssNthLastOfTypeSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssnthoftypeselector import CssNthOfTypeSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssonlychildselector import CssOnlyChildSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssonlyoftypeselector import CssOnlyOfTypeSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csspseudoelementselector import CssPseudoElementSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssrootselector import CssRootSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
    from aspose.words_foss.rw.html.css.rules.selectors.csstypeselector import CssTypeSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssuniversalselector import CssUniversalSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssvisitedselector import CssVisitedSelector
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssindexargumentparser = _lazy_import(globals(), 'cssindexargumentparser', 'aspose.words_foss.rw.html.css.rules', 'cssindexargumentparser')
    CssActiveSelector = _lazy_import(globals(), 'CssActiveSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssactiveselector', 'CssActiveSelector')
    CssAttributeDashPrefixSelector = _lazy_import(globals(), 'CssAttributeDashPrefixSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributedashprefixselector', 'CssAttributeDashPrefixSelector')
    CssAttributeNameSelector = _lazy_import(globals(), 'CssAttributeNameSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributenameselector', 'CssAttributeNameSelector')
    CssAttributePrefixSelector = _lazy_import(globals(), 'CssAttributePrefixSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributeprefixselector', 'CssAttributePrefixSelector')
    CssAttributeSubstringSelector = _lazy_import(globals(), 'CssAttributeSubstringSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributesubstringselector', 'CssAttributeSubstringSelector')
    CssAttributeSuffixSelector = _lazy_import(globals(), 'CssAttributeSuffixSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributesuffixselector', 'CssAttributeSuffixSelector')
    CssAttributeValueSelector = _lazy_import(globals(), 'CssAttributeValueSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributevalueselector', 'CssAttributeValueSelector')
    CssAttributeWordSelector = _lazy_import(globals(), 'CssAttributeWordSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssattributewordselector', 'CssAttributeWordSelector')
    CssClassSelector = _lazy_import(globals(), 'CssClassSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssclassselector', 'CssClassSelector')
    CssEmptySelector = _lazy_import(globals(), 'CssEmptySelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssemptyselector', 'CssEmptySelector')
    CssHoverSelector = _lazy_import(globals(), 'CssHoverSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csshoverselector', 'CssHoverSelector')
    CssIdSelector = _lazy_import(globals(), 'CssIdSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssidselector', 'CssIdSelector')
    CssIndexArgument = _lazy_import(globals(), 'CssIndexArgument', 'aspose.words_foss.rw.html.css.rules.cssindexargument', 'CssIndexArgument')
    CssLangArgumentParser = _lazy_import(globals(), 'CssLangArgumentParser', 'aspose.words_foss.rw.html.css.rules.csslangargumentparser', 'CssLangArgumentParser')
    CssLangSelector = _lazy_import(globals(), 'CssLangSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csslangselector', 'CssLangSelector')
    CssLinkSelector = _lazy_import(globals(), 'CssLinkSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csslinkselector', 'CssLinkSelector')
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')
    CssNotSelector = _lazy_import(globals(), 'CssNotSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssnotselector', 'CssNotSelector')
    CssNthChildSelector = _lazy_import(globals(), 'CssNthChildSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssnthchildselector', 'CssNthChildSelector')
    CssNthLastChildSelector = _lazy_import(globals(), 'CssNthLastChildSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssnthlastchildselector', 'CssNthLastChildSelector')
    CssNthLastOfTypeSelector = _lazy_import(globals(), 'CssNthLastOfTypeSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssnthlastoftypeselector', 'CssNthLastOfTypeSelector')
    CssNthOfTypeSelector = _lazy_import(globals(), 'CssNthOfTypeSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssnthoftypeselector', 'CssNthOfTypeSelector')
    CssOnlyChildSelector = _lazy_import(globals(), 'CssOnlyChildSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssonlychildselector', 'CssOnlyChildSelector')
    CssOnlyOfTypeSelector = _lazy_import(globals(), 'CssOnlyOfTypeSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssonlyoftypeselector', 'CssOnlyOfTypeSelector')
    CssPseudoElementSelector = _lazy_import(globals(), 'CssPseudoElementSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csspseudoelementselector', 'CssPseudoElementSelector')
    CssRootSelector = _lazy_import(globals(), 'CssRootSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssrootselector', 'CssRootSelector')
    CssToken = _lazy_import(globals(), 'CssToken', 'aspose.words_foss.rw.html.css.parser.csstoken', 'CssToken')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')
    CssTypeSelector = _lazy_import(globals(), 'CssTypeSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csstypeselector', 'CssTypeSelector')
    CssUniversalSelector = _lazy_import(globals(), 'CssUniversalSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssuniversalselector', 'CssUniversalSelector')
    CssVisitedSelector = _lazy_import(globals(), 'CssVisitedSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssvisitedselector', 'CssVisitedSelector')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')


class CssSelectorParser(CssSelectorParser_partial_part_1):
    def __init__(self, tokens: list[CssToken], declaredCssNamespaces: CssNamespacePrefixes) -> None:

        self.__tokens: list[CssToken] = tokens
        self.__token_index: int = 0
        self.__current_token: CssToken = None
        self.__next_token: CssToken = None
        self.__declared_css_namespaces: CssNamespacePrefixes = declaredCssNamespaces

    def advance(self) -> None:
        if self.__token_index < len(self.__tokens):
            self.__token_index += 1
            self.__current_token = self.__next_token
            next_token_index = self.__token_index + 1
            self.__next_token = (
                self.__tokens[next_token_index]
                if next_token_index < len(self.__tokens)
                else CssToken.Eof
            )
        else:
            pass

    @staticmethod
    def create_pseudo_class_with_arguments(name: str, argumentTokens: list[CssToken]) -> CssSimpleSelector:
        lowered = stringutil.ascii_lower_case(name)
        if lowered == "lang":
            language = CssLangArgumentParser.parse(argumentTokens)
            return CssLangSelector(language) if language is not None else None
        if lowered == "nth-child":
            argument = cssindexargumentparser.parse(argumentTokens)
            return CssNthChildSelector(argument) if argument is not None else None
        if lowered == "nth-last-child":
            argument = cssindexargumentparser.parse(argumentTokens)
            return CssNthLastChildSelector(argument) if argument is not None else None
        if lowered == "nth-of-type":
            argument = cssindexargumentparser.parse(argumentTokens)
            return CssNthOfTypeSelector(argument) if argument is not None else None
        if lowered == "nth-last-of-type":
            argument = cssindexargumentparser.parse(argumentTokens)
            return CssNthLastOfTypeSelector(argument) if argument is not None else None
        # If a pseudo-class is unsupported, the selector must be considered invalid.
        return None

    def current_token_starts_a_class(self) -> bool:
        # '.' delimeter followed by an identifier: ".class"
        return self.__current_token.is_delim('.') and (self.__next_token.type_ == CssTokenType.Ident)

    def parse_attribute_filter(self, attributeNamespace: CssNamespace, attributeLocalName: str) -> CssSimpleSelector:
        # Remember the equality operator char to choose the right selector type later.
        if self.__current_token.type_ == CssTokenType.Delim:
            operator_char = self.__current_token.value
            if operator_char in ("^", "$", "*", "~", "|"):
                self.advance()  # Prefix of complex match symbols like "^=" or "$=".
                if not self.__current_token.is_delim('='):
                    # Parsing error. Unexpected token.
                    return None
            self.advance()  # '='
        elif self.__current_token.type_ == CssTokenType.SquareBracketRight:
            # No filter, just an attribute name.
            return CssAttributeNameSelector(attributeNamespace, attributeLocalName)
        else:
            # Parsing error. Unexpected token.
            return None

        self.skip_whitespace()

        value = self.parse_attribute_filter_value()
        if value is None:
            # Parsing error. Unexpected token type.
            return None

        self.skip_whitespace()

        # Create a selector of required type.
        if operator_char == "^":
            return CssAttributePrefixSelector(attributeNamespace, attributeLocalName, value)
        if operator_char == "$":
            return CssAttributeSuffixSelector(attributeNamespace, attributeLocalName, value)
        if operator_char == "*":
            return CssAttributeSubstringSelector(attributeNamespace, attributeLocalName, value)
        if operator_char == "=":
            return CssAttributeValueSelector(attributeNamespace, attributeLocalName, value)
        if operator_char == "~":
            return CssAttributeWordSelector(attributeNamespace, attributeLocalName, value)
        if operator_char == "|":
            return CssAttributeDashPrefixSelector(attributeNamespace, attributeLocalName, value)
        # Parsing error. Unexpected token.
        return None

    def parse_attribute_filter_value(self) -> str:
        current_token = self.__current_token
        if current_token.type_ == CssTokenType.Ident or current_token.type_ == CssTokenType.String:
            self.advance()
            return current_token.text
        # Parsing error. Unexpected token.
        return None

    def parse_attribute_selector(self) -> CssSimpleSelector:
        # Read a left square bracket character.
        if self.read_token_and_advance(CssTokenType.SquareBracketLeft) is None:
            # Error. Unexpected token.
            return None

        self.skip_whitespace()

        # Read a namespace.
        # By default, attributes have no namespace. A default namespace, when declared in CSS, applies only
        # to type selectors.
        parsed_namespace = self.parse_namespace(CssNamespace.Empty)
        if parsed_namespace is None:
            # Error. Cannot parse the namespace.
            return None

        # Read an attribute name.
        attribute_name_token = self.read_token_and_advance(CssTokenType.Ident)
        if attribute_name_token is None:
            # Error. Unexpected token.
            return None

        self.skip_whitespace()

        # Attribute names are case-insensitive in HTML. The HTML parser converts them to lowercase,
        # and the CSS parser should do the same.
        attribute_name = stringutil.ascii_lower_case(attribute_name_token.text)

        result = self.parse_attribute_filter(parsed_namespace, attribute_name)

        # Read a right square bracket character.
        if self.read_token_and_advance(CssTokenType.SquareBracketRight) is None:
            # Error. Unexpected token.
            return None

        return result

    def parse_class_selector(self) -> CssClassSelector:
        self.advance()  # Dot character.
        class_name_token = self.read_token_and_advance(CssTokenType.Ident)
        if class_name_token is None:
            # Error. Unexpected token.
            return None
        return CssClassSelector(class_name_token.text)

    def parse_compound_selector_part(self) -> CssSimpleSelector:
        if self.current_token_starts_a_class():
            return self.parse_class_selector()

        token_type = self.__current_token.type_
        if token_type == CssTokenType.Hash:
            return self.parse_id_selector()
        if token_type == CssTokenType.SquareBracketLeft:
            return self.parse_attribute_selector()
        if token_type == CssTokenType.Colon:
            return self.parse_pseudo_selector()
        # Parsing error. Unexpected token.
        return None

    def parse_compound_selector_parts(self) -> list[CssSimpleSelector]:
        # Collect compound selector parts.
        selector_parts: list[CssSimpleSelector] = []
        while (not self.__current_token.is_delim('+')
               and not self.__current_token.is_delim('>')
               and not self.__current_token.is_delim('~')
               and not self.__current_token.is_whitespace()
               and not self.__current_token.is_eof()):
            if (self.current_token_starts_a_class()
                    or (self.__current_token.type_ == CssTokenType.Hash)
                    or (self.__current_token.type_ == CssTokenType.SquareBracketLeft)
                    or (self.__current_token.type_ == CssTokenType.Colon)):
                part = self.parse_compound_selector_part()
                if part is None:
                    # Error. Cannot parse a part of a compound selector.
                    return None
                selector_parts.append(part)
            else:
                # Parsing error. Unexpected token.
                return None
        return selector_parts

    def parse_id_selector(self) -> CssSimpleSelector:
        # Read the identifier.
        id_token = self.read_token_and_advance(CssTokenType.Hash)
        if (id_token is None) or not id_token.is_identifier:
            # Error. Unexpected token or the ID selector doesn't specify a valid identifier.
            return None
        return CssIdSelector(id_token.text)

    def parse_namespace(self, defaultNamespace: CssNamespace) -> CssNamespace:
        if self.__current_token.is_delim('*') or (self.__current_token.type_ == CssTokenType.Ident):
            # Choose between two possible token sequences: "namespace|tag" and just "tag".
            # Have to look ahead one token to disambiguate the input.
            # We need to disambiguate between the scenarios where a dash character is a namespace delimeter
            # like in "[ns|tag='abc']" and where it is a part of the "dash-match" operator ("|="), like in "[tag|='abc']".
            next_token_is_namespace_delimeter = (
                self.__next_token.is_delim('|') and not self.token_after_next_is_delim('=')
            )
            if next_token_is_namespace_delimeter:
                # namespace|tag
                if self.__current_token.type_ == CssTokenType.Ident:
                    prefix = self.__current_token.text
                    declared_namespace = self.__declared_css_namespaces.get_namespace(prefix)
                    if declared_namespace is None:
                        # Parsing error. The referenced namespace is not declared.
                        return None
                    result = declared_namespace
                else:
                    # The current token is an asterisk.
                    result = CssNamespace.Any
                self.advance()  # namespace token
                self.advance()  # '|'
                return result
            else:
                # Just tag.
                return defaultNamespace
        elif self.__current_token.is_delim('|'):
            self.advance()  # '|'
            return CssNamespace.Empty
        else:
            # Parsing error. Unexpected token.
            return None

    def parse_not_selector(self) -> CssNotSelector:
        if self.read_token_and_advance(CssTokenType.Function) is None:
            # Error. Unexpected token.
            return None
        self.skip_whitespace()
        argument = self.parse_not_selector_argument()
        if argument is None:
            # Error. Cannot parse the argument.
            return None
        if isinstance(argument, CssPseudoElementSelector):
            # A pseudo-element cannot be an argument of the :not pseudo-class.
            return None
        if isinstance(argument, CssNotSelector):
            # :not pseudo-classes cannot be nested.
            return None
        self.skip_whitespace()
        if self.read_token_and_advance(CssTokenType.RoundBracketRight) is None:
            # Error. Unexpected token.
            return None
        return CssNotSelector(argument)

    def parse_not_selector_argument(self) -> CssSimpleSelector:
        if self.current_token_starts_a_class():
            return self.parse_class_selector()

        if self.__current_token.is_delim('*') or self.__current_token.is_delim('|'):
            return self.parse_type_or_universal_selector()

        token_type = self.__current_token.type_
        if token_type == CssTokenType.Ident:
            return self.parse_type_or_universal_selector()
        if token_type == CssTokenType.Hash:
            return self.parse_id_selector()
        if token_type == CssTokenType.SquareBracketLeft:
            return self.parse_attribute_selector()
        if token_type == CssTokenType.Colon:
            return self.parse_pseudo_selector()
        # Parsing error. Unexpected token.
        return None

    def parse_pseudo_class_with_arguments(self) -> CssSimpleSelector:
        function_token = self.read_token_and_advance(CssTokenType.Function)
        if function_token is None:
            # Error. Unexpected token.
            return None

        self.skip_whitespace()

        # Read tokens of the pseudo-class argument.
        argument_tokens: list[CssToken] = []
        whitespace_is_expected = False
        while (self.__current_token.type_ != CssTokenType.RoundBracketRight) and not self.__current_token.is_eof():
            if self.__current_token.is_whitespace():
                if whitespace_is_expected:
                    # Argument tokens can be delimeted by whitespace. The CSS parser combines adjacent whitespace
                    # characters into one whitespace token, so adjacent whitespace tokens are not expected.
                    argument_tokens.append(self.__current_token)
                    self.advance()
                    whitespace_is_expected = False
                else:
                    # Parsing error. Unexpected token.
                    return None
            else:
                argument_tokens.append(self.__current_token)
                self.advance()
                whitespace_is_expected = True
        if self.read_token_and_advance(CssTokenType.RoundBracketRight) is None:
            # Error. Unexpected token.
            return None

        return self.create_pseudo_class_with_arguments(function_token.text, argument_tokens)

    def parse_pseudo_class_without_arguments(self) -> CssSimpleSelector:
        name_token = self.read_token_and_advance(CssTokenType.Ident)
        if name_token is None:
            # Error. Unexpected token.
            return None
        name = stringutil.ascii_lower_case(name_token.text)
        if name == "root":
            return CssRootSelector()
        if name == "empty":
            return CssEmptySelector()
        if name == "first-child":
            # :first-child is same as :nth-child(1)
            return CssNthChildSelector(CssIndexArgument(0, 1))
        if name == "last-child":
            # :last-child is same as :nth-last-child(1)
            return CssNthLastChildSelector(CssIndexArgument(0, 1))
        if name == "first-of-type":
            # :first-of-type is same as :nth-of-type(1)
            return CssNthOfTypeSelector(CssIndexArgument(0, 1))
        if name == "last-of-type":
            # :last-of-type is same as :nth-last-of-type(1)
            return CssNthLastOfTypeSelector(CssIndexArgument(0, 1))
        if name == "only-child":
            return CssOnlyChildSelector()
        if name == "only-of-type":
            return CssOnlyOfTypeSelector()
        if name == "link":
            return CssLinkSelector()
        if name == "visited":
            return CssVisitedSelector()
        if name == "active":
            return CssActiveSelector()
        if name == "hover":
            return CssHoverSelector()
        # If a pseudo-class is unsupported, the selector must be considered invalid.
        return None

    def parse_pseudo_element(self) -> CssSimpleSelector:
        name_token = self.read_token_and_advance(CssTokenType.Ident)
        if name_token is None:
            # Error. Unexpected token.
            return None
        name = name_token.text
        lowered = stringutil.ascii_lower_case(name)
        if lowered == "before":
            part = HtmlElementPart.Before
        elif lowered == "after":
            part = HtmlElementPart.After
        elif lowered == "first-letter":
            part = HtmlElementPart.FirstLetter
        elif lowered == "first-line":
            part = HtmlElementPart.FirstLine
        else:
            # If a pseudo-element is unsupported, the selector must be considered invalid.
            return None
        # WORDSJAVA-2911 use lower case for the name.
        return CssPseudoElementSelector(part, stringutil.ascii_lower_case(name))

    def parse_pseudo_selector(self) -> CssSimpleSelector:
        if self.read_token_and_advance(CssTokenType.Colon) is None:
            # Error. Unexpected token.
            return None

        token_type = self.__current_token.type_
        if token_type == CssTokenType.Colon:
            self.advance()
            return self.parse_pseudo_element()
        if token_type == CssTokenType.Ident:
            lowered = stringutil.ascii_lower_case(self.__current_token.text)
            if lowered in ("before", "after", "first-line", "first-letter"):
                # For historical reasons, these pseudo-elements can be written either with one or with two
                # leading colons.
                return self.parse_pseudo_element()
            return self.parse_pseudo_class_without_arguments()
        if token_type == CssTokenType.Function:
            if stringutil.ascii_lower_case(self.__current_token.text) == "not":
                return self.parse_not_selector()
            return self.parse_pseudo_class_with_arguments()
        # Parsing error. Unexpected token.
        return None

    def parse_simple_selector(self) -> CssSimpleSelector:
        if ((self.__current_token.type_ == CssTokenType.Ident)
                or self.__current_token.is_delim('*')
                or self.__current_token.is_delim('|')):
            return self.parse_type_or_universal_selector()
        return self.parse_compound_selector_part()

    def parse_type_or_universal_selector(self) -> CssSimpleSelector:
        parsed_namespace = self.parse_namespace(self.__declared_css_namespaces.default_namespace_for_elements)
        if parsed_namespace is None:
            # Error. Cannot parse the namespace.
            return None

        if self.__current_token.is_delim('*'):
            self.advance()
            return CssUniversalSelector(parsed_namespace)

        if self.__current_token.type_ == CssTokenType.Ident:
            element_name_token = self.__current_token
            self.advance()

            # Element names are case-insensitive in HTML. The HTML parser converts them to lowercase.
            # The CSS parser should do the same.
            element_name = stringutil.ascii_lower_case(element_name_token.text)

            return CssTypeSelector(parsed_namespace, element_name)
        else:
            # Parsing error. Unexpected token.
            return None

    def read_token_and_advance(self, tokenType: CssTokenType) -> CssToken:
        result = self.__current_token
        if result.type_ != tokenType:
            return None
        self.advance()
        return result

    def skip_whitespace(self) -> None:
        if self.__current_token.is_whitespace():
            self.advance()

    def token_after_next_is_delim(self, delimChar: str) -> bool:
        next_token_index = self.__token_index + 2
        if next_token_index >= len(self.__tokens):
            return False
        next_token = self.__tokens[next_token_index]
        return next_token.is_delim(delimChar)