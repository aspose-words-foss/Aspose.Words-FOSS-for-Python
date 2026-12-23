from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def write(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    dml_node = dml.dml_node
    if dml_node.dml_node_type != DmlNodeType.Picture:
        raise ArgumentException("Unexpected Dml node type.")

    prefix = "pic"

    top_level_parent_dml = dml.get_top_level_parent_shape()
    if (top_level_parent_dml is not None
            and top_level_parent_dml.dml_node.dml_node_type == DmlNodeType.LockedCanvas):
        prefix = "a"

    tag_name = prefix + ":pic"
    dml_picture: DmlPicture = dml_node
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element(tag_name)
    builder.write_attribute(
        "xmlns:pic",
        dmlnamespaceutil.get_namespace(dml_picture.dml_node_type, is_iso_strict),
    )

    dmlnonvisualpropertieswriter.write_nv_pr(prefix, dml_picture, writer)
    dmlfillwriter.write_dml_blip_fill(prefix, dml_picture.blip_fill, writer)
    dmlshapepropertieswriter.write(prefix, dml_picture, writer)

    # Write extLst (Extension List with Modification Flag) §4.2.4.
    dmlextensionlistwriter.write(dml_picture.extensions, writer)

    dmlshapestylewriter.write(dml_picture, writer)

    builder.end_element(tag_name)