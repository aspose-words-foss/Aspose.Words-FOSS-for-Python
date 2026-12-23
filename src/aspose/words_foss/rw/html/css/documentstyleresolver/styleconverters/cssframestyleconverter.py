from __future__ import annotations
from aspose.words_foss.rw.html.htmlconstants import FrameHeight, FrameHeightRule, FrameHorizontalDistanceFromText, FrameLeft, FrameLockAnchor, FrameLockAnchorLockedValue, FrameRelativeHorizontalPosition, FrameRelativeVerticalPosition, FrameTop, FrameVerticalDistanceFromText, FrameWidth, FrameWrapType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_frame_height_rule
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_frame_horizontal_aligment
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_frame_relative_horizontal_position
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_frame_relative_vertical_position
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_frame_vertical_alignment
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_frame_wrap_type
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    parse_frame_height_rule = _lazy_import(globals(), 'parse_frame_height_rule', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_frame_height_rule')
    parse_frame_horizontal_aligment = _lazy_import(globals(), 'parse_frame_horizontal_aligment', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_frame_horizontal_aligment')
    parse_frame_relative_horizontal_position = _lazy_import(globals(), 'parse_frame_relative_horizontal_position', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_frame_relative_horizontal_position')
    parse_frame_relative_vertical_position = _lazy_import(globals(), 'parse_frame_relative_vertical_position', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_frame_relative_vertical_position')
    parse_frame_vertical_alignment = _lazy_import(globals(), 'parse_frame_vertical_alignment', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_frame_vertical_alignment')
    parse_frame_wrap_type = _lazy_import(globals(), 'parse_frame_wrap_type', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_frame_wrap_type')


def to_paragraph_format(declarations: CssDeclarationCollection, paragraphFormat: ParagraphFormat) -> None:
    identifier_value = declarations.get_identifier(FrameWrapType)
    if stringutil.has_chars(identifier_value):
        paragraphFormat.wrap_type = parse_frame_wrap_type(identifier_value)

    identifier_value = declarations.get_identifier(FrameRelativeVerticalPosition)
    if stringutil.has_chars(identifier_value):
        ok, vertical_position = parse_frame_relative_vertical_position(identifier_value)
        if ok:
            paragraphFormat.relative_vertical_position = vertical_position

    identifier_value = declarations.get_identifier(FrameRelativeHorizontalPosition)
    if stringutil.has_chars(identifier_value):
        paragraphFormat.relative_horizontal_position = (
            parse_frame_relative_horizontal_position(identifier_value)
        )

    identifier_value = declarations.get_identifier(FrameHeightRule)
    if stringutil.has_chars(identifier_value):
        paragraphFormat.frame_height_rule = parse_frame_height_rule(identifier_value)

    identifier_value = declarations.get_identifier(FrameLockAnchor)
    if identifier_value.lower() == FrameLockAnchorLockedValue:
        paragraphFormat.frame_lock_anchor = True

    # The frame top value may be positive or negative.
    length_value = declarations.get_length(FrameTop)
    if not mathutil.is_min_value(length_value):
        paragraphFormat.frame_top = length_value
    else:
        identifier_value = declarations.get_identifier(FrameTop)
        if stringutil.has_chars(identifier_value):
            paragraphFormat.vertical_alignment = parse_frame_vertical_alignment(identifier_value)

    # The frame left value may be positive or negative.
    length_value = declarations.get_length(FrameLeft)
    if not mathutil.is_min_value(length_value):
        paragraphFormat.frame_left = length_value
    else:
        identifier_value = declarations.get_identifier(FrameLeft)
        if stringutil.has_chars(identifier_value):
            paragraphFormat.horizontal_alignment = parse_frame_horizontal_aligment(identifier_value)

    # The valid range for frame width and height in MS Word (in editor) is from 0.5pt to 1584pt.
    # Since this isn't documented we accept all non-negative values here.
    length_value = declarations.get_length(FrameWidth)
    if not mathutil.is_min_value(length_value):
        paragraphFormat.frame_width = max(0.0, length_value)

    length_value = declarations.get_length(FrameHeight)
    if not mathutil.is_min_value(length_value):
        paragraphFormat.frame_height = max(0.0, length_value)

    # The valid range for frame horizontal (vertical) distance from text in MS Word (in editor) is from 0.5pt to 1584pt.
    # Since this isn't documented we accept all non-negative values here.
    length_value = declarations.get_length(FrameHorizontalDistanceFromText)
    if not mathutil.is_min_value(length_value):
        paragraphFormat.frame_horizontal_distance_from_text = max(0.0, length_value)

    length_value = declarations.get_length(FrameVerticalDistanceFromText)
    if not mathutil.is_min_value(length_value):
        paragraphFormat.frame_vertical_distance_from_text = max(0.0, length_value)