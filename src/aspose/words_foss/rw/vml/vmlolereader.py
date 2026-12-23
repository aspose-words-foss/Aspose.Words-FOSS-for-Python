from __future__ import annotations
import base64
import binascii

from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import convertutil
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.rw.ole.ole2.objinfostream import ObjInfoStream
    from aspose.words_foss.rw.ole.ole2.ocxnamestream import OcxNameStream
    from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    convertutil = _lazy_import(globals(), 'convertutil', 'aspose.words_foss.model.document', 'convertutil')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NrxDocumentReaderBase = _lazy_import(globals(), 'NrxDocumentReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase', 'NrxDocumentReaderBase')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    ObjInfoStream = _lazy_import(globals(), 'ObjInfoStream', 'aspose.words_foss.rw.ole.ole2.objinfostream', 'ObjInfoStream')
    OcxNameStream = _lazy_import(globals(), 'OcxNameStream', 'aspose.words_foss.rw.ole.ole2.ocxnamestream', 'OcxNameStream')
    Ole2StreamBase = _lazy_import(globals(), 'Ole2StreamBase', 'aspose.words_foss.rw.ole.ole2.ole2streambase', 'Ole2StreamBase')
    OleObject = _lazy_import(globals(), 'OleObject', 'aspose.words_foss.model.drawing.ole.core.oleobject', 'OleObject')
    OoxmlObject = _lazy_import(globals(), 'OoxmlObject', 'aspose.words_foss.model.drawing.ole.core.ooxmlobject', 'OoxmlObject')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

__warning_message_format: str = "Import of element '{0}' is not supported upon reading OLE specific elements by Aspose.Words."


def read_docx_control(context: IVmlShapeReaderContext) -> Shape:
    name = ""
    fs = None
    shape_id = ""
    rel_id = ""

    reader = context.xml_reader

    while reader.move_to_next_attribute():
        value = reader.value
        local_name = reader.local_name

        if local_name == "id":
            rel_id = value
        elif local_name == "shapeid":
            shape_id = value
        elif local_name == "name":
            name = value
        else:
            raise ArgumentOutOfRangeException(local_name)

    shape = context.get_shape_by_id(shape_id)

    # WORDSNET-11823 If there is no shape with the specified in OLE control 'id', MS Word creates new one from the scratch.
    if shape is None:
        shape = Shape(context.document)
        shape.wrap_type = WrapType.Inline

    shape.set_shape_type(ShapeType.OleControl)

    # (DocxDocumentReaderBase)context
    docx_reader = context

    # Read XML wrapper for activeX.
    xml_part = docx_reader.fetch_part_by_name(context.get_relationship_target(rel_id))

    xml_part_reader = NrxXmlReader(xml_part.stream)
    persistence = xml_part_reader.read_attribute("persistence", None)
    clsid = xml_part_reader.read_attribute("classid", None)

    # ActiveX control can be saved in several ways specified by persistence option:
    #
    # 1) persistPropertyBag - control is serialized as XML data.
    # 2) persistStorage - control is serialized as structured storage.
    # 3) persistStream - "lightweight" version of persistStorage.
    # 4) persistStreamInit - never seen.
    if persistence == "persistPropertyBag":
        # Save whole XML serialization data as OoxmlObject.
        shape.ole_format.embedded_object = OoxmlObject(
            xml_part.stream, docxcontenttype.Control, name, clsid
        )
    elif persistence in ("persistStorage", "persistStream"):
        # Read control itself. target is always rId1.
        bin_part = docx_reader.fetch_part_by_name(xml_part.get_relationship_target("rId1"))

        if persistence == "persistStorage":
            # Data is structured storage and ready for Model.
            fs = FileSystem(bin_part.get_as_memory_stream())
        else:
            # convert persistStream into persistStorage: make structured storage, set read ClsId and add serialized binary data as stream with certain name.
            fs = FileSystem(clsid)
            fs.root.add(Ole2StreamBase.OcxDataStreamName, bin_part.get_as_memory_stream())

        # OleObject doesn't have name in Model and it is specified in OCXNAME stream.
        # In DOCX this stream might be skipped so we should add it to get uniform behavior with DOC format.
        ocx_name_stream = OcxNameStream(name)
        ocx_name_stream.write(fs.root)

        obj_info_stream = ObjInfoStream.default_control()
        obj_info_stream.write(fs.root)

        shape.ole_format.embedded_object = OleObject(shape.id, fs.root)
    elif persistence == "persistStreamInit":
        reader.ignore_element(
            WarningType.DataLoss,
            WarningSource.Shapes,
            __warning_message_format.format(reader.local_name),
        )
    else:
        raise InvalidOperationException("Invalid persistence value.")

    return shape


