from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

BaseTargetDocumentProperty: str = "Base Target"


def contains_anything_but_whitespaces(text: str, newlinesAreWhitespaces: bool) -> bool:
    for c in text:
        char_is_whitespace = newlinesAreWhitespaces if c == "\u000A" else is_whitespace(c)
        if not char_is_whitespace:
            return True
    return False


def get_list_level_number_string(listLevelNumber: int) -> str:
    return "%" + formatterpal.int_to_str(listLevelNumber)


def is_control_character(c: str) -> bool:
    return ("\u0001" <= c <= "\u001F") and c != "\u0009" and c != "\u000A"


def is_heading_element(elementName: str) -> bool:
    return elementName in ("h1", "h2", "h3", "h4", "h5", "h6")


def is_paragraph_break_ends_paragraph(
    paragraph: Paragraph,
    expandedParaPr: ParaPr,
    nextParagraph: Paragraph,
    expandedNextParaPr: ParaPr,
) -> bool:
    if paragraph is None or nextParagraph is None:
        return True

    # 1. Currently we export documents as if Show/Hidden is turned off in MS Word editor.
    #    FontAttr.SpecialHidden makes difference only when Show/Hidden is turned on, so we can ignore it here for now.
    # 2. FontAttr.Hidden doesn't have effect when paragraph is in frame.
    return (
        (not paragraph.paragraph_break_font.hidden)
        or is_paragraph_has_representable_frame(paragraph, expandedParaPr)
        or is_paragraph_has_representable_frame(nextParagraph, expandedNextParaPr)
    )


def is_paragraph_has_only_empty_runs(para: Paragraph) -> bool:
    node = para.first_child
    while node is not None:
        if node.node_type != NodeType.Run:
            return False

        run = node
        if stringutil.has_chars(run.text):
            return False

        if run.run_pr.get_direct_attr(fontattr.Ruby) is not None:
            return False

        node = node.next_sibling

    return True


def is_paragraph_has_only_floating_shapes(para: Paragraph) -> bool:
    has_at_least_one_floating_shape = False
    node = para.first_child
    while node is not None:
        if not isinstance(node, ShapeBase):
            return False

        shape_base = node
        if shape_base.wrap_type != WrapType.None_:
            return False

        has_at_least_one_floating_shape = True
        node = node.next_non_annotation_sibling

    return has_at_least_one_floating_shape


def is_paragraph_has_only_page_or_column_breaks(para: Paragraph) -> bool:
    has_at_least_one_page_or_column_break = False
    node = para.first_child
    while node is not None:
        if not isinstance(node, Inline):
            return False

        text = node.get_text()
        for ch in text:
            if ch != controlchar.PageBreakChar and ch != controlchar.ColumnBreakChar:
                return False

            has_at_least_one_page_or_column_break = True

        node = node.next_non_annotation_sibling

    return has_at_least_one_page_or_column_break


def is_paragraph_has_representable_frame(para: Paragraph, expandedParaPr: ParaPr) -> bool:
    # WORDSNET-17638 Ignore frame if paragraph is in cell.
    # It correctly takes markup nodes like SDT and SmartTag into account.
    if para.is_in_cell:
        return False

    # WORDSNET-8922, 10578 - We should ignore zero-width and zero-height frames if width and height
    # were explicitly specified.
    if (expandedParaPr.has_frame_width and expandedParaPr.frame_width == 0) or (
        expandedParaPr.has_frame_height and expandedParaPr.frame_height == 0
    ):
        return False

    return expandedParaPr.has_frame_attributes


def is_paragraph_or_heading_element(elementName: str) -> bool:
    return (elementName == "p") or is_heading_element(elementName)


def is_whitespace(c: str) -> bool:
    # http://www.w3.org/TR/html5/infrastructure.html#space-character
    return (
        (c == "\u0009")
        or (c == "\u000A")
        or (c == "\u000C")
        or (c == "\u000D")
        or (c == "\u0020")
    )


def parse_frame_height_rule(heightRule: str) -> HeightRule:
    value = heightRule.lower()
    if value == "at-least":
        return HeightRule.AtLeast
    if value == "exactly":
        return HeightRule.Exactly
    return HeightRule.Auto


