from __future__ import annotations
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokenizer import IFieldCodeTokenizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.fieldcode.fieldcodetoken import FieldCodeToken
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
else:
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    FieldCodeToken = _lazy_import(globals(), 'FieldCodeToken', 'aspose.words_foss.model.fields.fieldcode.fieldcodetoken', 'FieldCodeToken')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class TextFieldCodeTokenizer(IFieldCodeTokenizer):
    def __init__(self, fieldCode: str, moveToFirstToken: bool) -> None:
        self.__field_code: str = fieldCode
        self.__index: int = -1

        if moveToFirstToken:
            self.move_to_next_token()

    @property
    def current_bidi(self) -> bool:
        # Always return a constant as no formatting properties are available to this tokenizer.
        return False

    @property
    def current_char(self) -> str:
        # C# indexes UTF-16 code units; a negative or past-the-end index raises there.
        # IndexOutOfRangeException is not among this module's imports, so IndexError stands in.
        units = self.__field_code.encode("utf-16-le", "surrogatepass")
        if not 0 <= self.__index < len(units) // 2:
            raise IndexError("Index was outside the bounds of the array.")
        start = 2 * self.__index
        return units[start:start + 2].decode("utf-16-le", "surrogatepass")

    @property
    def current_font_name(self) -> str:
        return None

    @property
    def current_locale_id(self) -> int:
        # Always return a constant as no formatting properties are available to this tokenizer.
        return RunPr.ProcessOrUserDefaultLanguageId

    @property
    def current_locale_id_bi(self) -> int:
        # Always return a constant as no formatting properties are available to this tokenizer.
        return RunPr.ProcessOrUserDefaultLanguageId

    @property
    def current_locale_id_far_east(self) -> int:
        # Always return a constant as no formatting properties are available to this tokenizer.
        return RunPr.ProcessOrUserDefaultLanguageId

    @property
    def current_node(self) -> Node:
        return None

    @property
    def current_token(self) -> FieldCodeToken:
        return FieldCodeToken.TextChar

    def get_current_position(self) -> DocumentPosition:
        return DocumentPosition.Void

    @property
    def is_end_of_token(self) -> bool:
        return False

    @property
    def is_eof(self) -> bool:
        return self.__index >= len(self.__field_code.encode("utf-16-le", "surrogatepass")) // 2

    def move_to_next_token(self) -> bool:
        self.__index += 1
        return not self.is_eof