from __future__ import annotations
import typing
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import systempal
    from aspose.words_foss.model.properties.builtindocumentproperties import BuiltInDocumentProperties
    from aspose.words_foss.model.properties.customdocumentproperties import CustomDocumentProperties
    from aspose.words_foss.model.loading.loadmode import LoadMode
else:
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    LoadMode = _lazy_import(globals(), 'LoadMode', 'aspose.words_foss.model.loading.loadmode', 'LoadMode')


class PlainTextDocument:
    @overload
    def __init__(self, fileName: str, /) -> None: ...
    @overload
    def __init__(self, fileName: str, loadOptions: LoadOptions, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], loadOptions: LoadOptions, /) -> None: ...
    def __init__(self, fileName: str | typing.IO[bytes], loadOptions: LoadOptions = ..., /) -> None:
        if loadOptions is ...:
            options = LoadOptions(LoadFormat.Auto, "", "")
        elif loadOptions is None:
            options = LoadOptions()
        else:
            options = loadOptions.clone()
        options.load_mode = LoadMode.RawText
        if isinstance(fileName, str):
            with systempal.open_stream_from_href(fileName) as stream:
                self.populate_data(Document(stream, options, True))
        else:
            self.populate_data(Document(fileName, options, True))

    @property
    def built_in_document_properties(self) -> BuiltInDocumentProperties:
        return self.__built_in_document_properties

    @property
    def custom_document_properties(self) -> CustomDocumentProperties:
        return self.__custom_properties

    def populate_data(self, container: Document) -> None:
        self.__text: str = container.get_text()
        self.__built_in_document_properties: BuiltInDocumentProperties = container.built_in_document_properties
        self.__custom_properties: CustomDocumentProperties = container.custom_document_properties

    @property
    def text(self) -> str:
        return self.__text


from inspect import getattr_static as _static

PlainTextDocument.__init__ = _api.keywords(_static(PlainTextDocument, '__init__'), False, [['fileName'], ['fileName', 'loadOptions'], ['stream'], ['stream', 'loadOptions']])