def parse_frame_horizontal_aligment(aligment: str) -> HorizontalAlignment:
    value = aligment.lower()
    if value == "center":
        return HorizontalAlignment.Center
    if value == "inside":
        return HorizontalAlignment.Inside
    if value == "outside":
        return HorizontalAlignment.Outside
    if value == "right":
        return HorizontalAlignment.Right
    return HorizontalAlignment.Default


def parse_frame_relative_horizontal_position(position: str) -> RelativeHorizontalPosition:
    value = position.lower()
    if value == "page":
        return RelativeHorizontalPosition.Page
    if value == "column":
        return RelativeHorizontalPosition.Column
    return RelativeHorizontalPosition.Margin


def parse_frame_relative_vertical_position(position: str) -> tuple[bool, RelativeVerticalPosition]:
    value = position.lower()
    if value == "page":
        return True, RelativeVerticalPosition.Page
    if value == "paragraph":
        return True, RelativeVerticalPosition.Paragraph
    return False, RelativeVerticalPosition.Margin


def parse_frame_vertical_alignment(aligment: str) -> VerticalAlignment:
    value = aligment.lower()
    if value == "center":
        return VerticalAlignment.Center
    if value == "bottom":
        return VerticalAlignment.Bottom
    if value == "top":
        return VerticalAlignment.Top
    if value == "inside":
        return VerticalAlignment.Inside
    if value == "outside":
        return VerticalAlignment.Outside
    return VerticalAlignment.Default


def parse_frame_wrap_type(wraptype: str) -> WrapType:
    value = wraptype.lower()
    if value == "around":
        return WrapType.Square
    if value == "auto":
        return WrapType.Inline
    if value == "no-wrap-beside":
        return WrapType.TopBottom
    return WrapType.None_


def parse_integer(s: str) -> int:
    if s is None:
        return -2147483648

    # 1. Let input be the string being parsed.
    # 2. Let position be a pointer into input, initially pointing at the start of the string.
    # 3. Let sign have the value "positive".
    i = 0
    sign = 1

    # 4. Skip whitespace.
    while i < len(s) and is_whitespace(s[i]):
        i += 1

    # 5. If position is past the end of input, return an error.
    if i >= len(s):
        return -2147483648

    # 6. If the character indicated by position (the first character) is a "-" (U+002D) character:
    if s[i] == "\u002D":
        # 6.1. Let sign be "negative".
        sign = -1
        # 6.2. Advance position to the next character.
        i += 1
    # 6. Otherwise, if the character indicated by position (the first character) is a "+" (U+002B) character:
    elif s[i] == "\u002B":
        # 6.1. Advance position to the next character. (The "+" is ignored, but it is not conforming.)
        i += 1

    # 6.2. (6.3.) If position is past the end of input, return an error.
    if i >= len(s):
        return -2147483648

    # 7. If the character indicated by position is not one of ASCII digits, then return an error.
    if not stringutil.is_digit(ord(s[i])):
        return -2147483648

    # 8. Collect a sequence of characters in the range ASCII digits, and interpret the resulting sequence
    # as a base-ten integer. Let value be that integer.
    value = 0
    while i < len(s) and stringutil.is_digit(ord(s[i])):
        value *= 10
        digit = ord(s[i]) - ord("0")
        value += digit
        i += 1

        overflow = value > 2147483647
        if overflow:
            return 2147483647 if sign > 0 else -2147483647

    # 9. If sign is "positive", return value, otherwise return the result of subtracting value from zero.
    return value if sign > 0 else -value


def parse_integer_in_range(s: str, min: int, max: int) -> int:
    # Note that ParseInteger correctly works with null and empty strings.
    value = parse_integer(s)
    if value < min:
        # Parsing errors are covered by this branch.
        return min
    if value > max:
        return max
    return value


def parse_non_negative_integer(s: str) -> int:
    if s is None:
        return -2147483648

    value = parse_integer(s)
    return value if value >= 0 else -2147483648


