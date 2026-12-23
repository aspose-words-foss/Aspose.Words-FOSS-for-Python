from __future__ import annotations

import base64
import typing
from typing import overload

from dotnet.exceptions import FormatException
from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutilpal
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import StreamReader
    from dotnet.encoding import StreamWriter
    from dotnet.encoding import streams
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
else:
    stringutilpal = _lazy_import(globals(), 'stringutilpal', 'aspose.foundation.base', 'stringutilpal')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    StreamWriter = _lazy_import(globals(), 'StreamWriter', 'dotnet.encoding', 'StreamWriter')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')


def _from_base64_string(text: str) -> bytes:
    # Convert.FromBase64String skips white space; the rest must be base-64 text.
    digits = ''.join(ch for ch in text if ch not in ' \t\r\n')
    if len(digits) % 4 != 0:
        raise FormatException("Invalid length for a Base-64 char array or string.")
    try:
        return base64.b64decode(digits, validate=True)
    except ValueError:
        raise FormatException(
            "The input is not a valid Base-64 string as it contains a non-base 64 "
            "character, more than two padding characters, or an illegal character "
            "among the padding characters."
        ) from None


class OpcFlatPackage(OpcPackageBase):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, filename: str, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    def __init__(self, filename: str | typing.IO[bytes] = ..., /) -> None:
        super().__init__()
        if filename is ...:
            return
        if isinstance(filename, str):
            with open(filename, 'rb') as stream:
                self.load_core(stream)
        else:
            self.load_core(filename)

    @staticmethod
    def get_xml_string(xmlStringStream: typing.IO[bytes]) -> str:
        opening = "<?xml"
        ending = "?>"
        not_found = -1

        xml_string = StreamReader(xmlStringStream).read_to_end()

        opening_pos = xml_string.find(opening)
        if opening_pos == not_found:
            return xml_string

        ending_pos = xml_string.find(ending, opening_pos + len(opening))
        if ending_pos == not_found:
            return xml_string

        # Remove the XML definition from the beginning of the XML string.
        # If the output XML document contains few XML definitions, it will be invalid.
        return xml_string[ending_pos + len(ending):]

    def load_core(self, stream: typing.IO[bytes]) -> None:
        self.load_parts(stream)
        self.load_relationships()

    def load_parts(self, stream: typing.IO[bytes]) -> None:
        flat_opc_reader = AnyXmlReader(stream)
        while flat_opc_reader.read_child("package"):
            # Child elements of package should be part elements.
            # If some other element is encountered, just ignore it.
            if flat_opc_reader.local_name != "part":
                flat_opc_reader.ignore_element()
                continue

            part = self.read_flat_opc_package_part(flat_opc_reader)
            self.parts.add(part)

    @staticmethod
    def read_flat_opc_package_part(flatOpcReader: AnyXmlReader) -> OpcPackagePart:
        # Read name and content type attributes.
        part_name = flatOpcReader.read_attribute("name", "")
        content_type = flatOpcReader.read_attribute("contentType", "")

        # Read compression attribute, it is present only when part contains binary data.
        # It is not used yet. I am not sure whether it is needed at all.
        flatOpcReader.read_attribute("compression", "store")

        part = OpcPackagePart(part_name, content_type)

        # Read part data. It can be XML data or binary data.
        flatOpcReader.read_child("part")
        local_name = flatOpcReader.local_name
        if local_name == "xmlData":
            xml_data_writer = StreamWriter(part.stream)
            flatOpcReader.read_child("xmlData")
            xml_data_writer.write(flatOpcReader.read_outer_xml())
            xml_data_writer.flush()
        elif local_name == "binaryData":
            base64_text = flatOpcReader.read_string()
            try:
                bin_data = _from_base64_string(base64_text)
            except FormatException:
                # WORDSNET-27250 Invalid Base64 string, invalid spaces and length.
                base64_text = base64_text.replace(" ", "")

                if len(base64_text) % 4 == 1:
                    if len(base64_text) == 1:
                        # One character cannot be cut back to a whole group; .NET's Substring throws here.
                        raise FormatException("Invalid length for a Base-64 char array or string.") from None
                    base64_text = base64_text[0:len(base64_text) - 3]
                elif len(base64_text) % 4 != 0:
                    base64_text = stringutilpal.pad_right(
                        base64_text, len(base64_text) + (4 - len(base64_text) % 4), '=')

                bin_data = _from_base64_string(base64_text)

            streams.write(part.stream, bin_data, 0, len(bin_data))
        else:
            # Ignore.
            pass

        part.stream.seek(0)

        return part

    def save(self, stream: typing.IO[bytes]) -> None:
        xml_builder = AnyXmlBuilder(stream, True)

        xml_builder.start_document(True)
        xml_builder.write_processing_instruction("mso-application", 'progid="Word.Document"')

        # Start document's root element - package.
        xml_builder.start_element("pkg:package")
        xml_builder.write_attribute_string("xmlns:pkg", "http://schemas.microsoft.com/office/2006/xmlPackage")

        for part in self.parts:
            part.stream.seek(0)

            xml_builder.start_element("pkg:part")
            xml_builder.write_attribute_string("pkg:name", part.name)
            xml_builder.write_attribute_string("pkg:contentType", part.content_type)

            # Package parts whose ContentType does not end with "xml" are binary data.
            if not part.content_type.endswith("xml"):
                # If we write binaryData, we should also add compression attribute.
                xml_builder.write_attribute_string("pkg:compression", "store")

                xml_builder.start_element("pkg:binaryData")
                xml_builder.write_base_64(part.stream)
                xml_builder.end_element()
            else:
                xml_builder.start_element("pkg:xmlData")
                xml_builder.write_raw(self.get_xml_string(part.stream))
                xml_builder.end_element()
            xml_builder.end_element()

        xml_builder.end_document()