def read_ole_object(context: IVmlShapeReaderContext) -> None:
    #    <o:OLEObject Type="Embed" ProgID="Equation.3" ShapeID="_x0000_i1025" DrawAspect="Content" ObjectID="_1254857050" r:id="rId5" />
    is_link = False
    prog_id = None
    shape_id = None
    object_id = None
    moniker = ""  # WordML thing.
    is_auto_update = False
    is_ole_icon = False
    rel_id = None  # DOCX thing.

    reader = context.xml_reader
    while reader.move_to_next_attribute():
        local_name = reader.local_name

        if local_name == "Type":
            # Comparing without case just adds resiliency like for the DrawAspect fix.
            is_link = stringutil.equals_ignore_case(reader.value, "Link")
        elif local_name == "ProgID":
            prog_id = reader.value
        elif local_name == "ShapeID":
            shape_id = reader.value
        elif local_name == "DrawAspect":
            # WORDSNET-7946 DrawAspect is changed from Icon to Content. In fact the value is "icon" in the file,
            # this is incorrect according to the OOXML schema, but let's read it as MS Word does.
            is_ole_icon = stringutil.equals_ignore_case(reader.value, "Icon")
        elif local_name == "ObjectID":
            object_id = reader.value
        elif local_name == "Moniker":
            # WordML thing.
            moniker = reader.value
        elif local_name == "UpdateMode":
            # Comparing without case just adds resiliency like for the DrawAspect fix.
            is_auto_update = stringutil.equals_ignore_case(reader.value, "Always")
        elif local_name == "id":
            # DOCX thing.
            rel_id = reader.value
        else:
            reader.warn(
                WarningType.MinorFormattingLoss,
                WarningSource.Shapes,
                __warning_message_format.format(local_name),
            )

    shape = context.get_shape_by_id(shape_id)
    if shape is None:
        return

    shape.set_shape_type(ShapeType.OleObject)

    ole_format = shape.ole_format
    ole_format.auto_update = is_auto_update
    ole_format.set_ole_icon(is_ole_icon)
    if prog_id is not None:
        ole_format.prog_id = prog_id

    if is_link:
        # DOCX specific.
        if stringutil.has_chars(rel_id):
            moniker = context.get_relationship_target(rel_id)

        if stringutil.has_chars(moniker):
            moniker_parts = moniker.split("!", 1)
            ole_format.source_full_name = moniker_parts[0]

            if len(moniker_parts) > 1:
                ole_format.source_item = moniker_parts[1]
    else:
        # If relationship id is specified, this must be a DOCX file and we should use the relationship id.
        # Otherwise it is a WordML file and we need to use the object id to get the data.
        ooxml_context = context if isinstance(context, NrxDocumentReaderBase) else None
        effective_id = rel_id if stringutil.has_chars(rel_id) else object_id

        # WORDSNET-24477 Ignore embedded OLE objects according to settings.
        if ooxml_context is None or not ooxml_context.load_options.ignore_ole_data:
            embedded_object = context.get_embedded_object(effective_id)

            if embedded_object is not None:
                object_id_int = nrxxmlutil.try_parse_id(object_id)
                if object_id_int != -2147483648:  # int.MinValue
                    embedded_object.id = object_id_int

                ole_format.embedded_object = embedded_object

    # o:OLEObject
    while reader.read_child("OLEObject"):
        local_name = reader.local_name

        if local_name == "LinkType":
            ole_format.ole_link_type = vmlenum.vml_to_ole_link_type(reader.read_string())
        elif local_name == "LockedField":
            # RK When o:LockedField is present, but empty it means true.
            ole_format.is_locked = reader.read_bool_string(True)
        elif local_name in ("WordFieldCodes", "FieldCodes"):
            value = reader.read_string()
            if len(value) > 0:
                link_type_digit_char = value[len(value) - 1]
                if "0" <= link_type_digit_char <= "5":
                    ole_format.format_update_type = ord(link_type_digit_char) - ord("0")
            else:
                ole_format.format_update_type = 0
        else:
            reader.ignore_element(
                WarningType.MinorFormattingLoss,
                WarningSource.Shapes,
                __warning_message_format.format(local_name),
            )


