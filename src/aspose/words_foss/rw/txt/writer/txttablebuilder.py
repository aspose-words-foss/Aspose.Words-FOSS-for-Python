from __future__ import annotations

import math
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
    from aspose.words_foss.model.saving.txtsaveoptionsbase import TxtSaveOptionsBase
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TxtContentLines = _lazy_import(globals(), 'TxtContentLines', 'aspose.words_foss.rw.txt.writer.txtcontentlines', 'TxtContentLines')


def _utf16_length(text: str) -> int:
    # C# Length counts UTF-16 code units.
    return sum(2 if ord(ch) > 0xFFFF else 1 for ch in text)


def _utf16_units(text: str) -> list[str]:
    units: list[str] = []
    for ch in text:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return units


def _join_utf16(units: list[str]) -> str:
    data = ''.join(units).encode('utf-16-le', 'surrogatepass')
    return data.decode('utf-16-le', 'surrogatepass')


def _is_white_space(unit: str) -> bool:
    # char.IsWhiteSpace; Python's isspace also takes U+001C to U+001F.
    return unit.isspace() and not ('\x1c' <= unit <= '\x1f')


def _pad_left(text: str, width: int) -> str:
    # string.PadLeft(totalWidth) counts UTF-16 units and pads with spaces.
    missing = width - _utf16_length(text)
    return ' ' * missing + text if missing > 0 else text


