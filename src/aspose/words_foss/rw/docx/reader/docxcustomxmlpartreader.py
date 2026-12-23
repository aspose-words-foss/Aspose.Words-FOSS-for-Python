from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader import customxmldatastorepropertiesreader
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.foundation.common import randomutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging import opccontenttype
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    customxmldatastorepropertiesreader = _lazy_import(globals(), 'customxmldatastorepropertiesreader', 'aspose.words_foss.rw.nrx.reader', 'customxmldatastorepropertiesreader')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    opccontenttype = _lazy_import(globals(), 'opccontenttype', 'aspose.foundation.opcpackaging', 'opccontenttype')
    CustomXmlPart = _lazy_import(globals(), 'CustomXmlPart', 'aspose.words_foss.model.markup.customxmlpart', 'CustomXmlPart')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def read(reader: DocxDocumentReader, warningCallback: IWarningCallback) -> None:
    # The main document part can have an implicit relationship to zero or more Custom XML Data Storage parts.
    documentPart = reader.document_part

    for rel in documentPart.rels:
        if rel.type_ == reader.rel_types.custom_xml:
            read_custom_xml_part(reader, documentPart.get_related_part_name(rel), warningCallback)


def read_custom_xml_part(reader: DocxDocumentReader, customXmlPartName: str, warningCallback: IWarningCallback) -> None:
    opcDataPart = reader.fetch_part_by_name(customXmlPartName)

    # Do not read DrawingML related XmlPart (ink) because it will be read
    # upon DrawingML reading (see DmlDrawingReader.ReadRId method)
    # The relationship type of the explicit relationship specified for this part is CustomXml
    # and that is why we have to avoid reading this as customXmlPart here.
    # Next condition includes this one, but leave it here for better code readability.
    if opcDataPart.content_type == docxcontenttype.InkML:
        return

    # WORDSNET-15911 All Custom XML Parts with content type which is not equals "application/xml"
    # have to be ignored according to MS Word behavior.
    if opcDataPart.content_type != opccontenttype.Xml:
        return

    # We don't need to preserve the content type because it is always application/xml.
    # We don't need to preserve the name because we auto generate it on write.
    # But we preserve the data of course.
    customXmlPart = CustomXmlPart()
    customXmlPart.data = streamutil.copy_stream_to_byte_array(opcDataPart.stream)

    # Read the related Custom XML Data Storage Properties Part.
    opcPropsPart = reader.get_part_by_relationship_type(opcDataPart, reader.rel_types.custom_xml_properties)

    # If Custom XML Data does not have a corresponding Custom XML Data Properties part it is an invalid document I suppose.
    # In this case let's just skip this data part.
    # AM. We should read such parts anyway. See WORDSNET-3913
    if opcPropsPart is None:
        # andrnosk: WORDSNET-6369 Make sure warningCallback is not null.
        if warningCallback is not None:
            # Issue warning and read part without properties.
            warningCallback.warning(
                WarningInfo(
                    WarningType.DataLoss,
                    WarningSource.Docx,
                    f"Custom XML part properties are missed for {customXmlPartName}.",
                )
            )

        # WORDSNET-28700 Assign unique Id for orphan parts.
        customXmlPart.id = randomutil.new_guid()
    else:
        # Read properties.
        customxmldatastorepropertiesreader.read(opcPropsPart.stream, customXmlPart, warningCallback)

    # Finally add the custom xml part to the model.
    reader.document.custom_xml_parts.add(customXmlPart)