def read_wml_control(context: IVmlShapeReaderContext) -> Shape:
    data = ""
    name = ""
    shape_id = ""
    w = ""
    h = ""
    classid = ""

    reader = context.xml_reader
    while reader.move_to_next_attribute():
        value = reader.value
        local_name = reader.local_name

        if local_name == "data":
            data = value
        elif local_name == "name":
            name = value
        elif local_name == "classid":
            classid = value
        elif local_name == "shapeid":
            shape_id = value
        elif local_name == "w":
            w = value
        elif local_name == "h":
            h = value
        elif local_name in ("id", "class"):
            # "id" is a duplication of "name"; "class" is always "shape". Ignore.
            pass
        else:
            # "align", "iPersistPropertyBag" and anything else: not in the model.
            reader.warn(
                WarningType.MinorFormattingLoss,
                WarningSource.Shapes,
                __warning_message_format.format(local_name),
            )

    shape = context.get_shape_by_id(shape_id)
    if shape is None:
        shape = Shape(context.document)
        shape.wrap_type = WrapType.Inline

    # The shape for this OCX might been read already as Image type.
    # But as we read OCX control for that shape now, we change its type to OleControl.
    shape.set_shape_type(ShapeType.OleControl)

    if stringutil.has_chars(w):
        shape.set_width_safe(convertutil.pixel_to_point(formatterpal.parse_double(w)))

    if stringutil.has_chars(h):
        shape.set_height_safe(convertutil.pixel_to_point(formatterpal.parse_double(h)))

    # RK In most cases "data" is an id, but in TestTobyHenderson6 ms.wml it is actually an OCXDATA stream.
    inline_data_header = "DATA:application/x-oleobject;BASE64,"
    fs = None
    if data.startswith(inline_data_header):
        data = data[len(inline_data_header):]
        try:
            ocx_data = list(base64.b64decode("".join(data.split()), validate=True))
        except binascii.Error:
            raise FormatException(
                "The input is not a valid Base-64 string as it contains a non-base 64 character, "
                "more than two padding characters, or an illegal character among the padding characters."
            ) from None

        clsid_prefix = "CLSID:"
        if classid.startswith(clsid_prefix):
            classid = classid[len(clsid_prefix):]

        empty_guid = "00000000-0000-0000-0000-000000000000"
        guid = classid if stringutil.has_chars(classid) else empty_guid
        fs = FileSystem(MemoryStorage(guid))
        fs.root.add(Ole2StreamBase.OcxDataStreamName, MemoryStream(ocx_data))
    else:
        # This is the most common case.
        bin_data = context.get_bin_data(data)
        if bin_data is not None:
            fs = FileSystem(MemoryStream(bin_data))

    if fs is not None:
        # Add some "standard" streams to the structured storage.
        ocx_name_stream = OcxNameStream(name)
        ocx_name_stream.write(fs.root)

        obj_info_stream = ObjInfoStream.default_control()
        obj_info_stream.write(fs.root)

        shape.ole_format.embedded_object = OleObject(shape.id, fs.root)

    return shape