class TxtTableBuilder:
    __default_char_width: float = 8.0

    def __init__(self, table: Table, parentBuilder: TxtTableBuilder, saveOptions: TxtSaveOptionsBase) -> None:
        self.__cur_paragraph_text: StringBuilder = StringBuilder()
        self.__lines: TxtContentLines = None
        self.__cell: Cell = None
        self.__cell_position: int = 0
        self.__row_start_line_index: int = 0
        self.__row_end_line_index: int = 0
        self.__cur_paragraph: Paragraph = None
        self.__char_width: float = 0.0
        self.__nested_line_index: int = 0
        self.__table_left_indent: int = 0
        self.__parent_builder: TxtTableBuilder = None
        self.__save_options: TxtSaveOptionsBase = None

        # WORDSNET-22293 The character width depends on the font size of the text within the table.
        self.char_width = TxtTableBuilder.get_approximate_char_width(table)

        # WORDSNET-7125 Outputting a table with negative left indent to txt causes exception.
        # For negative left indent to work we need to move all txt output to the right,
        # but let's not bother and output the table from zero position instead.
        self.__table_left_indent = self.points_to_chars(max(table.left_indent, 0))

        self.__parent_builder = parentBuilder
        self.__save_options = saveOptions
        if parentBuilder is not None:
            # We should start a nested table from the next line.
            self.__row_start_line_index = self.lines.current_line_index
            self.__row_end_line_index = self.lines.current_line_index

        self.nested_line_index = 0

    @property
    def absolute_cell_position(self) -> int:
        return self.parent_cell_position + self.__cell_position

    def append_text(self, text: str) -> None:
        # Do not add paragraph breaks directly as it will break the layout.
        if text == self.__save_options.paragraph_break:
            self.end_paragraph()
        else:
            self.__cur_paragraph_text.append(text)

    def append_text_to_current_line(self, text: str) -> None:
        if len(text) == 0:
            return

        # Append space if needed.
        if self.position_in_current_line < 0:
            self.lines.current_line.append(' ', -self.position_in_current_line)

        # WORDSNET-19050 Apply paragraph alignment to the text.
        aligned_text = self.apply_alignment(text, self.__cur_paragraph.para_pr.alignment)

        self.lines.current_line.append(aligned_text)

    def append_text_with_word_wrap(self, text: str) -> None:
        units = _utf16_units(text)
        start = 0

        while start < len(units):
            length = self.get_max_substring_length(text, start)
            text_to_append = _join_utf16(units[start:start + length])
            self.append_text_to_current_line(text_to_append)

            start += length
            # Start a new line for each line except of a very last one.
            if start < len(units):
                self.lines.new_line()

    def apply_alignment(self, text: str, alignment: ParagraphAlignment) -> str:
        if alignment == ParagraphAlignment.Right:
            return _pad_left(text, self.chars_left_in_current_cell)
        if alignment == ParagraphAlignment.Center:
            spaces = self.chars_left_in_current_cell - _utf16_length(text)
            # C# integer division truncates toward zero.
            half = abs(spaces) // 2
            if spaces < 0:
                half = -half
            # Do not pad text from the right as we do it when appending text to a current line later.
            return _pad_left(text, half + _utf16_length(text))
        return text

    @property
    def char_width(self) -> float:
        return self.__char_width

    @char_width.setter
    def char_width(self, value: float) -> None:
        self.__char_width = value

    @property
    def chars_left_in_current_cell(self) -> int:
        return self.get_cell_width_in_chars() - self.position_in_current_cell

    def end_cell(self) -> None:
        if self.should_skip_cell():
            return

        # Shift cell position.
        self.__cell_position += self.get_cell_width_in_chars()
        # Register the maximal line number to be used by the next row.
        self.__row_end_line_index = max(self.__row_end_line_index, self.lines.current_line_index)

        # WORDSNET-21385 If this cell contains a nested table, we must consider nested content as well.
        if self.nested_line_index > 0:
            self.handle_nested_content()

    def end_paragraph(self) -> None:
        if self.__cur_paragraph_text.length <= self.chars_left_in_current_cell:
            self.append_text_to_current_line(self.__cur_paragraph_text.to_string())
        else:
            self.append_text_with_word_wrap(self.__cur_paragraph_text.to_string())

        self.lines.new_line()
        self.__cur_paragraph_text.length = 0

    def end_row(self) -> None:
        self.__row_start_line_index = self.__row_end_line_index

        if self.__parent_builder is not None:
            self.__parent_builder.nested_line_index = self.__row_end_line_index

    @overload
    @staticmethod
    def get_approximate_char_width(table: Table, /) -> float: ...

    @overload
    @staticmethod
    def get_approximate_char_width(totalCharsPerFontSize: dict[float, int], /) -> float: ...

    @staticmethod
    def get_approximate_char_width(table: Table | dict[float, int], /) -> float:
        if isinstance(table, dict):
            total_chars_per_font_size = table
        else:
            total_chars_per_font_size = TxtTableBuilder.get_total_chars_per_font_size(table)

        width_divided_to_height = 0.6
        calibration_coefficient = 3.5


        if len(total_chars_per_font_size) == 0:
            return TxtTableBuilder.__default_char_width

        numerator = 0.0
        total_chars_quantity = 0
        for size, quantity in total_chars_per_font_size.items():
            total_chars_quantity += quantity
            numerator += quantity * size

        dividend = numerator * width_divided_to_height
        if total_chars_quantity == 0:
            # A double divided by zero: NaN for 0, infinity otherwise.
            quotient = math.nan if dividend == 0 else math.copysign(math.inf, dividend)
        else:
            quotient = dividend / total_chars_quantity
        return quotient / calibration_coefficient

    def get_cell_width_in_chars(self) -> int:
        if self.__cell is None:
            return 0
        cell_width_in_points = convertutilcore.twip_to_point(self.get_cell_width_in_twips())
        return max(self.points_to_chars(cell_width_in_points), 1)

    def get_cell_width_in_twips(self) -> int:
        first_cell_pr = self.__cell.cell_pr

        if first_cell_pr.horizontal_merge == CellMerge.None_:
            return first_cell_pr.width

        width = first_cell_pr.width
        cell = self.__cell.next_cell
        while cell is not None:
            if cell.cell_pr.horizontal_merge != CellMerge.Previous:
                break
            width += cell.cell_pr.width
            cell = cell.next_cell

        return width

    def get_max_substring_length(self, text: str, startPosition: int) -> int:

        # WORDSNET-24250 If there is no room for new characters in this line of cell, then go to the next line.
        # Note, non-empty cell in our design has minimal length equal to one char (see GetCellWidthInChars()).
        while self.chars_left_in_current_cell < 1:
            self.lines.current_line_index += 1

        units = _utf16_units(text)
        last_break_position = 0
        chars_left = min(len(units) - startPosition, self.chars_left_in_current_cell)
        is_in_word = not _is_white_space(units[startPosition])

        for i in range(chars_left):
            position = startPosition + i
            c = units[position]

            if _is_white_space(c):
                if is_in_word:
                    last_break_position = position
                    is_in_word = False
            else:
                is_in_word = True

        if last_break_position == 0:
            result = chars_left   # Handle long words or spaces.
        else:
            result = last_break_position - startPosition

        return result

    @staticmethod
    def get_total_chars_per_font_size(table: Table) -> dict[float, int]:

        total_chars_per_font_size: dict[float, int] = {}

        for run in table.get_child_nodes(NodeType.Run, True):
            size = float(run.run_pr.size)
            if size in total_chars_per_font_size:
                total_chars_per_font_size[size] += _utf16_length(run.text)
            else:
                total_chars_per_font_size[size] = _utf16_length(run.text)
        return total_chars_per_font_size

    def handle_nested_content(self) -> None:
        self.__row_end_line_index = max(self.__row_end_line_index, self.nested_line_index)

        # Reset the value once it was used.
        self.nested_line_index = 0

    @property
    def lines(self) -> TxtContentLines:
        # We share line collection between nested table builders so only create it for the first builder.
        if self.__lines is None:
            if self.__parent_builder is not None:
                self.__lines = self.__parent_builder.lines
            else:
                self.__lines = TxtContentLines()
        return self.__lines

    @property
    def nested_line_index(self) -> int:
        return self.__nested_line_index

    @nested_line_index.setter
    def nested_line_index(self, value: int) -> None:
        self.__nested_line_index = value

    @property
    def parent_cell_position(self) -> int:
        if self.__parent_builder is not None:
            return self.__parent_builder.absolute_cell_position
        return 0

    def points_to_chars(self, points: float) -> int:

        # C# divides doubles: a zero char width gives NaN for 0 and infinity otherwise.
        if self.char_width == 0:
            quotient = math.nan if points == 0 else math.inf
        else:
            quotient = points / self.char_width

        # A C# cast to int truncates toward zero, saturates, and gives 0 for NaN.
        if quotient != quotient:
            return 0
        if quotient >= 2147483647:
            return 2147483647
        if quotient <= -2147483648:
            return -2147483648
        return int(quotient)

    @property
    def position_in_current_cell(self) -> int:
        return max(self.position_in_current_line, 0)

    @property
    def position_in_current_line(self) -> int:
        return self.lines.current_line.length - self.absolute_cell_position

    def should_skip_cell(self) -> bool:
        # Do not process merged cells.
        return self.__cell.cell_pr.is_merged_to_previous

    def start_cell(self, cell: Cell) -> bool:
        self.__cell = cell

        if self.should_skip_cell():
            return False

        self.lines.current_line_index = self.__row_start_line_index
        return True

    def start_paragraph(self, paragraph: Paragraph) -> None:
        self.__cur_paragraph = paragraph
        self.__cur_paragraph_text.length = 0

    def start_row(self) -> None:
        self.__cell = None
        self.__cell_position = self.__table_left_indent