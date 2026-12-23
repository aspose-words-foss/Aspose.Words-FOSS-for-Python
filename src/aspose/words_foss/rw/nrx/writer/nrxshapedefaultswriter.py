from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nrx.nrxxmlutil import get_shape_id
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    get_shape_id = _lazy_import(globals(), 'get_shape_id', 'aspose.words_foss.model.nrx.nrxxmlutil', 'get_shape_id')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


def format_id_ref(shape: ShapeBase) -> str:
    shape_name = shape.shape_pr[shapeattr.ShapeName]
    return "#" + (shape_name if stringutil.has_chars(shape_name) else get_shape_id(shape))


def write(builder: NrxXmlBuilder, saveInfo: SaveInfo, isHeaderFooterShapes: bool) -> None:
    connector_shapes = saveInfo.ConnectorsHdr if isHeaderFooterShapes else saveInfo.ConnectorsBody
    tag_name = "w:hdrShapeDefaults" if isHeaderFooterShapes else "w:shapeDefaults"

    if len(connector_shapes) == 0:
        return

    builder.start_element(tag_name)
    builder.start_element("o:shapelayout")
    builder.start_element("o:rules")

    rule_index = 1
    for connector_shape in connector_shapes:
        rule = connector_shape.shape_pr[shapeattr.ConnectorRule]

        builder.start_element("o:r")
        builder.write_attribute("id", f"V:Rule{rule_index}")
        builder.write_attribute("type", "connector")
        builder.write_attribute("idref", format_id_ref(connector_shape))

        # proxy element for start.
        builder.start_element("o:proxy")
        builder.write_attribute_string("start", "")
        builder.write_attribute("idref", format_id_ref(saveInfo.Shapes[rule.ShapeAId]))
        builder.write_attribute("connectloc", rule.ShapeASite)
        builder.end_element("o:proxy")

        # proxy element for end.
        builder.start_element("o:proxy")
        builder.write_attribute_string("end", "")
        builder.write_attribute("idref", format_id_ref(saveInfo.Shapes[rule.ShapeBId]))
        builder.write_attribute("connectloc", rule.ShapeBSite)
        builder.end_element("o:proxy")

        builder.end_element("o:r")

        rule_index += 1

    builder.end_element("o:rules")
    builder.end_element("o:shapelayout")
    builder.end_element(tag_name)