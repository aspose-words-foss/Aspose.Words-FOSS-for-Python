from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex


def _utf16_units(text: str) -> bytes:
    """The UTF-16 code units of text, two bytes each, as C# counts them."""
    return text.encode("utf-16-le", "surrogatepass")


def _from_utf16_units(units: bytes) -> str:
    """The text of UTF-16 code units, lone surrogates included."""
    return units.decode("utf-16-le", "surrogatepass")


def _to_upper_invariant(unit: bytes) -> str:
    """char.ToUpperInvariant of one UTF-16 code unit, kept as one unit."""
    char = _from_utf16_units(unit)
    upper = char.upper()
    if len(_utf16_units(upper)) != 2:
        return char
    return upper


class FieldCodeIndex:
    def __init__(self, field: "FieldIndex") -> None:
        self.__heading: str = None
        self.__heading_format: str = None
        self.__bookmark_name = field.bookmark_name
        self.__number_of_columns = FieldCodeIndex.get_number_of_columns(field)
        self.__sequence_separator = FieldCodeIndex.normalize_separator(field.sequence_separator, "-")
        self.__page_number_separator = FieldCodeIndex.normalize_separator(field.page_number_separator, ", ")
        self.__entry_type = FieldIndexAndTablesUtil.get_index_entry_type(field.entry_type)
        self.__page_range_separator = FieldCodeIndex.normalize_separator(field.page_range_separator, "\u2013")
        self.__cross_reference_separator = FieldCodeIndex.normalize_separator(field.cross_reference_separator, ". ")
        self.__page_number_list_separator = FieldCodeIndex.normalize_separator(field.page_number_list_separator, ", ")
        self.__letter_range = FieldCodeIndex.normalize_letter_range(field.letter_range)
        self.__run_subentries_on_same_line = field.run_subentries_on_same_line
        self.__sequence_name = field.sequence_name
        self.__use_yomi = field.use_yomi
        self.__language_id = field.language_id

        self.set_heading_data(field.heading)

    @property
    def bookmark_name(self) -> str:
        return self.__bookmark_name

    @property
    def cross_reference_separator(self) -> str:
        return self.__cross_reference_separator

    @property
    def entry_type(self) -> int:
        return self.__entry_type

    def get_heading(self, startChar: str) -> str:
        if self.__heading is not None:
            return self.__heading

        if self.__heading_format is not None:
            return self.__heading_format.format(startChar)

        return None

    @staticmethod
    def get_number_of_columns(field: "FieldIndex") -> int:
        # TODO MS Word updates a INDEX field with following error if a number of columns switch has not value:
        # Error! Switch argument not specified.

        max_number_of_columns = 4
        min_number_of_columns = 0

        number_of_columns = (
            field.number_of_columns_as_int_32.get_value_or_default(min_number_of_columns)
            if field.has_number_of_columns_switch
            else min_number_of_columns
        )

        return min(max_number_of_columns, max(min_number_of_columns, number_of_columns))

    @property
    def has_bookmark_name(self) -> bool:
        return self.__bookmark_name is not None

    @property
    def has_heading(self) -> bool:
        return self.__heading is not None or self.__heading_format is not None

    @property
    def has_letter_range(self) -> bool:
        return self.__letter_range is not None

    @property
    def has_number_of_columns(self) -> bool:
        return self.__number_of_columns > 0

    @property
    def has_sequence_name(self) -> bool:
        return self.__sequence_name is not None

    @property
    def is_letter_range_valid(self) -> bool:
        return stringutil.has_chars(self.__letter_range)

    @property
    def language_id(self) -> str:
        return self.__language_id

    @property
    def letter_range(self) -> str:
        return self.__letter_range

    @staticmethod
    def normalize_letter_range(letterRange: str) -> str:
        if letterRange is None:
            return None

        letterRange = letterRange.strip()
        units = _utf16_units(letterRange)
        if len(units) < 4:
            return ""

        # MS Word checks and uses just the first and the last letters in the argument.
        first_letter = _to_upper_invariant(units[0:2])
        last_letter = _to_upper_invariant(units[-2:])
        if ord(first_letter) > ord(last_letter):
            return ""

        return first_letter + last_letter

    @staticmethod
    def normalize_separator(separator: str, defaultSeparator: str) -> str:
        if separator is None:
            return defaultSeparator

        max_separator_length = 15
        units = _utf16_units(separator)
        if len(units) <= 2 * max_separator_length:
            return separator

        return _from_utf16_units(units[: 2 * max_separator_length])

    @property
    def number_of_columns(self) -> int:
        return self.__number_of_columns

    @property
    def page_number_list_separator(self) -> str:
        return self.__page_number_list_separator

    @property
    def page_number_separator(self) -> str:
        return self.__page_number_separator

    @property
    def page_range_separator(self) -> str:
        return self.__page_range_separator

    @property
    def run_subentries_on_same_line(self) -> bool:
        return self.__run_subentries_on_same_line

    @property
    def sequence_name(self) -> str:
        return self.__sequence_name

    @property
    def sequence_separator(self) -> str:
        return self.__sequence_separator

    def set_heading_data(self, heading: str) -> None:
        # Empty heading is not written by MS Word.
        if not stringutil.has_chars(heading):
            return

        is_a_letter_met = False
        format_builder = StringBuilder()

        for c in heading:
            if c in ("a", "A"):
                if is_a_letter_met:
                    # Process any subsequent A-letter in a common way.
                    format_builder.append(c)
                else:
                    # Replace the first A-letter with a letter placeholder.
                    format_builder.append("{0}")
                    is_a_letter_met = True
            elif c == "{":
                # Escape special format character.
                format_builder.append("{{")
            elif c == "}":
                # Escape special format character.
                format_builder.append("}}")
            else:
                # char.IsLetter is false for a surrogate, so a non-BMP character is never a letter here.
                if not is_a_letter_met and c.isalpha() and ord(c) <= 0xFFFF:
                    # MS Word sets the format to a single space character in this case.
                    self.__heading = controlchar.Space
                    return

                format_builder.append(c)

        # If A-letter is not met at this point then it is considered to be a static heading.
        if is_a_letter_met:
            self.__heading_format = format_builder.to_string()
        else:
            self.__heading = heading

    @property
    def use_yomi(self) -> bool:
        return self.__use_yomi