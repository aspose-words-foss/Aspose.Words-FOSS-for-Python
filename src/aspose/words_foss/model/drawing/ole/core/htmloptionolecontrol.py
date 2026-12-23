from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.ole.core.htmlolecontrol import HtmlOleControl
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument
else:
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    HtmlDocument = _lazy_import(globals(), 'HtmlDocument', 'aspose.words_foss.rw.html.parser.htmldocument', 'HtmlDocument')

if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader


class HtmlOptionOleControl(HtmlOleControl):
    def __init__(self, name: str) -> None:
        self.__checked = False
        super().__init__(name)

    @property
    def checked(self) -> bool:
        return self.__checked

    @checked.setter
    def checked(self, value: bool) -> None:
        self.__checked = value

    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...

    @overload
    def read(self, reader: BinaryReader, /) -> None: ...

    def read(self, storage: MemoryStorage | BinaryReader, /) -> None:
        HtmlOleControl.read(self, storage)
        if not isinstance(storage, MemoryStorage):
            return
        html_document = HtmlDocument.load(self.html)
        input_element = html_document.root.find_single_element_by_name("input")
        for attribute in input_element.attributes:
            if attribute.name == "checked":
                self.__checked = True
                break