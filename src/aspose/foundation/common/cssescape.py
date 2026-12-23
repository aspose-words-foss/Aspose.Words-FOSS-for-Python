from aspose.foundation.common import formatterpal
from aspose.foundation.base import stringutil
from dotnet.encoding import StringBuilder


def escape_double_quoted_string(value: str) -> str:
    return escape_string(value, '"')


def escape_identifier(identifier: str) -> str:
    # Simple special cases.
    if not stringutil.has_chars(identifier):
        return identifier
    if identifier == "-":
        return "\\-"

    # Lazy initialization. Won't perform escaping unless we find a character that must be escaped.
    escaped_identifier = None

    # An optional single dash character is allowed at the start of an identifier. We skip the dash character so that
    # further processing will be the same: the character next to the dash is then considered the first character
    # of the identifier.
    i = 0
    if identifier[i] == '-':
        i += 1

    # Process all characters one-by-one: copy valid characters and replace invalid ones with escape sequences.
    # The index counts code points, so identifier[:i] is the text already passed over.
    is_first_character = True
    after_escaped_code_point = False
    while i < len(identifier):
        c = identifier[i]
        is_hex_digit = stringutil.is_hex_digit(c)

        # Decide if the current character is valid.
        is_valid_character = (
            c >= '\u0080'
            or stringutil.is_letter(ord(c))
            or c == '_'
            or (not is_first_character and (stringutil.is_digit(ord(c)) or c == '-'))
        )
        is_first_character = False

        # If the current character is invalid, start building an escape sequence.
        if not is_valid_character:
            # Lazy initialization. We found the first invalid character and it is the point where we actually
            # start building an escaped version of the identifier.
            if escaped_identifier is None:
                escaped_identifier = StringBuilder()
                # We may have skipped some valid characters and now we need to copy them to the result.
                escaped_identifier.append(identifier[:i])
            escaped_identifier.append('\\')
            after_escaped_code_point = False

        # If we haven't started building an escaped version of the identifier yet, then all characters from the start
        # and up to the current character inclusive are valid and we should skip the current character too. Otherwise,
        # we need to append the current character to the escaped version of the identifier.
        if escaped_identifier is not None:
            # Invalid characters that are hexadecimal digits are appended as code points.
            if (not is_valid_character) and is_hex_digit:
                # Characters outside the ASCII range (with codes bigger than U+0080) are always allowed unescaped
                # so 2 hexadecimal digits are enough for character codes.
                escaped_identifier.append(formatterpal.int_to_str_x_2(ord(c)))
            # Other characters are appended as is. Note that if the current character is invalid, we have written
            # a backslash that will actually escape the character.
            else:
                # If the current character is a hexadecimal digit and the character just before it is also
                # a hexadecimal digit that belongs to an escaped code point, we must insert a whitespace delimeter
                # so that the current character will not be concatenated with the preceding code point during parsing.
                if after_escaped_code_point and is_hex_digit:
                    escaped_identifier.append(' ')

                escaped_identifier.append(c)

        after_escaped_code_point = (not is_valid_character) and is_hex_digit
        i += 1

    # If we didn't meet any invalid character, then the whole identifier is valid in CSS and it can be used as is.
    # Otherwise, return the escaped version of the identifier.
    return identifier if escaped_identifier is None else escaped_identifier.to_string()


def escape_single_quoted_string(value: str) -> str:
    return escape_string(value, "'")


def escape_string(value: str, quoteChar: str) -> str:

    result = None
    i = 0

    while i < len(value):
        c = value[i]

        is_invalid_char = (c == '\\') or (c == quoteChar)
        is_new_line_char = (c == '\n') or (c == '\r') or (c == '\f')
        if is_invalid_char or is_new_line_char:
            if result is None:
                # value[:i] is the text passed over so far (the index counts code points).
                result = StringBuilder()
                result.append(value[:i])

            result.append('\\')

        if result is not None:
            if is_new_line_char:
                # The line break characters must be replaced with their hexadecimal representations. That is,
                # '\n' should be exported as '\A' and '\r' as '\D'.
                result.append(formatterpal.int_to_str_x(ord(c)))

                # If the line break character is followed by a character that is a valid hex digit (0-9, A-F, a-f),
                # an additional space character must be inserted after the escaped line break: "\nA" -> "\A A".
                # This extra space character will be ignored during parsing.
                next_char = value[i + 1] if (len(value) - 1) > i else '\0'
                if stringutil.is_hex_digit(next_char) or (next_char == ' '):
                    result.append(' ')
            else:
                result.append(c)

        i += 1

    return value if result is None else result.to_string()


def is_valid_identifier(identifier: str) -> bool:
    return identifier == escape_identifier(identifier)