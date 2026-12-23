from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbackdropplane import DmlBackdropPlane
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevel import DmlBevel
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlcamera import DmlCamera
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrig import DmlLightRig
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpoint3d import DmlPoint3D
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlrotation3d import DmlRotation3D
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    DmlBackdropPlane = _lazy_import(globals(), 'DmlBackdropPlane', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlbackdropplane', 'DmlBackdropPlane')
    DmlBevel = _lazy_import(globals(), 'DmlBevel', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevel', 'DmlBevel')
    DmlPoint3D = _lazy_import(globals(), 'DmlPoint3D', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpoint3d', 'DmlPoint3D')
    DmlRotation3D = _lazy_import(globals(), 'DmlRotation3D', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlrotation3d', 'DmlRotation3D')
    DmlScene3DProperties = _lazy_import(globals(), 'DmlScene3DProperties', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties', 'DmlScene3DProperties')
    DmlShape3DProperties = _lazy_import(globals(), 'DmlShape3DProperties', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties', 'DmlShape3DProperties')


class DmlScene3DReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo) -> None:
        super().__init__()
        self.__document_reader: DocxDocumentReaderBase = reader
        self.__xml_reader: NrxXmlReader = reader.xml_reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo

    def read_backdrop_plane(self) -> DmlBackdropPlane:
        backdrop = DmlBackdropPlane()

        while self.__xml_reader.read_child("backdrop"):
            name = self.__xml_reader.local_name
            if name == "anchor":
                backdrop.anchor = self.read_point_3_d()
            elif name == "norm":
                backdrop.normal_vector = self.read_vector_3_d()
            elif name == "up":
                backdrop.up_vector = self.read_vector_3_d()
            elif name == "extLst":
                backdrop.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return backdrop

    def read_bevel(self) -> DmlBevel:
        bevel = DmlBevel()

        bevel.width = self.__xml_reader.read_double_attribute("w", 76200.0)
        bevel.height = self.__xml_reader.read_double_attribute("h", 76200.0)
        bevel.bevel_preset_type = dmlenum.dml_to_bevel_preset_type(
            self.__xml_reader.read_attribute("prst", "")
        )

        return bevel

    def read_camera_properties(self, camera: DmlCamera) -> None:
        while self.__xml_reader.move_to_next_attribute():
            name = self.__xml_reader.local_name
            if name == "fov":
                camera.fov_angle = DmlAngle(self.__xml_reader.value_as_double)
            elif name == "prst":
                camera.preset_camera_type = dmlenum.dml_to_preset_camera_type(self.__xml_reader.value)
            elif name == "zoom":
                camera.zoom = dmlpercentageutil.from_percent_or_dml_percent(
                    self.__xml_reader.value, self.__compliance_info
                )
            else:
                DmlReaderBase.warn_unexpected(self.__xml_reader)

        self.__xml_reader.move_to_element()
        while self.__xml_reader.read_child("camera"):
            name = self.__xml_reader.local_name
            if name == "rot":
                camera.rotation = self.read_rotation()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

    def read_light_rig_properties(self, lightRig: DmlLightRig) -> None:
        while self.__xml_reader.move_to_next_attribute():
            name = self.__xml_reader.local_name
            if name == "dir":
                lightRig.direction = dmlenum.dml_to_light_rig_direction(self.__xml_reader.value)
            elif name == "rig":
                lightRig.light_rig_type = dmlenum.dml_to_light_rig_type(self.__xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(self.__xml_reader)

        self.__xml_reader.move_to_element()
        while self.__xml_reader.read_child("lightRig"):
            name = self.__xml_reader.local_name
            if name == "rot":
                lightRig.rotation = self.read_rotation()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

    def read_point_3_d(self) -> DmlPoint3D:
        point = DmlPoint3D()
        point.x = self.__xml_reader.read_attribute_as_emus("x", 0.0, self.__compliance_info)
        point.y = self.__xml_reader.read_attribute_as_emus("y", 0.0, self.__compliance_info)
        point.z = self.__xml_reader.read_attribute_as_emus("z", 0.0, self.__compliance_info)
        return point

    def read_rotation(self) -> DmlRotation3D:
        rot = DmlRotation3D()
        rot.latitude = DmlAngle(self.__xml_reader.read_double_attribute("lat", 0.0))
        rot.longitude = DmlAngle(self.__xml_reader.read_double_attribute("lon", 0.0))
        rot.revolution = DmlAngle(self.__xml_reader.read_double_attribute("rev", 0.0))
        return rot

    @overload
    @staticmethod
    def read_scene_3_d_properties(reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo, /) -> DmlScene3DProperties: ...
    @overload
    @staticmethod
    def read_scene_3_d_properties(reader: DocxDocumentReaderBase, isTheme: bool, complianceInfo: OoxmlComplianceInfo, /) -> DmlScene3DProperties: ...
    @staticmethod
    def read_scene_3_d_properties(reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo | bool, complianceInfo_3: OoxmlComplianceInfo = ..., /) -> DmlScene3DProperties:
        if complianceInfo_3 is Ellipsis:
            is_theme = False
            compliance_info = complianceInfo
        else:
            is_theme = complianceInfo
            compliance_info = complianceInfo_3

        xml_reader = reader.xml_reader

        scene_3d_reader = DmlScene3DReader(reader, compliance_info)

        scene_3d = DmlScene3DProperties(is_theme)

        while xml_reader.read_child("scene3d"):
            name = xml_reader.local_name
            if name == "backdrop":
                scene_3d.backdrop_plane = scene_3d_reader.read_backdrop_plane()
            elif name == "camera":
                scene_3d_reader.read_camera_properties(scene_3d.camera)
            elif name == "lightRig":
                scene_3d_reader.read_light_rig_properties(scene_3d.light_rig)
            elif name == "extLst":
                scene_3d.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return scene_3d

    @overload
    @staticmethod
    def read_shape_3_d_properties(reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo, /) -> DmlShape3DProperties: ...
    @overload
    @staticmethod
    def read_shape_3_d_properties(reader: DocxDocumentReaderBase, isTheme: bool, complianceInfo: OoxmlComplianceInfo, /) -> DmlShape3DProperties: ...
    @staticmethod
    def read_shape_3_d_properties(reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo | bool, complianceInfo_3: OoxmlComplianceInfo = ..., /) -> DmlShape3DProperties:
        if complianceInfo_3 is Ellipsis:
            is_theme = False
            compliance_info = complianceInfo
        else:
            is_theme = complianceInfo
            compliance_info = complianceInfo_3

        xml_reader = reader.xml_reader

        shape_3d_reader = DmlScene3DReader(reader, compliance_info)
        tag_name = xml_reader.local_name

        shape_3d_properties = DmlShape3DProperties(is_theme)

        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "z":
                shape_3d_properties.z = xml_reader.get_value_as_emus(compliance_info)
            elif name == "extrusionH":
                shape_3d_properties.extrusion_height = xml_reader.value_as_double
            elif name == "contourW":
                shape_3d_properties.contour_width = xml_reader.value_as_double
            elif name == "prstMaterial":
                shape_3d_properties.preset_material = dmlenum.dml_to_preset_material(xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        xml_reader.move_to_element()
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "bevelT":
                shape_3d_properties.bevel_top = shape_3d_reader.read_bevel()
            elif name == "bevelB":
                shape_3d_properties.bevel_bottom = shape_3d_reader.read_bevel()
            elif name == "extrusionClr":
                while xml_reader.read_child("extrusionClr"):
                    color: DmlColor = DmlColorReader.read(xml_reader, compliance_info)
                    if shape_3d_properties.extrusion_color is None and color is not None:
                        shape_3d_properties.extrusion_color = color
            elif name == "contourClr":
                while xml_reader.read_child("contourClr"):
                    color = DmlColorReader.read(xml_reader, compliance_info)
                    if shape_3d_properties.contour_color is None and color is not None:
                        shape_3d_properties.contour_color = color
            elif name == "extLst":
                shape_3d_properties.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return shape_3d_properties

    def read_vector_3_d(self) -> DmlPoint3D:
        point = DmlPoint3D()
        point.x = self.__xml_reader.read_attribute_as_emus("dx", 0.0, self.__compliance_info)
        point.y = self.__xml_reader.read_attribute_as_emus("dy", 0.0, self.__compliance_info)
        point.z = self.__xml_reader.read_attribute_as_emus("dz", 0.0, self.__compliance_info)
        return point