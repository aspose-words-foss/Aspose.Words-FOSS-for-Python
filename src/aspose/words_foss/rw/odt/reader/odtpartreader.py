import typing

from aspose.foundation.xml.anyxmlreader import AnyXmlReader


class OdtPartReader(AnyXmlReader):
    def __init__(self, partStream: typing.IO[bytes]) -> None:
        super().__init__(partStream)