from __future__ import annotations
from aspose.foundation.base import debug
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.ss.filesystem import FileSystem
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    OoxmlObject = _lazy_import(globals(), 'OoxmlObject', 'aspose.words_foss.model.drawing.ole.core.ooxmlobject', 'OoxmlObject')


class DocxDocumentWriterBase_partial_part_11:
    def write_binary_control(self, shape: ShapeBase, xmlPart: OpcPackagePart, partNumber: int) -> str:
        embedded_object = shape.embedded_object
        ole_object = embedded_object.get_ole_object()

        fs = FileSystem(ole_object.data)

        xmlPart.rels.add("rId1", self.rel_types.control_binary, "activeX{0}.bin".format(partNumber), False)

        # The XML control part is always the same, so it is written from a constant string.
        xml = self._DocxDocumentWriterBase__control_xml_part_content.format(
            fs.root.clsid.upper(),
            self.docx_namespaces.active_x,
            self.docx_namespaces.relationships,
        )
        xml_bytes = Encoding.UTF8.get_bytes(xml)
        streams.write(xmlPart.stream, xml_bytes, 0, len(xml_bytes))

        bin_part = self.package.create_child_part(
            xmlPart,
            "/word/activeX/activeX{0}.bin".format(partNumber),
            docxcontenttype.ControlBinary,
            self.rel_types.control_binary,
        )

        fs.save(bin_part.stream)
        bin_part.stream.seek(0)

        # WORDSNET-11823: if the name of the shape was explicitly set, it is the name of this OLE control.
        name = shape.name if stringutil.has_chars(shape.name) else embedded_object.get_name()

        # WORDSNET-18020: generate a default name of the OLE control if none is specified.
        return name if stringutil.has_chars(name) else "OleControl {0}".format(shape.id)

    def write_embedded_ole_object(self, oleFormat: OleFormat) -> None:
        part = self.create_embedded_object_part(oleFormat, "oleObject", self.rel_types.ole_object)
        fs = FileSystem(oleFormat.ole_object.data)
        fs.save(part.stream)

    def write_embedded_ooxml_object(self, oleFormat: OleFormat) -> None:
        part = self.create_embedded_object_part(oleFormat, "ooxmlPackage", self.rel_types.package)

        # WORDSNET-7678: the stream is copied before it is given to the part, so that two or more
        # parts never reference the same stream (for example upon appending documents).
        oleFormat.ooxml_object.stream.seek(0)
        streamutil.copy_stream(oleFormat.ooxml_object.stream, part.stream)
        part.stream.seek(0)

    def write_ole_control(self, shape: Shape) -> None:

        self._DocxDocumentWriterBase__builder.start_element("w:control")

        part_number = self.get_next_embedded_part_number(self.rel_types.control)

        xml_part, xml_rel_id = self.package.create_child_part(
            self._DocxDocumentWriterBase__builder.part,
            "/word/activeX/activeX{0}.xml".format(part_number),
            docxcontenttype.Control,
            self.rel_types.control, None
        )

        # It can be either an OOXML object or an OLE object, or one of their parsed versions of OleControl type.
        if shape.is_ooxml_control:
            name = self.write_ooxml_control(shape, xml_part)
        else:
            name = self.write_binary_control(shape, xml_part, part_number)

        # Write all attributes and close the tag.
        self._DocxDocumentWriterBase__builder.write_attribute("r:id", xml_rel_id)
        self._DocxDocumentWriterBase__builder.write_attribute_string("w:name", name)
        self._DocxDocumentWriterBase__builder.write_attribute_string(
            "w:shapeid", nrxxmlutil.get_shape_id(shape)
        )
        self._DocxDocumentWriterBase__builder.end_element("w:control")

    def write_ole_object(self, shape: Shape) -> None:

        ole_format = shape.ole_format

        self._DocxDocumentWriterBase__builder.start_element("o:OLEObject")

        self._DocxDocumentWriterBase__builder.write_attribute(
            "Type", "Embed" if ole_format.need_embedded_part else "Link"
        )
        self._DocxDocumentWriterBase__builder.write_attribute("ProgID", ole_format.prog_id)
        self._DocxDocumentWriterBase__builder.write_attribute(
            "ShapeID", vmlutil.get_ole_object_shape_id(shape)
        )
        self._DocxDocumentWriterBase__builder.write_attribute(
            "DrawAspect", "Icon" if ole_format.ole_icon else "Content"
        )

        if not ole_format.need_embedded_part:
            # Write a link to the object.
            if stringutil.has_chars(ole_format.source_item):
                source_full_name = ole_format.source_full_name
                full_name = "" if source_full_name is None else source_full_name
                moniker = full_name + "!" + ole_format.source_item
            else:
                moniker = ole_format.source_full_name

            rel_id = self._DocxDocumentWriterBase__builder.part.rels.add(
                self.rel_types.ole_object, moniker, True
            )
            self._DocxDocumentWriterBase__builder.write_attribute("r:id", rel_id)

            self._DocxDocumentWriterBase__builder.write_attribute(
                "UpdateMode", "Always" if ole_format.auto_update else "OnCall"
            )

            self._DocxDocumentWriterBase__builder.write_element(
                "o:LinkType", vmlenum.ole_link_type_to_vml(ole_format.ole_link_type)
            )

            self._DocxDocumentWriterBase__builder.write_val_if_true("o:LockedField", ole_format.is_locked)

            # In WordML this is o:WordFieldCodes.
            self._DocxDocumentWriterBase__builder.write_element(
                "o:FieldCodes", "\\f " + str(ole_format.format_update_type)
            )
        else:
            # Write an embedded OLE or OOXML object.
            self._DocxDocumentWriterBase__builder.write_attribute(
                "ObjectID", oleutil.get_ms_word_id(ole_format.embedded_object)
            )

            if ole_format.ole_object is not None:
                self.write_embedded_ole_object(ole_format)
            elif ole_format.ooxml_object is not None:
                self.write_embedded_ooxml_object(ole_format)

        self._DocxDocumentWriterBase__builder.end_element("o:OLEObject")

    @staticmethod
    def write_ooxml_control(shape: ShapeBase, xmlPart: OpcPackagePart) -> str:
        embedded_object = shape.embedded_object
        ooxml_object = embedded_object if isinstance(embedded_object, OoxmlObject) else None

        ooxml_object.stream.seek(0)
        streamutil.copy_stream(ooxml_object.stream, xmlPart.stream)

        return ooxml_object.get_name()