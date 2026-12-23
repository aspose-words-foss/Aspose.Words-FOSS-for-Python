from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.xml import XmlNodeType
    from dotnet.xml import XmlTextReader
else:
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxinlinereaderbase import NrxInlineReaderBase


class NrxHyperlinkReaderBase:
    def __init__(self) -> None:
        self._inline_reader: NrxInlineReaderBase = None

    def move_to_next_element(self, reader: XmlTextReader, parentName: str, parentDepth: int) -> bool:
        reader.move_to_element()

        while reader.read():
            node_type = reader.node_type
            if node_type == XmlNodeType.Element:
                # Found an element, return it to the caller.
                return True
            if node_type == XmlNodeType.EndElement:
                # If reached the end of the parent element, signal the caller to stop.
                if (reader.local_name == parentName) and (reader.depth == parentDepth):
                    return False
            # Any other node: keep reading.

        # End of file.
        return False

    def read(self, reader: NrxDocumentReaderBase) -> None:
        raise NotImplementedError

    def read_children(self, reader: NrxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader
        xml_reader.move_to_element()

        tag_name = xml_reader.local_name
        parent_depth = xml_reader.underlying_reader.depth
        underlying_reader = xml_reader.underlying_reader

        while True:
            has_more_children = xml_reader.read_child(tag_name)

            # WORDSNET-22087 Do not stop reading children when occurs child with same name as parent.
            # Hyperlink may contain nested "hlink"/"hyperlink" elements for WML/DOCX format.
            if not has_more_children:
                if underlying_reader.depth == parent_depth:
                    break

                if not self.move_to_next_element(underlying_reader, tag_name, parent_depth):
                    break

            self._inline_reader.read_child(reader)

    def set_inline_reader(self, reader: NrxInlineReaderBase) -> None:
        self._inline_reader = reader