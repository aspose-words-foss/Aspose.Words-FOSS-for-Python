from __future__ import annotations
import unicodedata

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.fonts.drfont import DrFont
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.tablelayout.layoutwidth import LayoutWidth
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.wrapside import WrapSide
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    LayoutWidth = _lazy_import(globals(), 'LayoutWidth', 'aspose.words_foss.model.tablelayout.layoutwidth', 'LayoutWidth')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


def _to_utf16_units(text: str) -> str:
    # One character per UTF-16 code unit, so that indices count them as C# does.
    raw = text.encode('utf-16-le', 'surrogatepass')
    return ''.join(chr(raw[k] | (raw[k + 1] << 8)) for k in range(0, len(raw), 2))


def _from_utf16_units(units: str) -> str:
    raw = b''.join(ord(u).to_bytes(2, 'little') for u in units)
    return raw.decode('utf-16-le', 'surrogatepass')


def _is_white_space(c: str) -> bool:
    # Char.IsWhiteSpace: separators, controls 9 to 13 and 0x85.
    return c in '\t\n\x0b\x0c\r\x85' or unicodedata.category(c) in ('Zs', 'Zl', 'Zp')


class ParagraphMeasurer:
    def __init__(self) -> None:
        self.__is_inside_word: bool = False
        self.__current_word_width: float = 0.0

    def add_substring_width(self, font: DrFont, text: str, startIndex: int, length: int) -> None:
        substring = _from_utf16_units(_to_utf16_units(text)[startIndex:startIndex + length])
        self.__current_word_width += font.get_text_width_points(substring)

    def add_word_width(self, layoutWidth: LayoutWidth) -> None:
        layoutWidth.min = max(layoutWidth.min, self.__current_word_width)
        self.__current_word_width = 0.0
        self.__is_inside_word = False

    @staticmethod
    def get_drawing_font(font: Font, doc: Document) -> DrFont:
        return doc.font_provider.fetch_dr_font(font.name, float(font.size), font.font_style)

    def get_layout_width(self, paragraph: Paragraph) -> LayoutWidth:
        layout_width = LayoutWidth()
        lock_count = 0

        for child_node in paragraph.get_child_nodes(NodeType.Any, False):
            node_type = child_node.node_type
            if node_type == NodeType.FieldStart:
                lock_count += 1
            elif node_type == NodeType.FieldSeparator:
                lock_count -= 1
            elif node_type == NodeType.FieldEnd:
                field_end: FieldEnd = child_node
                if not field_end.has_separator:
                    lock_count -= 1
            else:
                if lock_count == 0:
                    self.process_node(child_node, layout_width)

            if self.__is_inside_word:
                self.add_word_width(layout_width)

        pf = paragraph.paragraph_format

        to_add = pf.left_indent + pf.right_indent

        if pf.first_line_indent < 0:
            to_add -= pf.first_line_indent

        layout_width.add(to_add)

        return layout_width

    def process_node(self, node: Node, width: LayoutWidth) -> None:
        node_type = node.node_type
        if node_type == NodeType.Run:
            run: Run = node
            font = ParagraphMeasurer.get_drawing_font(run.font, run.fetch_document_or_glossary_main())
            text = run.text
            self.update_min_width(font, text, width)
            width.max += font.get_text_width_points(text)
        elif node_type in (NodeType.Shape, NodeType.GroupShape):
            shape: ShapeBase = node

            # Shapes that are inline, or square-wrapped on both sides, count.
            if shape.is_inline or (shape.wrap_type == WrapType.Square and shape.wrap_side == WrapSide.Both):
                width.min = max(width.min, shape.width)
                width.max += shape.width

    def update_min_width(self, font: DrFont, text: str, layoutWidth: LayoutWidth) -> None:
        start_index = 0
        length = 0
        units = _to_utf16_units(text)

        for i in range(len(units)):
            c = units[i]

            if _is_white_space(c) or c == '-':
                if self.__is_inside_word:
                    self.add_substring_width(font, text, start_index, length)
                    self.add_word_width(layoutWidth)
                    length = 0
            else:
                if not self.__is_inside_word:
                    self.__is_inside_word = True
                    start_index = i
                length += 1

        if self.__is_inside_word:
            self.add_substring_width(font, text, start_index, length)