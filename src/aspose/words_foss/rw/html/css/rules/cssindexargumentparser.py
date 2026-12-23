from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
    from aspose.words_foss.rw.html.css.rules.cssindexargument import CssIndexArgument
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')
    CssIndexArgument = _lazy_import(globals(), 'CssIndexArgument', 'aspose.words_foss.rw.html.css.rules.cssindexargument', 'CssIndexArgument')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


def parse(tokens: list[CssToken]) -> CssIndexArgument:
    if tokens is None or len(tokens) == 0:
        # Parsing error. The list of argument tokens is empty.
        return None

    argument_text = StringBuilder()

    # Rebuild the text of the argument.
    # Check that the argument consists of valid tokens.
    # Replace whitespace characters with the space (U+0020) character.
    for token in tokens:
        if token.is_delim('+') or token.is_delim('-'):
            delim_char = token.value
            argument_text.append(delim_char)
            continue
        token_type = token.type_
        if token_type == CssTokenType.Ident:
            argument_text.append(token.text)
        elif token_type == CssTokenType.Dimension or token_type == CssTokenType.Number:
            # Number token; a dimension token also carries a unit.
            if not token.is_integer:
                # Parsing error. All numbers must be integers. No floating-point or scientific numbers allowed.
                return None

            if token.is_signed and token.value > 0:
                argument_text.append('+')
            argument_text.append(formatterpal.double_to_str(token.value))

            if token_type == CssTokenType.Dimension:
                argument_text.append(token.unit)
        elif token_type == CssTokenType.Whitespace:
            argument_text.append(' ')
        else:
            # Parsing error. Unexpected token.
            return None

    # Trim leading whitespace.
    leading_space_count = 0
    for i in range(argument_text.length):
        if argument_text[i] != ' ':
            break
        leading_space_count += 1
    if leading_space_count > 0:
        argument_text.remove(0, leading_space_count)

    # Trim trailing whitespace.
    trailing_space_count = 0
    for i in range(argument_text.length - 1, -1, -1):
        if argument_text[i] != ' ':
            break
        trailing_space_count += 1
    if trailing_space_count > 0:
        argument_text.remove(argument_text.length - trailing_space_count, trailing_space_count)

    # Convert the argument text to lowercase. Arguments are case-insensitive.
    trimmed_argument_text = stringutil.ascii_lower_case(argument_text.to_string())

    if len(trimmed_argument_text) == 0:
        # Parsing error. Argument is empty (or contains only whitespace characters).
        return None

    # Check if the argument is any of the aliases.
    if trimmed_argument_text == "even":
        # 'even' is the same as '2n'.
        return CssIndexArgument(2, 0)
    if trimmed_argument_text == "odd":
        # 'odd' is the same as '2n+1'.
        return CssIndexArgument(2, 1)

    index_of_n = trimmed_argument_text.find('n')
    if index_of_n >= 0:
        # The argument is a number in the form 'an+b'. Parse the 'a' and 'b' values.
        step_string = trimmed_argument_text[:index_of_n]
        offset_string = trimmed_argument_text[index_of_n + 1:]

        step = parse_int(step_string, False, True) if len(step_string) > 0 else 1
        if step == -2147483648:
            # Error. Cannot parse step value.
            return None

        offset = parse_int(offset_string, True, False) if len(offset_string) > 0 else 0
        if offset == -2147483648:
            # Error. Cannot parse offset value.
            return None

        return CssIndexArgument(step, offset)
    else:
        # The argument is a number with optional sign.
        offset = parse_int(trimmed_argument_text, False, False)
        if offset == -2147483648:
            # Error. Cannot parse offset value.
            return None
        return CssIndexArgument(0, offset)


def parse_int(s: str, allowWhitespaceAroundSign: bool, allowOnlySign: bool) -> int:

    # Character index at which the number value starts. Will be calculated as leading whitespace and sign characters
    # are parsed.
    number_offset = 0

    # Skip whitespace characters before the sign character, if whitespace characters are allowed around the sign
    # character.
    if allowWhitespaceAroundSign:
        # When the argument's text was rebuilt, all whitespace characters were replaced with spaces, so only spaces
        # are skipped here.
        while number_offset < len(s) and s[number_offset] == ' ':
            number_offset += 1

    if number_offset >= len(s):
        # Parsing error. Integer value is empty (or contains only whitespace characters).
        return -2147483648

    # Parse the sign character if any exists.
    sign = 1
    if s[number_offset] == '+':
        number_offset += 1
    elif s[number_offset] == '-':
        sign = -1
        number_offset += 1

    # Skip whitespace characters after the sign character, if whitespace characters are allowed around the sign
    # character.
    if allowWhitespaceAroundSign:
        # When the argument's text was rebuilt, all whitespace characters were replaced with spaces, so only spaces
        # are skipped here.
        while number_offset < len(s) and s[number_offset] == ' ':
            number_offset += 1

    if number_offset >= len(s):
        if allowOnlySign:
            # The number consists only of a sign character. For example, if the argument text is '-n',
            # the step value consists only of a minus sign, and the step is equal to -1 (minus one).
            return sign
        # Parsing error. Integer value consists only of a sign character.
        return -2147483648

    # Extract the integer part from the string.
    number = s[number_offset:]

    # The integer parsing routine accepts not only digits but also whitespace and sign characters,
    # so we perform an additional check to ensure that the string contains nothing but digits
    # before trying to parse it.
    if stringutil.is_decimal(number):
        value = formatterpal.try_parse_int(number)
        if value >= 0:
            return sign * value

    # Parsing error. Integer value contains characters other than digits.
    return -2147483648