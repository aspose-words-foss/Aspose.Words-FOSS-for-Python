from typing import overload

from aspose.words_foss.model.text.controlchar import SpaceChar
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class MarkdownLoadOptions(LoadOptions):
    DefaultSoftLineBreakCharacter: str = SpaceChar

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, loadOptions: LoadOptions, /) -> None: ...
    def __init__(self, loadOptions: LoadOptions = ..., /) -> None:
        if loadOptions is ...:
            super().__init__()
        else:
            super().__init__(loadOptions)
        self.__preserve_empty_lines = False
        self.__import_underline_formatting = False
        self.__soft_line_break_character = MarkdownLoadOptions.DefaultSoftLineBreakCharacter
        self.load_format = LoadFormat.Markdown

    @property
    def import_underline_formatting(self) -> bool:
        return self.__import_underline_formatting

    @import_underline_formatting.setter
    def import_underline_formatting(self, value: bool) -> None:
        self.__import_underline_formatting = value

    @property
    def preserve_empty_lines(self) -> bool:
        return self.__preserve_empty_lines

    @preserve_empty_lines.setter
    def preserve_empty_lines(self, value: bool) -> None:
        self.__preserve_empty_lines = value

    @property
    def soft_line_break_character(self) -> str:
        return self.__soft_line_break_character

    @soft_line_break_character.setter
    def soft_line_break_character(self, value: str) -> None:
        self.__soft_line_break_character = value


from inspect import getattr_static as _static

MarkdownLoadOptions.__init__ = _api.keywords(_static(MarkdownLoadOptions, '__init__'), False, [[], ['loadOptions']])
