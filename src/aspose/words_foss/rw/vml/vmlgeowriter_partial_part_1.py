from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapetype
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.drawing.core.pathrectangle import PathRectangle
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapetype = _lazy_import(globals(), 'shapetype', 'aspose.words_foss.model.drawing', 'shapetype')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class VmlGeoWriter_partial_part_1:
    def add_attribute(self, key: int, value: object) -> None:
        match key:
            case shapeattr.LineArrowHeadsOK:
                self._VmlGeoWriter__arrow_ok = value
            case shapeattr.GeometryFillOK:
                self._VmlGeoWriter__fill_ok = value
            case shapeattr.GeometryLineOK:
                self._VmlGeoWriter__stroke_ok = value
            case shapeattr.GeometryShadowOK:
                self._VmlGeoWriter__shadow_ok = value
            case shapeattr.GeometryThreeDOK:
                self._VmlGeoWriter__extrusion_ok = value
            case shapeattr.GeometryFillShadeShapeOK:
                self._VmlGeoWriter__gradient_shape_ok = value
            case shapeattr.GeometryGTextOK:
                self._VmlGeoWriter__textpath_ok = value
            case shapeattr.GeometryXLimo:
                self._VmlGeoWriter__x_limo = value
            case shapeattr.GeometryYLimo:
                self._VmlGeoWriter__y_limo = value
            case shapeattr.GeometryConnectionSiteType:
                self._VmlGeoWriter__connect_type = vmlenum.connection_site_type_to_vml(value)
            case shapeattr.GeometryConnectLocs:
                self._VmlGeoWriter__connect_locs = value
            case shapeattr.GeometryConnectAngles:
                self._VmlGeoWriter__connect_angles = value
            case shapeattr.GeometryPathTextBoxRects:
                self._VmlGeoWriter__textbox_rects = value
            case shapeattr.GeometrySegmentInfo:
                self._VmlGeoWriter__path_infos = value
            case shapeattr.GeometryVertices:
                self._VmlGeoWriter__points = value
            case shapeattr.GeometryFormulas:
                self._VmlGeoWriter__formulas = value
            case shapeattr.GeometryHandles:
                self._VmlGeoWriter__handles = value
            case (
                shapeattr.GeometryAdjust1
                | shapeattr.GeometryAdjust2
                | shapeattr.GeometryAdjust3
                | shapeattr.GeometryAdjust4
                | shapeattr.GeometryAdjust5
                | shapeattr.GeometryAdjust6
                | shapeattr.GeometryAdjust7
                | shapeattr.GeometryAdjust8
                | shapeattr.GeometryAdjust9
                | shapeattr.GeometryAdjust10
            ):
                self._VmlGeoWriter__geometry_adjust[key - shapeattr.GeometryAdjust1] = (
                    formatterpal.int_to_xml(value)
                )
            case _:
                # Ignore other attributes.
                pass

    @staticmethod
    def get_text_box_rects(pathRectangle: list[PathRectangle]) -> str:
        sb = StringBuilder()
        for i in range(len(pathRectangle)):
            rect = pathRectangle[i]
            sb.append(vmlutil.path_value_to_vml(rect.Left))
            sb.append(',')
            sb.append(vmlutil.path_value_to_vml(rect.Top))
            sb.append(',')
            sb.append(vmlutil.path_value_to_vml(rect.Right))
            sb.append(',')
            sb.append(vmlutil.path_value_to_vml(rect.Bottom))

            if i < len(pathRectangle) - 1:
                sb.append(";")
        return sb.to_string()

    @property
    def has_angles(self) -> bool:
        return (
            self._VmlGeoWriter__connect_angles is not None
            and len(self._VmlGeoWriter__connect_angles) > 0
        )

    @property
    def has_locs(self) -> bool:
        return (
            self._VmlGeoWriter__connect_locs is not None
            and len(self._VmlGeoWriter__connect_locs) > 0
        )

    @property
    def has_not_default_path_attrs(self) -> bool:
        return bool(
            self._VmlGeoWriter__arrow_ok
            or not self._VmlGeoWriter__fill_ok
            or not self._VmlGeoWriter__stroke_ok
            or not self._VmlGeoWriter__shadow_ok
            or not self._VmlGeoWriter__extrusion_ok
            or self._VmlGeoWriter__gradient_shape_ok
            or self._VmlGeoWriter__textpath_ok
            or self.is_not_default_connect_type
            or self.has_locs
            or self.has_angles
            or self.has_textbox_rects
        )

    @property
    def has_textbox_rects(self) -> bool:
        return self._VmlGeoWriter__textbox_rects is not None

    @property
    def is_not_default_connect_type(self) -> bool:
        return (
            self._VmlGeoWriter__connect_type is not None
            and self._VmlGeoWriter__connect_type != "none"
        )

    def write_adj_attribute(self) -> None:
        # Roundrect has adj1, but to VML it is written as arcsize.
        if self._VmlGeoWriter__shape.shape_type == shapetype.ShapeType.RoundRectangle:
            return

        if self._VmlGeoWriter__shape.shape_type == shapetype.ShapeType.CustomShape:
            if self._VmlGeoWriter__geometry_adjust[0] is None:
                self._VmlGeoWriter__geometry_adjust[0] = "-11796480"

            if self._VmlGeoWriter__geometry_adjust[2] is None:
                self._VmlGeoWriter__geometry_adjust[2] = "5400"

        sb = StringBuilder()

        for i in range(10):
            if self._VmlGeoWriter__geometry_adjust[i] is not None:
                sb.append(self._VmlGeoWriter__geometry_adjust[i])

            sb.append(',')

        self._VmlGeoWriter__vml_builder.write_vml_attribute("adj", sb.to_string().rstrip(','))

    def write_connect_angles(self) -> None:
        angles = self._VmlGeoWriter__connect_angles
        if angles is not None and len(angles) > 0:
            sb = StringBuilder(32)

            for angle in angles:
                sb.append(vmlutil.fixed_degrees_to_vml(angle))
                sb.append(',')

            sb.remove(sb.length - 1, 1)
            self._VmlGeoWriter__builder.write_attribute("o:connectangles", sb.to_string())

    def write_connect_locs(self) -> None:
        locs = self._VmlGeoWriter__connect_locs
        if locs is not None and len(locs) > 0:
            self._VmlGeoWriter__builder.write_attribute(
                "o:connectlocs",
                vmlutil.path_points_to_vml(locs, ',', ';'),
            )

    def write_path(self) -> None:
        if self.has_not_default_path_attrs:
            builder = self._VmlGeoWriter__builder
            vml = self._VmlGeoWriter__vml_builder

            builder.start_element("v:path")
            vml.write_vml_attribute_if_not_default("arrowok", self._VmlGeoWriter__arrow_ok, False)
            vml.write_vml_attribute_if_not_default("fillok", self._VmlGeoWriter__fill_ok, True)
            vml.write_vml_attribute_if_not_default("strokeok", self._VmlGeoWriter__stroke_ok, True)
            vml.write_vml_attribute_if_not_default("shadowok", self._VmlGeoWriter__shadow_ok, True)
            vml.write_vml_attribute_if_not_default("o:extrusionok", self._VmlGeoWriter__extrusion_ok, True)
            vml.write_vml_attribute_if_not_default(
                "gradientshapeok", self._VmlGeoWriter__gradient_shape_ok, False
            )
            vml.write_vml_attribute_if_not_default("textpathok", self._VmlGeoWriter__textpath_ok, False)

            if self._VmlGeoWriter__x_limo != 0 or self._VmlGeoWriter__y_limo != 0:
                builder.write_attribute(
                    "limo",
                    f"{self._VmlGeoWriter__x_limo},{self._VmlGeoWriter__y_limo}",
                )

            if (
                self._VmlGeoWriter__connect_locs is not None
                and len(self._VmlGeoWriter__connect_locs) > 0
                and self._VmlGeoWriter__connect_type is None
            ):
                builder.write_attribute("o:connecttype", "custom")
            else:
                builder.write_attribute_if_not_default(
                    "o:connecttype", self._VmlGeoWriter__connect_type, "none"
                )

            self.write_connect_locs()
            self.write_connect_angles()
            self.write_textbox_rects()
            builder.end_element()  # v:path

    def write_textbox_rects(self) -> None:
        if self._VmlGeoWriter__textbox_rects is not None:
            rects = self.get_text_box_rects(self._VmlGeoWriter__textbox_rects)
            self._VmlGeoWriter__builder.write_attribute("textboxrect", rects)
        elif (
            self._VmlGeoWriter__shape.has_child_nodes
            and self._VmlGeoWriter__shape.shape_type == shapetype.ShapeType.TextBox
        ):
            # andrnosk: WORDSNET-7053 Text box rectangle is not specified so return the bounding rectangle of shape.
            rects = self.get_text_box_rects(self._VmlGeoWriter__shape.text_box_rects)
            self._VmlGeoWriter__builder.write_attribute("textboxrect", rects)