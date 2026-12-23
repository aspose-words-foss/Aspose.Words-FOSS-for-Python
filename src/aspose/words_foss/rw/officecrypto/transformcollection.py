from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.officecrypto.transform import Transform
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Transform = _lazy_import(globals(), 'Transform', 'aspose.words_foss.rw.officecrypto.transform', 'Transform')


class TransformCollection:
    def __init__(self) -> None:
        self.__items: list[Transform] = []

    def add(self, transform: Transform) -> None:
        self.__items.append(transform)

    def apply(self, data: MemoryStream) -> MemoryStream:
        for transform in self.__items:
            data = transform.apply(data)
        return data

    def get_enumerator(self) -> Iterator[Transform]:
        return iter(self.__items)

    def __iter__(self):
        return iter(self.get_enumerator())

    def read(self, reader: AnyXmlReader) -> None:
        while reader.read_child("Transforms"):
            if reader.local_name == "Transform":
                self.add(Transform.create(reader))
            else:
                raise InvalidOperationException("")

    def write(self, writer: AnyXmlBuilder) -> None:
        if len(self.__items) == 0:
            return
        writer.start_element("Transforms")
        for transform in self.__items:
            transform.write(writer)
        writer.end_element("Transforms")