def parse_relative_horizontal_position(position: str) -> tuple[bool, RelativeHorizontalPosition]:
    value = position.lower()
    if value == "margin":
        return True, RelativeHorizontalPosition.Margin
    if value == "page":
        return True, RelativeHorizontalPosition.Page
    if value == "column":
        return True, RelativeHorizontalPosition.Column
    if value == "character":
        return True, RelativeHorizontalPosition.Character
    if value == "leftmargin":
        return True, RelativeHorizontalPosition.LeftMargin
    if value == "rightmargin":
        return True, RelativeHorizontalPosition.RightMargin
    if value == "insidemargin":
        return True, RelativeHorizontalPosition.InsideMargin
    if value == "outsidemargin":
        return True, RelativeHorizontalPosition.OutsideMargin
    return False, RelativeHorizontalPosition.Column


def parse_relative_vertical_position(position: str) -> tuple[bool, RelativeVerticalPosition]:
    value = position.lower()
    if value == "margin":
        return True, RelativeVerticalPosition.Margin
    if value == "page":
        return True, RelativeVerticalPosition.Page
    if value == "paragraph":
        return True, RelativeVerticalPosition.Paragraph
    if value == "line":
        return True, RelativeVerticalPosition.Line
    if value == "topmargin":
        return True, RelativeVerticalPosition.TopMargin
    if value == "bottommargin":
        return True, RelativeVerticalPosition.BottomMargin
    if value == "insidemargin":
        return True, RelativeVerticalPosition.InsideMargin
    if value == "outsidemargin":
        return True, RelativeVerticalPosition.OutsideMargin
    return False, RelativeVerticalPosition.Paragraph


def parse_tap_stop_alignment(tabAlignment: str) -> tuple[bool, TabAlignment]:
    value = tabAlignment.lower()
    if value == "left":
        return True, TabAlignment.Left
    if value == "center":
        return True, TabAlignment.Center
    if value == "right":
        return True, TabAlignment.Right
    if value == "decimal":
        return True, TabAlignment.Decimal
    if value == "bar":
        return True, TabAlignment.Bar
    if value == "list":
        return True, TabAlignment.List
    if value == "clear":
        return True, TabAlignment.Clear
    return False, TabAlignment.Left


def parse_tap_stop_leader(tabLeader: str) -> tuple[bool, TabLeader]:
    value = tabLeader.lower()
    if value == "none":
        return True, TabLeader.None_
    if value == "dots":
        return True, TabLeader.Dots
    if value == "dashes":
        return True, TabLeader.Dashes
    if value == "line":
        return True, TabLeader.Line
    if value == "heavy":
        return True, TabLeader.Heavy
    if value == "middledot":
        return True, TabLeader.MiddleDot
    return False, TabLeader.None_


def parse_wrap_type(wrapType: str) -> tuple[bool, WrapType]:
    value = wrapType.lower()
    if value == "none":
        return True, WrapType.None_
    if value == "inline":
        return True, WrapType.Inline
    if value == "topbottom":
        return True, WrapType.TopBottom
    if value == "square":
        return True, WrapType.Square
    if value == "tight":
        return True, WrapType.Tight
    if value == "through":
        return True, WrapType.Through
    return False, WrapType.None_


def remove_control_characters(text: str) -> str:
    return _remove_control_chars_and_whitespaces(text, True, False, False)


@overload
def remove_control_chars_and_whitespaces(text: str, isFullLeftTrim: bool, /) -> str: ...
@overload
def remove_control_chars_and_whitespaces(text: str, isRemoveControlChars: bool, isRemoveWhitespaces: bool, isFullLeftTrim: bool, /) -> str: ...
def remove_control_chars_and_whitespaces(text: str, isFullLeftTrim: bool, isRemoveWhitespaces: bool = ..., isFullLeftTrim_4: bool = ..., /) -> str:
    if isRemoveWhitespaces is ...:
        return _remove_control_chars_and_whitespaces(text, True, True, isFullLeftTrim)
    return _remove_control_chars_and_whitespaces(text, isFullLeftTrim, isRemoveWhitespaces, isFullLeftTrim_4)


