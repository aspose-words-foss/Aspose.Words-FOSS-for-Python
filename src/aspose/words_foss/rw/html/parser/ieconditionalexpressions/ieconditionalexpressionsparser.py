from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from dotnet.encoding import StringReader
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.and_ import And
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.boolconstant import BoolConstant
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparison import Comparison
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation import ComparisonOperation
    from aspose.words_foss.rw.html.parser.conditionalexpression import ConditionalExpression
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.not_ import Not
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.or_ import Or
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.token import Token
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.tokentype import TokenType
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.versionvector import VersionVector
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    StringReader = _lazy_import(globals(), 'StringReader', 'dotnet.encoding', 'StringReader')
    And = _lazy_import(globals(), 'And', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.and_', 'And')
    BoolConstant = _lazy_import(globals(), 'BoolConstant', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.boolconstant', 'BoolConstant')
    Comparison = _lazy_import(globals(), 'Comparison', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparison', 'Comparison')
    ComparisonOperation = _lazy_import(globals(), 'ComparisonOperation', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation', 'ComparisonOperation')
    Not = _lazy_import(globals(), 'Not', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.not_', 'Not')
    Or = _lazy_import(globals(), 'Or', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.or_', 'Or')
    Token = _lazy_import(globals(), 'Token', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.token', 'Token')
    TokenType = _lazy_import(globals(), 'TokenType', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.tokentype', 'TokenType')
    VersionVector = _lazy_import(globals(), 'VersionVector', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.versionvector', 'VersionVector')


class IEConditionalExpressionsParser:
    def __init__(self) -> None:
        self.__reader: StringReader = None
        self.__current_token: Token = None

    def advance(self) -> None:
        self.__current_token = self.parse_next_token()

    @staticmethod
    def ascii_lower_case(c: str) -> str:
        diff = ord("a") - ord("A")
        if ("A" <= c) and (c <= "Z"):
            return chr(ord(c) + diff)
        return c

    def parse(self, text: str) -> ConditionalExpression:

        expression = None
        with StringReader(text) as reader:
            self.__reader = reader
            self.advance()
            expression = self.parse_disjunction()

            # It is a top-level expression and it must end with an end-of-text token.
            if self.__current_token.token_type != TokenType.EndOfText:
                # Error. Unexpected token.
                expression = None
        self.__reader = None

        return expression

    def parse_comparison(self) -> ConditionalExpression:

        if (self.__current_token.text == "true") or (self.__current_token.text == "false"):
            value = self.__current_token.text == "true"
            self.advance()
            self.skip_whitespace()
            return BoolConstant(value)

        # Parse operation. An operation keyword is optional.
        text = self.__current_token.text
        if text == "gt":
            operation = ComparisonOperation.Greater
        elif text == "gte":
            operation = ComparisonOperation.GreaterOrEqual
        elif text == "lt":
            operation = ComparisonOperation.Less
        elif text == "lte":
            operation = ComparisonOperation.LessOrEqual
        else:
            operation = ComparisonOperation.Equal

        # Equality comparison operation has no dedicated keyword.
        if operation != ComparisonOperation.Equal:
            self.advance()
            self.skip_whitespace()

        # Parse feature. A feature is mandatory.
        if self.__current_token.token_type != TokenType.Identifier:
            # Error. Unexpected token.
            return None
        feature = self.__current_token.text
        self.advance()

        # Parse version. A version is optional for equality comparison but it is mandatory for other operations.
        self.skip_whitespace()
        if self.__current_token.token_type == TokenType.Version:
            version = VersionVector.parse(self.__current_token.text)
            self.advance()
        else:
            if operation != ComparisonOperation.Equal:
                # Error. Unexpected token. Version is mandatory if an operation token is present.
                return None
            version = None

        self.skip_whitespace()

        return Comparison(operation, feature, version)

    def parse_conjunction(self) -> ConditionalExpression:
        # First part of an expression.
        expression = self.parse_part()
        if expression is None:
            # Error. Cannot parse the first part.
            return None

        # An optional sequence of additional parts separated by 'and' operators.
        while self.__current_token.token_type == TokenType.And:
            self.advance()
            right_part = self.parse_part()
            if right_part is None:
                # Error. Cannot parse one of additional parts.
                return None
            expression = And(expression, right_part)

        # An expression can be one of the following:
        #  - a top-level expression, which ends with an end-of-text token;
        #  - a subexpression, which ends with a closing parenthesis;
        #  - a conjunction inside a disjunction sequence, which ends with an 'or' operator.
        if (
            (self.__current_token.token_type != TokenType.EndOfText)
            and (self.__current_token.token_type != TokenType.CloseParenthesis)
            and (self.__current_token.token_type != TokenType.Or)
        ):
            # Error. Unexpected token.
            return None

        return expression

    def parse_disjunction(self) -> ConditionalExpression:
        # First part of an expression.
        expression = self.parse_conjunction()
        if expression is None:
            # Error. Cannot parse the left part.
            return None

        # An optional sequence of additional parts separated by 'or' operators.
        while self.__current_token.token_type == TokenType.Or:
            self.advance()
            right_part = self.parse_conjunction()
            if right_part is None:
                # Error. Cannot parse the right part.
                return None
            expression = Or(expression, right_part)

        # This must be either top-level expression (which ends with an end-of-text token) or a subexpression
        # (which ends with a closing parenthesis).
        if (self.__current_token.token_type != TokenType.EndOfText) and (
            self.__current_token.token_type != TokenType.CloseParenthesis
        ):
            # Error. Unexpected token.
            return None

        return expression

    def parse_negation(self) -> ConditionalExpression:
        self.advance()
        self.skip_whitespace()
        token_type = self.__current_token.token_type
        if token_type == TokenType.OpenParenthesis:
            negated_expression = self.parse_subexpression()
        elif token_type == TokenType.Identifier:
            negated_expression = self.parse_comparison()
        else:
            # Error. Unexpected token.
            negated_expression = None
        if negated_expression is None:
            # Error. Cannot parse the negated expression.
            return None
        return Not(negated_expression)

    def parse_next_token(self) -> Token:
        character = self.__reader.read()
        if character == -1:
            return Token(TokenType.EndOfText, "")
        if character == ord("("):
            return Token(TokenType.OpenParenthesis, "(")
        if character == ord(")"):
            return Token(TokenType.CloseParenthesis, ")")
        if character == ord("!"):
            return Token(TokenType.Not, "!")
        if character == ord("&"):
            return Token(TokenType.And, "&")
        if character == ord("|"):
            return Token(TokenType.Or, "|")
        if stringutil.is_white_space(character):
            return Token(TokenType.Whitespace, self.read_whitespace(chr(character)))
        if stringutil.is_letter(character):
            return Token(TokenType.Identifier, self.read_identifier(chr(character)))
        if stringutil.is_digit(character):
            return Token(TokenType.Version, self.read_version(chr(character)))
        return Token(TokenType.Error, "")

    def parse_part(self) -> ConditionalExpression:
        self.skip_whitespace()

        token_type = self.__current_token.token_type
        if token_type == TokenType.OpenParenthesis:
            return self.parse_subexpression()
        if token_type == TokenType.Not:
            return self.parse_negation()
        if token_type == TokenType.Identifier:
            return self.parse_comparison()
        # Error. Unexpected token.
        return None

    def parse_subexpression(self) -> ConditionalExpression:

        self.advance()
        part = self.parse_disjunction()
        if (part is None) or (self.__current_token.token_type != TokenType.CloseParenthesis):
            # Error. Cannot parse the part or found an unmatched open parenthesis.
            return None
        self.advance()
        self.skip_whitespace()

        return part

    def read_identifier(self, firstCharacter: str) -> str:
        result = StringBuilder()
        result.append(self.ascii_lower_case(firstCharacter))
        while True:
            character = self.__reader.peek()
            if not stringutil.is_letter_or_digit(character):
                break
            result.append(self.ascii_lower_case(chr(character)))
            self.__reader.read()
        return result.to_string()

    def read_version(self, firstCharacter: str) -> str:
        result = StringBuilder()
        result.append(firstCharacter)
        while True:
            character = self.__reader.peek()
            if (not stringutil.is_letter_or_digit(character)) and (character != ord(".")):
                break
            result.append(chr(character))
            self.__reader.read()
        return result.to_string()

    def read_whitespace(self, firstCharacter: str) -> str:
        result = StringBuilder()
        result.append(firstCharacter)
        while True:
            character = self.__reader.peek()
            if not stringutil.is_white_space(character):
                break
            result.append(chr(character))
            self.__reader.read()
        return result.to_string()

    def skip_whitespace(self) -> None:
        if self.__current_token.token_type == TokenType.Whitespace:
            self.advance()
