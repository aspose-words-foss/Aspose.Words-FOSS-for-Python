from __future__ import annotations
from aspose.words_foss.rw.officecrypto.opcsignaturewriterbase import OpcSignatureWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging import opccontenttype
    from aspose.foundation.opcpackaging import opcrelswriter
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.rw.officecrypto.c14transform import C14Transform
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.rw.officecrypto.reference import Reference
    from aspose.words_foss.rw.officecrypto.referencecollection import ReferenceCollection
    from aspose.words_foss.rw.officecrypto.relationshiptransform import RelationshipTransform
    from aspose.words_foss.rw.officecrypto.transform import Transform
    from aspose.words_foss.rw.officecrypto.xmldsigsignerooxml import XmlDsigSignerOoxml
else:
    opccontenttype = _lazy_import(globals(), 'opccontenttype', 'aspose.foundation.opcpackaging', 'opccontenttype')
    opcrelswriter = _lazy_import(globals(), 'opcrelswriter', 'aspose.foundation.opcpackaging', 'opcrelswriter')
    OpcPackage = _lazy_import(globals(), 'OpcPackage', 'aspose.foundation.opcpackaging.opcpackage', 'OpcPackage')
    C14Transform = _lazy_import(globals(), 'C14Transform', 'aspose.words_foss.rw.officecrypto.c14transform', 'C14Transform')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    Reference = _lazy_import(globals(), 'Reference', 'aspose.words_foss.rw.officecrypto.reference', 'Reference')
    RelationshipTransform = _lazy_import(globals(), 'RelationshipTransform', 'aspose.words_foss.rw.officecrypto.relationshiptransform', 'RelationshipTransform')
    Transform = _lazy_import(globals(), 'Transform', 'aspose.words_foss.rw.officecrypto.transform', 'Transform')
    XmlDsigSignerOoxml = _lazy_import(globals(), 'XmlDsigSignerOoxml', 'aspose.words_foss.rw.officecrypto.xmldsigsignerooxml', 'XmlDsigSignerOoxml')


class OpcSignatureWriterDocx(OpcSignatureWriterBase):
    __exclude_names: list[str]

    @classmethod
    def _static_init(cls) -> None:
        cls.__exclude_names = [
            OpcPackage.ContentTypesPartName,
            "/docProps/app.xml",
            "/docProps/core.xml",
        ]

    def __init__(self, package: OpcPackage) -> None:
        super().__init__(package, True)

    def add_relationship_reference(self, package: OpcPackage, part: OpcPackagePart, references: ReferenceCollection) -> None:
        rels_uri = opcrelswriter.get_rels_uri("" if part is None else part.name)

        r = Reference(rels_uri, opccontenttype.Relationships)
        references.add(r)

        # Apply RelationshipTransform.
        transform = Transform.create(RelationshipTransform.Algorithm)
        r.transform_collection.add(transform)

        # Loop through package.Rels or part.Rels
        rels = package.rels if part is None else part.rels
        for rel in rels:
            # Filter external relationships.
            if rel.is_external:
                # WORDSNET-27977 Word adds all references to transform, even if it is external.
                transform.add_relationship_reference(rel.id)
            else:
                related_part = (
                    package.get_part_by_name("/" + (rel.target or ""))
                    if part is None
                    else package.get_part_by_name(part.get_related_part_name(rel))
                )

                # Filter excluded parts.
                if not self.is_excluded_part(related_part):
                    transform.add_relationship_reference(rel.id)

        # Apply C14nTransform.
        r.transform_collection.add(Transform.create(C14Transform.Algorithm))

    def get_certificate_part_name(self, package: OpcPackage) -> str:
        raise NotImplementedException("Should not be called.")

    def get_signature_origin_part_name(self) -> str:
        return "/_xmlsignatures/origin.sigs"

    def get_signature_part_name(self, package: OpcPackage) -> str:
        # Do this in straight way.
        i = 1
        while package.get_part_by_name(f"/_xmlsignatures/sig{i}.xml") is not None:
            i += 1

        return f"sig{i}.xml"

    def get_signature_stream(self, refs: ReferenceCollection, signature: DigitalSignature) -> MemoryStream:
        xml_dsig_writer = XmlDsigSignerOoxml()
        return xml_dsig_writer.get_signature(refs, signature)

    def is_excluded_part(self, part: OpcPackagePart) -> bool:
        if part.name in OpcSignatureWriterDocx.__exclude_names:
            return True

        if "/[trash]" in part.name:
            return True

        if (part.content_type == opccontenttype.DigitalSignature) or (
            part.content_type == opccontenttype.DigitalSignatureOrigin
        ):
            return True

        return False


OpcSignatureWriterDocx._static_init()