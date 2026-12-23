from __future__ import annotations
import os
import uuid
from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.common import fileformatcore
    from aspose.foundation.images import imageutil
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.subdocument import SubDocument
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    OpcPackageBase = _lazy_import(globals(), 'OpcPackageBase', 'aspose.foundation.opcpackaging.opcpackagebase', 'OpcPackageBase')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase


class DocxDocumentWriterBase_partial_part_10:
    def add_external_ole_object_relationship(self, dest: str) -> str:
        return self._DocxDocumentWriterBase__builder.part.rels.add(
            self.rel_types.ole_object, dest, True)

    def add_hyperlink_relationship(self, dest: str) -> str:
        return self._DocxDocumentWriterBase__builder.part.rels.add(
            self.rel_types.hyperlink, dest, not uriutil.is_sub_address_only(dest))

    @staticmethod
    def create_image_part(imageType: FileFormat, bytesToWrite: list[int], partFileNameWithoutExt: str) -> OpcPackagePart:
        image_content_type = fileformatcore.to_content_type(imageType)

        # Placed here to avoid write unknown content type for other than image document parts.
        if not stringutil.has_chars(image_content_type):
            image_content_type = "image/unknown"

        image_ext = fileformatcore.to_ext(imageType)
        if not stringutil.has_chars(image_ext):
            image_ext = "bin"

        if imageType in (
            FileFormat.Bmp,
            FileFormat.Gif,
            FileFormat.Png,
            FileFormat.Jpeg,
            FileFormat.Emf,
            FileFormat.Wmf,
            FileFormat.WebP,
            FileFormat.Ico,
            FileFormat.Tiff,
            FileFormat.Svg,
            FileFormat.Pdf,
            FileFormat.Mov,
            FileFormat.Unknown,
        ):
            pass
        elif imageType == FileFormat.Pict:
            image_ext = "pcz"
            image_content_type = docxcontenttype.ImagePictCompressed
        else:
            raise InvalidOperationException("Unrecognized image type encountered during DOCX export.")

        image_part_name = partFileNameWithoutExt + "." + image_ext

        part = OpcPackagePart(image_part_name, image_content_type)
        streams.write(part.stream, bytesToWrite, 0, len(bytesToWrite))

        return part

    @property
    def docx_namespaces(self) -> DocxNamespaces:
        return self._DocxDocumentWriterBase__writer.docx_namespaces

    @property
    def rel_types(self) -> DocxRelationshipTypes:
        return self._DocxDocumentWriterBase__writer.rel_types

    def visit_sub_document(self, subDocument: SubDocument) -> VisitorAction:
        doc_part = self.package.get_part_by_relationship_type(None, self.rel_types.office_document)
        rel_id = doc_part.rels.add(
            self.rel_types.sub_document, uriutil.escape_href(subDocument.file_name), True)
        self._DocxDocumentWriterBase__builder.write_relationship_id("w:subDoc", rel_id)

        return VisitorAction.Continue

    def write_image_bin_data(self, imageBytes: list[int]) -> str:
        if isinstance(imageBytes, (bytes, bytearray, memoryview)):
            imageBytes = list(imageBytes)
        image_part_name = self._DocxDocumentWriterBase__writer.get_image_part_name(imageBytes)
        if not stringutil.has_chars(image_part_name):
            image_type = imageutil.get_image_type(imageBytes)

            # WORDSNET-13400 Try DIB image.
            if image_type == FileFormat.Unknown and imageutil.is_dib(imageBytes):
                reader = BinaryReader(MemoryStream(imageBytes))
                imageBytes = imageutil.prepend_bmp_header(reader, len(imageBytes))
                image_type = FileFormat.Bmp
            elif image_type == FileFormat.Pict:
                imageBytes = vmlutil.pack_pict_image(imageBytes)

            # RK This is by design. Images for both main document and glossary are stored in one place.
            part_file_name_without_ext = "/word/media/image" + str(
                self.get_next_embedded_part_number(self.rel_types.image))
            part = self.create_image_part(image_type, imageBytes, part_file_name_without_ext)
            self.package.parts.add(part)

            image_part_name = part.name
            self._DocxDocumentWriterBase__writer.add_image_bytes(imageBytes, image_part_name)

        return self._DocxDocumentWriterBase__builder.part.rels.add(
            self.rel_types.image, image_part_name, False)

    def write_image_link(self, link: str) -> str:
        return self._DocxDocumentWriterBase__builder.part.rels.add(
            self.rel_types.image, uriutil.escape_href(link), True)

    @staticmethod
    def write_unparsed_rels(oldPart: OpcPackagePart, oldRelatedParts: dict[str, OpcPackagePart], newPart: OpcPackagePart, writer: "DocxDocumentWriterBase") -> None:
        # This all is actually quite a crude hack to preserve all the theme related parts that
        # were specified in the original DOCX. It is a hack because we do not parse the theme XML.
        for rel in oldPart.rels:
            if rel.is_external:
                # For external relationships, it is easy, just use all the values from the relationship
                # to add a relationship. There is no part to copy.
                newPart.rels.add(rel.id, rel.type_, rel.target, rel.is_external)
            else:
                # For internal relationships, it is a bit more tricky.
                # We need to add a part using the same relId, but we need to watch out and not override
                # any existing part names with the same name.
                absolute_part_name = newPart.get_related_part_name(rel)
                if writer.package.get_part_by_name(absolute_part_name) is not None:
                    # A part with this name already exists (say image1.jpeg that was written by
                    # the document writing code). We adjust our part name so it is unique.
                    root, ext = os.path.splitext(absolute_part_name)
                    absolute_part_name = root + "." + str(uuid.uuid4()) + ext

                # This is the part that was in the original DOCX.
                old_related_part = dictionaryextension.get_value_or_null(oldRelatedParts, rel.id)
                relative_part_name = OpcPackageBase.make_relative(newPart.name, absolute_part_name)

                if old_related_part is not None:
                    # This is the new part.
                    new_related_part = OpcPackagePart(absolute_part_name, old_related_part.content_type)
                    new_related_part.stream = old_related_part.stream
                    writer.package.parts.add(new_related_part)
                else:
                    # Looks like relation defined, but the part is missing.
                    relative_part_name = "NULL"

                newPart.rels.add(rel.id, rel.type_, relative_part_name, rel.is_external)