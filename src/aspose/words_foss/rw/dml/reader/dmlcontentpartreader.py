from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlcontentpart import DmlContentPart
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_bw_mode
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprcontentpart import DmlNvPrContentPart
    from aspose.words_foss.rw.dml.reader.dmltransformreader import DmlTransformReader
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    DmlContentPart = _lazy_import(globals(), 'DmlContentPart', 'aspose.words_foss.model.drawing.core.dml.dmlcontentpart', 'DmlContentPart')
    dml_to_bw_mode = _lazy_import(globals(), 'dml_to_bw_mode', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_bw_mode')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    DmlNvPrContentPart = _lazy_import(globals(), 'DmlNvPrContentPart', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprcontentpart', 'DmlNvPrContentPart')
    DmlTransformReader = _lazy_import(globals(), 'DmlTransformReader', 'aspose.words_foss.rw.dml.reader.dmltransformreader', 'DmlTransformReader')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase


class DmlContentPartReader(DmlReaderBase):
    def __init__(self) -> None:
        super().__init__()

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> Shape:
        tag_name = reader.xml_reader.local_name
        if tag_name != "contentPart":
            return None

        dml = Shape(reader.document, ShapeMarkupLanguage.Dml)
        reader.add_and_push_container(dml)
        dml.dml_node = DmlContentPartReader.read_core(reader)
        reader.pop_container(NodeType.Shape)

        return dml

    @staticmethod
    def read_core(reader: DocxDocumentReaderBase) -> DmlContentPart:
        content_part = DmlContentPart()

        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info

        content_part.bw_mode = dml_to_bw_mode(xml_reader.read_attribute("bwMode", "auto"))

        # Keep content of content part unparsed.
        content_part_id = xml_reader.read_attribute("id", "")
        content_part.content_part = reader.fetch_part_by_name(
            reader.get_relationship_target(content_part_id)
        )

        # Also store unparsed in the model all internal child parts that are related to the theme.
        for rel in content_part.content_part.rels:
            if not rel.is_external:
                part = reader.fetch_part_by_name(
                    content_part.content_part.get_related_part_name(rel)
                )
                content_part.related_parts[rel.id] = part

        xml_reader.move_to_element()

        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            local_name = xml_reader.local_name
            if local_name == "nvContentPartPr":
                if content_part.non_visual_pr is None:
                    content_part.non_visual_pr = DmlNvPrContentPart()
                DmlNodePropertiesReader.read_non_visual_properties(
                    content_part.non_visual_pr, reader
                )
            elif local_name == "xfrm":
                content_part.transform = DmlTransformReader.read_transform(
                    xml_reader, compliance_info
                )
            elif local_name == "extLst":
                content_part.extensions = DmlExtensionListReader.read(reader)
            elif local_name == "nvPr":
                DmlReaderBase.warn_not_supported_and_ignore_element(xml_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return content_part