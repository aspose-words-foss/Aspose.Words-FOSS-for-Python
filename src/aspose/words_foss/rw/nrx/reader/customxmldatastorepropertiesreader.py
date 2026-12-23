from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.warnings.warningutil import warn_unexpected
    from dotnet.encoding import streams
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    warn_unexpected = _lazy_import(globals(), 'warn_unexpected', 'aspose.words_foss.model.warnings.warningutil', 'warn_unexpected')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


def read(stream: typing.IO[bytes], customXmlPart: CustomXmlPart, warningCallback: IWarningCallback) -> None:
    # andrnosk: WORDSNET-6977 Check if stream is not empty.
    if streams.length(stream) == 0:
        return

    try:
        xmlReader = NrxXmlReader(stream)

        # Read attrs.
        while xmlReader.move_to_next_attribute():
            if xmlReader.local_name == "itemID":
                # The SPEC specifies this to be a GUID, but MS Word allows any string so we do the same.
                customXmlPart.id = xmlReader.value
            # Do nothing.

        # Read elements.
        xmlReader.move_to_element()
        while xmlReader.read_child("datastoreItem"):
            if xmlReader.local_name == "schemaRefs":
                read_schema_refs(xmlReader, customXmlPart)
            else:
                xmlReader.ignore_element()
    except Exception:
        # WORDSNET-10259 Resiliently catch any XML errors.
        warn_unexpected(warningCallback, WarningSource.Unknown, warningstrings.CustomXmlError)


def read_schema_ref(xmlReader: NrxXmlReader, customXmlPart: CustomXmlPart) -> None:
    while xmlReader.move_to_next_attribute():
        if xmlReader.local_name == "uri":
            customXmlPart.schemas.add(xmlReader.value)
        # Do nothing.


def read_schema_refs(xmlReader: NrxXmlReader, customXmlPart: CustomXmlPart) -> None:
    while xmlReader.read_child("schemaRefs"):
        if xmlReader.local_name == "schemaRef":
            read_schema_ref(xmlReader, customXmlPart)
        else:
            xmlReader.ignore_element()