from __future__ import annotations
import unicodedata
from abc import ABC, abstractmethod

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base.enumeratorwrapperpalgeneric import EnumeratorWrapperPalGeneric
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.fields.format.resultformat.mergeformat.resulttoken import ResultToken
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    EnumeratorWrapperPalGeneric = _lazy_import(globals(), 'EnumeratorWrapperPalGeneric', 'aspose.foundation.base.enumeratorwrapperpalgeneric', 'EnumeratorWrapperPalGeneric')
    ResultToken = _lazy_import(globals(), 'ResultToken', 'aspose.words_foss.model.fields.format.resultformat.mergeformat.resulttoken', 'ResultToken')


_LETTER_OR_DIGIT_CATEGORIES = frozenset({"Lu", "Ll", "Lt", "Lm", "Lo", "Nd"})
_SEPARATOR_CATEGORIES = frozenset({"Zs", "Zl", "Zp"})
_WHITE_SPACE_CHARS = frozenset("\t\n\v\f\r\x85")


def _is_letter_or_digit(c: str) -> bool:
    # char.IsLetterOrDigit: letters (Lu, Ll, Lt, Lm, Lo) and decimal digits (Nd).
    return unicodedata.category(c) in _LETTER_OR_DIGIT_CATEGORIES


def _is_digit(c: str) -> bool:
    # char.IsDigit: decimal digits (Nd).
    return unicodedata.category(c) == "Nd"


def _is_white_space(c: str) -> bool:
    # char.IsWhiteSpace: U+0009 to U+000D, U+0085, and the separators Zs, Zl, Zp.
    return c in _WHITE_SPACE_CHARS or unicodedata.category(c) in _SEPARATOR_CATEGORIES


def _utf16_length(text: str) -> int:
    # C# Length counts UTF-16 code units.
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


def _utf16_unit(text: str, index: int) -> str:
    # C# text[index] is one UTF-16 code unit; a surrogate half stays a lone surrogate.
    data = text.encode("utf-16-le", "surrogatepass")
    return chr(int.from_bytes(data[2 * index:2 * index + 2], "little"))


