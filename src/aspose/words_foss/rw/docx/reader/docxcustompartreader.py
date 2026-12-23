from __future__ import annotations
from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging import opcrelationshiptype
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcrelationship import OpcRelationship
    from aspose.foundation.opcpackaging.opcrelationshipcollection import OpcRelationshipCollection
    from aspose.words_foss.model.markup.custompart import CustomPart
    from aspose.words_foss.model.markup.custompartcollection import CustomPartCollection
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    opcrelationshiptype = _lazy_import(globals(), 'opcrelationshiptype', 'aspose.foundation.opcpackaging', 'opcrelationshiptype')
    OpcPackageBase = _lazy_import(globals(), 'OpcPackageBase', 'aspose.foundation.opcpackaging.opcpackagebase', 'OpcPackageBase')
    CustomPart = _lazy_import(globals(), 'CustomPart', 'aspose.words_foss.model.markup.custompart', 'CustomPart')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')


__standard_package_rel_types: HashSetGeneric[str] = HashSetGeneric()


def _static_init() -> None:
    # Standard relationship types defined for an transition OOXML package.
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.OfficeDocument, False))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.CoreProperties, False))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.CustomProperties, False))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.ExtendedProperties, False))
    __standard_package_rel_types.add(opcrelationshiptype.DigitalSignatureOrigin)
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.Thumbnail, False))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.WebExtensionTaskPanes, False))

    # Standard relationship types defined for an strict OOXML package.
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.OfficeDocument, True))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.CoreProperties, True))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.CustomProperties, True))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.ExtendedProperties, True))
    __standard_package_rel_types.add(opcrelationshiptype.DigitalSignatureOrigin)
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.Thumbnail, True))
    __standard_package_rel_types.add(DocxRelationshipTypes.get_type(DocxRelationshipType.WebExtensionTaskPanes, True))


def read(rels: OpcRelationshipCollection, package: OpcPackageBase, customParts: CustomPartCollection) -> None:
    for rel in rels:
        # Any part can have unknown relationships, but at the moment we load only custom parts related to the package. It is enough.
        if __standard_package_rel_types.contains(rel.type_):
            continue

        part = read_custom_part(rel, rels.part_name, package, customParts)
        if part is not None:
            customParts.add(part)


def read_custom_part(rel: OpcRelationship, parentPartName: str, package: OpcPackageBase, customParts: CustomPartCollection) -> CustomPart:
    customPart = CustomPart()

    customPart.original_id = rel.id
    customPart.relationship_type = rel.type_
    customPart.is_external = rel.is_external

    if rel.is_external:
        customPart.name = rel.target
    else:
        opcPart = package.get_part_by_name(OpcPackageBase.make_absolute(parentPartName, rel.target))
        # If we cannot find the related part, ignore this relationship.
        if opcPart is None:
            return None

        customPart.name = opcPart.name
        customPart.content_type = opcPart.content_type
        customPart.data = streamutil.copy_stream_to_byte_array(opcPart.stream)

        # WORDSNET-10389 Custom parts can has relationships with another parts recursively.
        if opcPart.rels is not None:
            for childRel in opcPart.rels:
                childPart = read_custom_part(childRel, customPart.name, package, customParts)
                if childPart is not None:
                    customParts.add(childPart)

    customPart.parent_part_name = parentPartName

    return customPart


_static_init()