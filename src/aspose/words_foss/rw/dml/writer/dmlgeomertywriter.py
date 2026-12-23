from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlconnectionsite import DmlConnectionSite
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguide import DmlGuide
    from aspose.words_foss.model.drawing.core.dml.path.dmlpath import DmlPath
    from aspose.words_foss.model.drawing.core.dml.geometries.dmltextboxrect import DmlTextBoxRect
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.core.dml import dmlenum
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')


def write(geometry: DmlGeometry, writer: IDmlShapeWriterContext) -> None:
    if geometry is None:
        return

    builder = writer.builder
    guides = geometry.guides
    # If preset name of geometry is specified write it as prstGeom otherwise as custGeom.
    preset_name = geometry.preset_name
    if stringutil.has_chars(preset_name):
        # In MS Word, only the adjustable values that are not preset are updated and written.
        # If any preset adjustable values are changed, we need to create a custom adjustable values
        # with the same name but with the changed values in order to mimic this behavior.
        # Additionally, MS Word creates a copy of all preset values, even if only one value has been changed.
        if not guides.has_custom_adjustable_values() and guides.is_edited_preset_adjustable_values(preset_name):
            guides.create_custom_adjustable_values()

        builder.start_element("a:prstGeom")
        builder.write_attribute("prst", preset_name)
        write_guides(guides.adjustable_values, builder, "a:avLst")
        builder.end_element("a:prstGeom")
    else:
        builder.start_element("a:custGeom")
        write_guides(guides.adjustable_values, builder, "a:avLst")
        write_guides(guides.guides, builder, "a:gdLst")
        write_connection_sites(geometry.connection_sites, builder, "a:cxnLst")

        # andrnosk: WORDSNET-12188 Write a:rect element to preserve text box appearance.
        if geometry.dml_textbox_rect is not None:
            write_textbox_rect(geometry.dml_textbox_rect, builder)

        write_paths(geometry.paths, builder)
        builder.end_element("a:custGeom")


def write_connection_sites(connectionSites: list[DmlConnectionSite], builder: NrxXmlBuilder, rootName: str) -> None:

    if len(connectionSites) == 0:
        return

    site_root = "a:cxn"
    builder.start_element(rootName)

    for site in connectionSites:
        builder.start_element(site_root)
        builder.write_attribute("ang", site.angle.string)
        write_shape_position(site.coordinates, builder, "a:pos")
        builder.end_element(site_root)

    builder.end_element(rootName)


def write_guide(guide: DmlGuide, builder: NrxXmlBuilder) -> None:
    if not guide.is_preset:
        builder.write_element_with_attributes("a:gd", "name", guide.name, "fmla", guide.formula.source)


def write_guides(guides: list[DmlGuide], builder: NrxXmlBuilder, rootName: str) -> None:
    builder.start_element(rootName)

    for guide in guides:
        write_guide(guide, builder)

    builder.end_element(rootName)


def write_path(path: DmlPath, builder: NrxXmlBuilder) -> None:
    builder.start_element("a:path")
    builder.write_attribute("fill", dmlenum.path_fill_mode_to_dml(path.fill_mode))

    if path.height_defined:
        builder.write_attribute("h", path.height)
    if path.width_defined:
        builder.write_attribute("w", path.width)

    builder.write_attribute("stroke", path.stroke)

    # According to spec: if this attribute is omitted then a value of 0,
    # or false is assumed. So, write "extrusionOk" when value is true.
    builder.write_attribute_if_true("extrusionOk", path.extrusion_ok)

    for part in path.path_parts:
        part.write(builder)

    builder.end_element("a:path")


def write_paths(paths: list[DmlPath], builder: NrxXmlBuilder) -> None:
    builder.start_element("a:pathLst")

    for path in paths:
        write_path(path, builder)

    builder.end_element("a:pathLst")


def write_shape_position(coord: DmlAdjustablePoint, builder: NrxXmlBuilder, rootName: str) -> None:

    builder.start_element(rootName)
    builder.write_attribute("x", coord.x.string)
    builder.write_attribute("y", coord.y.string)
    builder.end_element(rootName)


def write_textbox_rect(dmlTextboxRec: DmlTextBoxRect, builder: NrxXmlBuilder) -> None:
    builder.start_element("a:rect")
    builder.write_attribute("l", dmlTextboxRec.left)
    builder.write_attribute("t", dmlTextboxRec.top)
    builder.write_attribute("r", dmlTextboxRec.right)
    builder.write_attribute("b", dmlTextboxRec.bottom)
    builder.end_element("a:rect")