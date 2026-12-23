from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    DmlGroupTransform = _lazy_import(globals(), 'DmlGroupTransform', 'aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform', 'DmlGroupTransform')
    DmlTransform = _lazy_import(globals(), 'DmlTransform', 'aspose.words_foss.model.drawing.core.dml.transforms.dmltransform', 'DmlTransform')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')


class DmlTransformReader(DmlReaderBase):
    def __init__(self, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        super().__init__()
        self.__reader: NrxXmlReader = reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo

    def read_2_d_transform_for_grouped_objects(self, transform: DmlGroupTransform) -> None:
        self.read_attributes(transform)
        while self.__reader.read_child("xfrm"):
            local_name = self.__reader.local_name
            if local_name == "ext":
                self.read_extents(transform)
            elif local_name == "off":
                self.read_offset(transform)
            elif local_name == "chExt":
                transform.child_width = self.__reader.read_double_attribute("cx", 0.0)
                transform.child_height = self.__reader.read_double_attribute("cy", 0.0)
            elif local_name == "chOff":
                transform.child_x = self.__reader.read_attribute_as_emus("x", 0.0, self.__compliance_info)
                transform.child_y = self.__reader.read_attribute_as_emus("y", 0.0, self.__compliance_info)
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)

    def read_2_d_transform_for_individual_objects(self, transform: DmlTransform) -> None:
        element_name = self.__reader.local_name
        self.read_attributes(transform)
        while self.__reader.read_child(element_name):
            local_name = self.__reader.local_name
            if local_name == "ext":
                self.read_extents(transform)
            elif local_name == "off":
                self.read_offset(transform)
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)

    def read_attributes(self, transform: DmlTransform) -> None:
        flip_h = self.__reader.read_bool_attribute("flipH", False)
        flip_v = self.__reader.read_bool_attribute("flipV", False)

        if flip_h:
            transform.flip_orientation = FlipOrientation.Horizontal

        if flip_v:
            transform.flip_orientation = FlipOrientation.Vertical

        if flip_h and flip_v:
            transform.flip_orientation = FlipOrientation.Both

        transform.rotation = DmlAngle.create_with_normalization(
            self.__reader.read_double_attribute("rot", 0.0)
        )

    def read_extents(self, transform: DmlTransform) -> None:
        transform.width = self.__reader.read_attribute_as_emus("cx", 0.0, self.__compliance_info)
        transform.height = self.__reader.read_attribute_as_emus("cy", 0.0, self.__compliance_info)

    @staticmethod
    def read_group_transform(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlGroupTransform:
        if reader.local_name != "xfrm":
            return None

        transform_reader = DmlTransformReader(reader, complianceInfo)
        transform = DmlGroupTransform()
        transform_reader.read_2_d_transform_for_grouped_objects(transform)
        return transform

    def read_offset(self, transform: DmlTransform) -> None:
        transform.x = self.__reader.read_attribute_as_emus("x", 0.0, self.__compliance_info)
        transform.y = self.__reader.read_attribute_as_emus("y", 0.0, self.__compliance_info)

    @staticmethod
    def read_transform(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlTransform:
        if reader.local_name != "xfrm" and reader.local_name != "txXfrm":
            return None

        transform_reader = DmlTransformReader(reader, complianceInfo)

        transform = DmlTransform()
        transform_reader.read_2_d_transform_for_individual_objects(transform)
        return transform