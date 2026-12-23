from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
else:
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')


class FieldFormattingResult:
    @overload
    def __init__(self, text: RichString, preserveRichFormatting: bool, /) -> None: ...
    @overload
    def __init__(self, text: str, /) -> None: ...
    def __init__(self, text: RichString | str, preserveRichFormatting: bool = ..., /) -> None:
        if preserveRichFormatting is ...:
            text = RichString.create_from_string(text)
            preserveRichFormatting = False
        self.__text = text
        self.__preserve_rich_formatting = preserveRichFormatting

    @property
    def preserve_rich_formatting(self) -> bool:
        return self.__preserve_rich_formatting

    @property
    def text(self) -> RichString:
        return self.__text