class ResultEnumerator(ABC):
    def __init__(self, resultNodes: list[Node], startParagraph: Paragraph) -> None:
        self.__node_enumerator: EnumeratorWrapperPalGeneric[Node] = EnumeratorWrapperPalGeneric(iter(resultNodes))
        self.__current_token: ResultToken = ResultToken.Undefined
        self.__next_token: ResultToken = ResultToken(0)  # default(ResultToken)
        self.__is_eof: bool = False
        self.__lock_count: int = 0
        self.__current_word_has_digit: bool = False
        self.__current_paragraph = None
        self.__current_table = None
        self.__last_paragraph = None
        self.__next_node = None
        self.__next_text_position = 0
        self.current_paragraph = startParagraph

    def apply_next(self) -> None:
        # Do nothing.
        pass

    @property
    def current_paragraph(self) -> Paragraph:
        return self.__current_paragraph

    @current_paragraph.setter
    def current_paragraph(self, value: Paragraph) -> None:
        self.__current_paragraph = value

    @property
    def current_table(self) -> Table:
        return self.__current_table

    @current_table.setter
    def current_table(self, value: Table) -> None:
        self.__current_table = value

    def get_token(self, c: str) -> ResultToken:
        if c in ("-", "'", controlchar.NonBreakingSpaceChar, controlchar.NonBreakingHyphenChar):
            return ResultToken.WordCharacter
        if c in (".", ","):
            return ResultToken.WordCharacter if self.__current_word_has_digit else ResultToken.Separator
        if _is_letter_or_digit(c):
            return ResultToken.WordCharacter
        if _is_white_space(c):
            return ResultToken.Space
        return ResultToken.Separator

    @property
    def is_current_token_defined(self) -> bool:
        return self.__current_token != ResultToken.Undefined

    @property
    def is_current_token_paragraph_break(self) -> bool:
        token = self.__current_token
        if token == ResultToken.PargaraphBreak:
            return True
        if token in (ResultToken.WordCharacter, ResultToken.Separator, ResultToken.Space, ResultToken.Table):
            return False
        return False

    @property
    def is_current_token_table(self) -> bool:
        token = self.__current_token
        if token == ResultToken.Table:
            return True
        if token in (ResultToken.PargaraphBreak, ResultToken.WordCharacter, ResultToken.Separator, ResultToken.Space):
            return False
        return False

    def is_end_of_current_token(self) -> bool:
        token = self.__current_token
        if token == ResultToken.WordCharacter:
            return self.__next_token != ResultToken.WordCharacter
        if token == ResultToken.Space:
            return self.__next_token != ResultToken.Space
        if token in (ResultToken.Separator, ResultToken.PargaraphBreak):
            return True
        if token == ResultToken.Undefined:
            return False
        if token == ResultToken.Table:
            return True
        return False

    @property
    def is_initialized(self) -> bool:
        return self.next_node is not None

    @property
    def is_locked(self) -> bool:
        return self.__lock_count > 0

    @property
    def is_next_node_paragraph(self) -> bool:
        return self.next_node.node_type == NodeType.Paragraph

    @property
    def is_next_node_run(self) -> bool:
        return self.next_node.node_type == NodeType.Run

    @property
    def is_next_node_table(self) -> bool:
        return self.next_node.node_type == NodeType.Table

    def is_next_position_valid(self) -> bool:
        # We are inside a field code.
        if self.is_locked:
            return False

        # We are inside a table token.
        if self.current_table is not None and self.next_node.is_ancestor_node(self.current_table):
            return False

        # We are only interested in non-empty runs and paragraphs.
        node_type = self.next_node.node_type
        if node_type == NodeType.Run:
            return self.next_text_position < _utf16_length(self.next_node.get_text())
        if node_type in (NodeType.Paragraph, NodeType.StructuredDocumentTag):
            return True
        if node_type == NodeType.Table:
            return True
        return False

    @property
    @abstractmethod
    def is_suspended(self) -> bool:
        raise NotImplementedError

    @property
    def last_paragraph(self) -> Paragraph:
        return self.__last_paragraph

    @last_paragraph.setter
    def last_paragraph(self, value: Paragraph) -> None:
        self.__last_paragraph = value

    def move_next(self) -> bool:
        if self.__is_eof:
            return False

        if self.is_initialized:
            if self.is_next_node_paragraph:
                self.last_paragraph = self.current_paragraph
                self.current_paragraph = self.next_node
            if self.is_next_node_table:
                self.last_paragraph = self.current_paragraph
                self.current_paragraph = None
            self.__current_token = self.__next_token
            self.apply_next()

        while self.move_to_next_valid_position():
            self.on_next_node()

            node_type = self.next_node.node_type
            if node_type == NodeType.Run:
                c = _utf16_unit(self.next_run.text, self.next_text_position)
                self.__next_token = self.get_token(c)

                if self.__next_token != ResultToken.WordCharacter:
                    self.__current_word_has_digit = False
                elif _is_digit(c):
                    self.__current_word_has_digit = True

                if self.is_end_of_current_token():
                    # End of current token. The current character is part of the next token,
                    # as the text position is moved next time.
                    self.on_next_char(c)
                    return True

                # Here we must look at the next token in order to decide if the current token is finished.
                self.__current_token = self.__next_token
                # Remember the current character as a part of the current token.
                self.on_char(c)

            elif node_type == NodeType.Paragraph:
                self.__next_token = ResultToken.PargaraphBreak
                self.__current_word_has_digit = False
                # There is no sense to stop at undefined token, so move to the next one.
                return self.is_current_token_defined or self.move_next()

            elif node_type == NodeType.Table:
                self.__next_token = ResultToken.Table
                self.current_table = self.next_node
                return self.is_current_token_defined or self.move_next()

            elif node_type == NodeType.StructuredDocumentTag:
                # Do nothing.
                pass

            else:
                # MoveToNextValidPosition() should only give us runs and paragraphs.
                pass

        # End of range reached when parsing the current token. The token may still be not empty.
        return self.is_current_token_defined

    def move_to_next_valid_position(self) -> bool:
        while True:
            if (self.is_initialized and self.is_next_node_run
                    and self.next_text_position < _utf16_length(self.next_run.text)):
                self.next_text_position = self.next_text_position + 1
            elif self.__node_enumerator.move_next():
                # Successfully moved to the next node.
                self.next_node = self.__node_enumerator.current
                self.next_text_position = 0

                self.process_field_char(self.next_node)
            else:
                self.__is_eof = True
                return False

            if self.is_next_position_valid():
                break

        # Found node and position are valid.
        return True

    @property
    def next_node(self) -> Node:
        return self.__next_node

    @next_node.setter
    def next_node(self, value: Node) -> None:
        self.__next_node = value

    @property
    def next_run(self) -> Run:
        return self.next_node

    @property
    def next_text_position(self) -> int:
        return self.__next_text_position

    @next_text_position.setter
    def next_text_position(self, value: int) -> None:
        self.__next_text_position = value

    def on_char(self, c: str) -> None:
        # Do nothing.
        pass

    def on_field_result_boundary(self) -> None:
        # Do nothing.
        pass

    def on_next_char(self, c: str) -> None:
        # Do nothing.
        pass

    def on_next_node(self) -> None:
        # Do nothing.
        pass

    def process_field_char(self, node: Node) -> None:
        node_type = node.node_type
        if node_type == NodeType.FieldStart:
            self.__lock_count += 1
        elif node_type == NodeType.FieldSeparator:
            self.__lock_count -= 1
            self.on_field_result_boundary()
        elif node_type == NodeType.FieldEnd:
            if not node.has_separator:
                self.__lock_count -= 1
            self.on_field_result_boundary()
        else:
            # Do nothing.
            pass