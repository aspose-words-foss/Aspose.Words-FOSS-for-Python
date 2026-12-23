from __future__ import annotations
import re

from dotnet.exceptions import FormatException, OverflowException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.numericversionvector import NumericVersionVector
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    NumericVersionVector = _lazy_import(globals(), 'NumericVersionVector', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.numericversionvector', 'NumericVersionVector')


def parse(text: str) -> NumericVersionVector:
    match = re.match(r"^[0]*([0-9]+)(?:\.[0]*([0-9]+))?$", text)
    if match is not None:
        # Regex captures 3 groups: the text itself, the major part, and the minor part.

        major_part = parse_non_negative_number(match.group(1))
        if major_part >= 0:
            # The minor part is optional. Let's check if it is present.
            minor_part_text = match.group(2) or ""
            if stringutil.has_chars(minor_part_text):
                minor_part = parse_non_negative_number(minor_part_text)
                if minor_part >= 0:
                    return NumericVersionVector(major_part, minor_part)
            else:
                return NumericVersionVector(major_part)

    # Text doesn't match the regex or vector parts cannot be parsed as integers.
    return None


def parse_non_negative_number(text: str) -> int:
    # The text comes from a regular expression that allows only digits, but the sign of the
    # result is checked and format exceptions are caught anyway to be sure there are no logical errors.
    error = -1
    try:
        parsed_number = formatterpal.parse_int(text)
        return parsed_number if parsed_number >= 0 else error
    except FormatException:
        # If the regex used to parse vectors is correct, we will never get here.
        return error
    except OverflowException:
        # The regex alone cannot filter out huge numbers that don't fit into 32-bit integers.
        return error
