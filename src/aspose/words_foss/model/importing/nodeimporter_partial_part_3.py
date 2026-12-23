from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.model.markup.customxmlpartcollection import CustomXmlPartCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.markup.sdt.sdtplaceholdermanager import SdtPlaceholderManager
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    GlossaryDocument = _lazy_import(globals(), 'GlossaryDocument', 'aspose.words_foss.model.buildingblocks.glossarydocument', 'GlossaryDocument')
    SdtPlaceholderManager = _lazy_import(globals(), 'SdtPlaceholderManager', 'aspose.words_foss.model.markup.sdt.sdtplaceholdermanager', 'SdtPlaceholderManager')


class NodeImporter_partial_part_3:
    @staticmethod
    def contains_id(collection: CustomXmlPartCollection, id: str) -> bool:
        for part in collection:
            if part.id == id:
                return True
        return False

    @staticmethod
    def get_or_create_glossary_document(doc: DocumentBase) -> GlossaryDocument:
        document_glossary = doc if doc.node_type == NodeType.GlossaryDocument else doc.glossary_document
        if document_glossary is None:
            target_doc: Document = doc
            target_doc.glossary_document = GlossaryDocument()
            document_glossary = target_doc.glossary_document

        return document_glossary

    def handle_custom_xml_parts(self, sdt: StructuredDocumentTag) -> None:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        context = self._NodeImporter__context
        if sdt.xml_mapping.is_empty or not stringutil.has_chars(sdt.xml_mapping.store_item_id):
            return

        dst_collection = context.dst_doc.fetch_document_or_glossary_main().custom_xml_parts
        if self.contains_id(dst_collection, sdt.xml_mapping.store_item_id):
            return

        # Finding the CustomXmlParts with proper structure.
        xml_parts = NodeImporter.get_xml_parts_with_matching_xml_mapping(dst_collection, sdt.xml_mapping)

        # Changing the StoreItemId for the only CustomXmlPart without FlatOPC inside.
        if (
            xml_parts is not None
            and len(xml_parts) == 1
            and not NodeImporter.contains_flat_opc(xml_parts[0], sdt.xml_mapping)
        ):
            sdt.xml_mapping.store_item_id = xml_parts[0].id
            return

        # Otherwise, copying the CustomXmlPart with proper structure and corresponding StoreItemId.
        src_collection = context.src_doc.fetch_document_or_glossary_main().custom_xml_parts
        for src_part in NodeImporter.get_xml_parts_with_matching_xml_mapping(src_collection, sdt.xml_mapping):
            if src_part is src_collection.get_by_id(sdt.xml_mapping.store_item_id):
                dst_collection.add(src_part.clone())
                break

    def import_citation_sources(self) -> None:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        context = self._NodeImporter__context
        src_xml_parts = context.src_doc.fetch_document_or_glossary_main().custom_xml_parts
        src_sources = src_xml_parts.get_citation_sources()
        if src_sources is None:
            return

        dst_xml_parts = context.dst_doc.fetch_document_or_glossary_main().custom_xml_parts
        dst_sources = dst_xml_parts.get_citation_sources()
        if dst_sources is not None:
            NodeImporter.append_citations(dst_sources, src_sources)
            return

        if not NodeImporter.is_empty_citation_collection(src_sources):
            dst_xml_parts.add(src_sources.clone())

    @staticmethod
    def import_placeholder_if_needed(dstSdt: StructuredDocumentTag, placeholderReference: BuildingBlock) -> None:
        if placeholderReference is not None:
            dst_document_glossary = NodeImporter_partial_part_3.get_or_create_glossary_document(dstSdt.document)

            if NodeImporter_partial_part_3.is_import_placeholder(dst_document_glossary, placeholderReference):
                dst_building_block = dst_document_glossary.import_node(placeholderReference, True)
                dst_document_glossary.append_child(dst_building_block)
                dstSdt.update_placeholder_reference(True)
            else:
                dstSdt.update_placeholder_reference(True)

    def import_structured_document_tag_range(self, srcSdtRange: Node, dstSdtRange: Node) -> None:
        context = self._NodeImporter__context
        if srcSdtRange.node_type == NodeType.StructuredDocumentTagRangeStart:
            src_range_start = srcSdtRange
            dst_range_start = dstSdtRange

            dst_range_start.internal_sdt = src_range_start.internal_sdt.clone(False)

            dst_range_start.set_id(dst_range_start.internal_sdt.id)
            # FIX 25758. Check whether this StructuredDocumentTagRangeStart has already been imported before.
            if context.imported_sdt_ids.contains_key(src_range_start.id):
                context.imported_sdt_ids.remove(src_range_start.id)

            context.imported_sdt_ids.add(src_range_start.id, dst_range_start.id)

            self.handle_custom_xml_parts(dst_range_start.internal_sdt)
        else:
            src_range_end = srcSdtRange
            dst_range_end = dstSdtRange

            new_id = (
                context.imported_sdt_ids[src_range_end.id]
                if context.imported_sdt_ids.contains_key(src_range_end.id)
                else src_range_end.id
            )

            dst_range_end.set_id_internal(new_id)

    @staticmethod
    def is_import_placeholder(glossary: GlossaryDocument, placeholderReference: BuildingBlock) -> bool:
        # if placeholder block is not contained in the target doc glossary.
        if placeholderReference.document is glossary:
            return False

        if placeholderReference.type_ == BuildingBlockType.StructuredDocumentTagPlaceholderText:
            # Do not import if placeholder's guid already exists.
            for building_block in glossary.building_blocks:
                if placeholderReference.guid == building_block.guid:
                    return False

            # Reuse placeholder with predefined name.
            if SdtPlaceholderManager.is_predefined_placeholder_name(placeholderReference.name):
                return False

        return True