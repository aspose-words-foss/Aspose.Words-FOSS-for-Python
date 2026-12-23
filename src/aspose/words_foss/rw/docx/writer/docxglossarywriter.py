from __future__ import annotations
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxGlossaryWriter(DocxDocumentWriterBase):
    def __init__(self, writer: DocxWriter) -> None:
        super().__init__(writer, writer.document.glossary_document, writer.warning_callback)

    def do_create_document_part(self) -> OpcPackagePart:
        main_doc_part = self.package.fetch_part_by_relationship_type(None, self.rel_types.office_document)
        return self.package.create_child_part(
            main_doc_part,
            "glossary/document.xml",
            docxcontenttype.GlossaryDocument,
            self.rel_types.glossary_document,
        )

    def do_write(self) -> None:
        builder = self.current_builder

        builder.start_document_with_standard_namespaces("w:glossaryDocument")
        builder.start_element("w:docParts")

        self.document.accept(self)

        builder.end_element()  # docParts
        builder.end_document()

    def visit_building_block_start(self, block: BuildingBlock) -> VisitorAction:
        self.current_builder.start_element("w:docPart")
        self.write_doc_part_pr(block)

        self.current_builder.start_element("w:docPartBody")
        self.write_sections(block)
        self.current_builder.end_element()  # docPartBody

        self.current_builder.end_element()  # docPart
        return VisitorAction.SkipThisNode

    def write_doc_part_pr(self, block: BuildingBlock) -> None:
        builder = self.current_builder
        builder.start_element("w:docPartPr")

        builder.start_element("w:name")
        builder.write_attribute_if_true("w:decorated", block.decorated)
        builder.write_attribute("w:val", block.name)
        builder.end_element()

        builder.write_val("w:style", block.style)

        builder.start_element("w:category")
        builder.write_val("w:name", block.category)
        builder.write_val("w:gallery", docxenum.doc_part_gallery_to_docx(block.gallery))
        builder.end_element()

        if block.type_ != BuildingBlockType.None_:
            builder.start_element("w:types")
            if block.type_ == BuildingBlockType.All:
                builder.write_attribute("all", True)
            else:
                builder.write_val("w:type", docxenum.doc_part_type_to_docx(block.type_))
            builder.end_element()

        builder.start_element("w:behaviors")
        builder.write_val("w:behavior", docxenum.doc_part_behavior_to_docx(block.behavior))
        builder.end_element()

        builder.write_val("w:description", block.description)

        # The empty GUID is all zeros; any other character makes it a real GUID.
        guid_text = "" if block.guid is None else str(block.guid)
        if guid_text.strip("{}-0") != "":
            builder.write_val("w:guid", ("{" + guid_text.strip("{}") + "}").upper())

        builder.end_element()  # docPartPr