def _remove_control_chars_and_whitespaces(
    text: str,
    isRemoveControlChars: bool,
    isRemoveWhitespaces: bool,
    isFullLeftTrim: bool,
) -> str:
    # A flag indicating whether the current whitespace run is the leading whitespace run in the source text.
    is_first_whitespace_run = isFullLeftTrim
    # A flag indicating whether the current whitespace character is the first character of the current whitespace run.
    is_first_whitespace_char = True

    # Performance optimization. Delay instantiation of modified resulting string until we meet a character that
    # needs to be modified (removed or replaced).
    modified_text = None

    space_character = "\u0020"

    for i, c in enumerate(text):
        # A flag indicating whether to output this character to the resulting string.
        write_character = True
        # A flag indicating whether to replace this character by the space character. The replacement will only take
        # place if the character is to be output to the resulting string (is not removed completely).
        write_space_instead = False

        # Check whether the current character is a control or a whitespace character. It is important to check
        # for control characters first, because the ranges of control and whitespace characters intersect and control
        # characters take precedence. For example, U+000C is both considered a control character and a whitespace
        # character. However, this algorithm processes it as a control character and removes it.
        char_is_control = isRemoveControlChars and is_control_character(c)
        char_is_whitespace = (not char_is_control) and isRemoveWhitespaces and is_whitespace(c)

        # Decide what to do with the current character: remove, replace by a space character, or copy unchanged.
        # Set flags accordingly.
        if char_is_whitespace:
            if (not is_first_whitespace_run) and is_first_whitespace_char:
                # Collapse whitespace characters to single space. Replace the current character by the space character.
                # If the current character is already the space character, it is instead copied unchanged.
                write_space_instead = c != space_character
            else:
                # Remove all collapsed whitespace characters except the first one.
                write_character = False

            # We've just processed the first character of this whitespace run.
            is_first_whitespace_char = False
        elif char_is_control:
            # Remove all control characters. Keep whitespace run flags unchanged.
            write_character = False
        else:
            # We've met a non-whitespace character. Reset whitespace run flags.
            is_first_whitespace_run = False
            is_first_whitespace_char = True

        # If the current character is modified (is not copied unchanged), we need to create a working copy
        # of the source text that can be altered.
        char_is_modified = (not write_character) or write_space_instead
        if char_is_modified and modified_text is None:
            modified_text = StringBuilder(len(text))
            # Copy unmodified characters from the source string up to the current character.
            modified_text.append(text[:i])

        # If the current character is not removed, output it to the resulting string.
        if write_character:
            if write_space_instead:
                modified_text.append(space_character)
            elif modified_text is not None:
                modified_text.append(c)
            else:
                # Do nothing. So far we hasn't meet any characters that need to be removed or replaced.
                pass

    # Performance optimization. If no modifications were made, return the source string unchanged.
    return modified_text.to_string() if modified_text is not None else text


def remove_whitespaces(text: str, isFullLeftTrim: bool) -> str:
    return _remove_control_chars_and_whitespaces(text, False, True, isFullLeftTrim)


def validate_uri(uri: str) -> str:
    if not stringutil.has_chars(uri):
        return uri

    leading = 0
    for i in range(len(uri)):
        if not is_control_character(uri[i]) and not is_whitespace(uri[i]):
            break
        leading += 1

    trailing = 0
    for i in range(len(uri) - 1, leading - 1, -1):
        if not is_control_character(uri[i]) and not is_whitespace(uri[i]):
            break
        trailing += 1

    trimmed_length = len(uri) - leading - trailing
    if trimmed_length == 0:
        return ""

    # The specified length will be not enough if the URI contains quotation marks but it's a rare case.
    validated_uri = StringBuilder(trimmed_length)
    for i in range(leading, leading + trimmed_length):
        c = uri[i]
        if c == '"':
            # The 'QUOTATION MARK' (U+0022) character causes problems in field codes and we have to escape it.
            validated_uri.append("%22")
        elif c == "\n" or c == "\r" or c == "\t":
            # These characters are removed from URIs upon validation.
            pass
        else:
            # Append all other characters as is.
            validated_uri.append(c)

    return validated_uri.to_string()