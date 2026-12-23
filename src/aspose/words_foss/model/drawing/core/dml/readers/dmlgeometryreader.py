from __future__ import annotations
import math
from typing import overload

from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.document.warningstrings import UnacceptableMarkup
from aspose.words_foss.model.warnings.warningutil import warn
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandlepolar import DmlAdjustHandlePolar
    from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandlexy import DmlAdjustHandleXY
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlconnectionsite import DmlConnectionSite
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguides import DmlGuides
    from aspose.words_foss.model.drawing.core.dml.readers.dmlpathreader import DmlPathReader
    from aspose.words_foss.model.drawing.core.dml.geometries.dmltextboxrect import DmlTextBoxRect
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.core.dml.geometries.presetgeometryxmlrepository import PresetGeometryXmlRepository
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlAdjustHandlePolar = _lazy_import(globals(), 'DmlAdjustHandlePolar', 'aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandlepolar', 'DmlAdjustHandlePolar')
    DmlAdjustHandleXY = _lazy_import(globals(), 'DmlAdjustHandleXY', 'aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandlexy', 'DmlAdjustHandleXY')
    DmlAdjustablePoint = _lazy_import(globals(), 'DmlAdjustablePoint', 'aspose.words_foss.model.drawing.core.dml.dmladjustablepoint', 'DmlAdjustablePoint')
    DmlConnectionSite = _lazy_import(globals(), 'DmlConnectionSite', 'aspose.words_foss.model.drawing.core.dml.geometries.dmlconnectionsite', 'DmlConnectionSite')
    DmlGeometry = _lazy_import(globals(), 'DmlGeometry', 'aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry', 'DmlGeometry')
    DmlPathReader = _lazy_import(globals(), 'DmlPathReader', 'aspose.words_foss.model.drawing.core.dml.readers.dmlpathreader', 'DmlPathReader')
    DmlTextBoxRect = _lazy_import(globals(), 'DmlTextBoxRect', 'aspose.words_foss.model.drawing.core.dml.geometries.dmltextboxrect', 'DmlTextBoxRect')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    PresetGeometryXmlRepository = _lazy_import(globals(), 'PresetGeometryXmlRepository', 'aspose.words_foss.model.drawing.core.dml.geometries.presetgeometryxmlrepository', 'PresetGeometryXmlRepository')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DmlGeometryReader(DmlReaderBase):
    def __init__(self, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        self.__reader: NrxXmlReader = reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo
        self.__guides_names: HashSetGeneric[str] = HashSetGeneric()

    def check_attribute(self, val: str, registerWarn: bool) -> bool:
        has_chars = stringutil.has_chars(val)

        if not has_chars and registerWarn:
            warn(self.__reader.warning_callback, WarningType.UnexpectedContent,
                 WarningSource.DrawingML, UnacceptableMarkup)
            self.__reader.ignore_element_no_warn()

        return has_chars

    def check_for_iso_transitional(self, value: str) -> None:
        if self.__compliance_info is not None and NrxXmlReader.is_universal_measure(value):
            self.__compliance_info.mark_as_iso_transitional()

    @staticmethod
    def get_preset_geometry(presetName: str) -> DmlGeometry:
        repository = PresetGeometryXmlRepository()
        preset_xml = repository.get_preset_geometry_xml(presetName)
        if not stringutil.has_chars(preset_xml):
            return None

        actual_preset_name = presetName
        if presetName == "rect":
            # We have to rewrite xml because XmlReader
            # doesn't handle properly following xml:
            # <rect>... <rect/>...</rect>
            preset_xml = "<rect1" + preset_xml[5:len(preset_xml) - 5] + "rect1>"
            actual_preset_name = "rect1"

        xml_reader = NrxXmlReader(preset_xml, None)
        geometry_reader = DmlGeometryReader(xml_reader, None)

        geometry = DmlGeometry()
        geometry.preset_name = presetName
        geometry_reader.read_geometry(actual_preset_name, True, geometry)

        return geometry

    @staticmethod
    def read(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlGeometry:
        geometry_reader = DmlGeometryReader(reader, complianceInfo)
        return geometry_reader.read_core()

    def read_adjust_handle_list(self, geometry: DmlGeometry) -> None:
        # Currently adjust handles are only required to determine adjust value type for diagrams.
        # So read only guide reference attributes.
        while self.__reader.read_child("ahLst"):
            local_name = self.__reader.local_name
            if local_name == "ahPolar":
                polar = DmlAdjustHandlePolar()
                polar.gd_ref_ang = self.__reader.read_attribute("gdRefAng", "")
                polar.gd_ref_r = self.__reader.read_attribute("gdRefR", "")
                geometry.adjust_handles.append(polar)
            elif local_name == "ahXY":
                xy = DmlAdjustHandleXY()
                xy.gd_ref_x = self.__reader.read_attribute("gdRefX", "")
                xy.gd_ref_y = self.__reader.read_attribute("gdRefY", "")
                geometry.adjust_handles.append(xy)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

    @overload
    @staticmethod
    def read_adjustable_values(guides: DmlGuides, isPreset: bool, reader: NrxXmlReader, /) -> None: ...
    @overload
    @staticmethod
    def read_adjustable_values(guides: DmlGuides, isPreset: bool, reader: NrxXmlReader, guidesNames: HashSetGeneric[str], /) -> None: ...
    @staticmethod
    def read_adjustable_values(guides: DmlGuides, isPreset: bool, reader: NrxXmlReader, guidesNames: HashSetGeneric[str] = ..., /) -> None:
        if guidesNames is ...:
            guidesNames = None

        while reader.read_child("avLst"):
            if reader.local_name == "gd":
                DmlGeometryReader.read_guide(True, guides, isPreset, reader, guidesNames)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

    def read_connection_site(self, geometry: DmlGeometry) -> None:

        angle = self.__reader.read_attribute("ang", "")

        # Document can not be opened by MSW, when attribute "angle" are missing or empty.
        # For resilience purposes just skip current connection site.
        if not self.check_attribute(angle, True):
            return

        site = DmlConnectionSite(angle)

        # Read "pos" child element.
        while self.__reader.read_child("cxn"):
            if self.__reader.local_name == "pos":
                self.read_shape_position(site)
            else:
                # Skip any another elements.
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

        # Document can not be opened by MSW, when "pos" element is missing.
        # For resilience purposes just skip current connection site.
        if site.coordinates is None:
            warn(self.__reader.warning_callback, WarningType.UnexpectedContent,
                 WarningSource.DrawingML, UnacceptableMarkup)
        else:
            geometry.connection_sites.append(site)

    def read_connection_sites(self, geometry: DmlGeometry) -> None:

        while self.__reader.read_child("cxnLst"):
            if self.__reader.local_name == "cxn":
                self.read_connection_site(geometry)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

    def read_core(self) -> DmlGeometry:
        local_name = self.__reader.local_name
        if local_name == "custGeom":
            geometry = DmlGeometry()
            self.read_geometry("custGeom", False, geometry)
            return geometry
        elif local_name == "prstGeom":
            preset_name = self.__reader.read_attribute("prst", "")
            preset_geometry = DmlGeometryReader.get_preset_geometry(preset_name)

            if preset_geometry is None:
                return DmlGeometry()

            self.read_geometry("prstGeom", False, preset_geometry)
            return preset_geometry
        else:
            DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)
            return DmlGeometry()

    def read_geometry(self, tag: str, isPreset: bool, geometry: DmlGeometry) -> None:
        while self.__reader.read_child(tag):
            local_name = self.__reader.local_name
            if local_name == "pathLst":
                self.read_path_list(geometry)
            elif local_name == "avLst":
                DmlGeometryReader.read_adjustable_values(geometry.guides, isPreset, self.__reader, self.__guides_names)
            elif local_name == "gdLst":
                self.read_guides(geometry, isPreset)
            elif local_name == "rect":
                geometry.dml_textbox_rect = self.read_textbox_rect()
            elif local_name == "ahLst":
                self.read_adjust_handle_list(geometry)
            elif local_name == "cxnLst":
                self.read_connection_sites(geometry)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

        self.validate_connection_sites(geometry)

    @overload
    @staticmethod
    def read_guide(isAdjustableValue: bool, guides: DmlGuides, isPreset: bool, reader: NrxXmlReader, guidesNames: HashSetGeneric[str], /) -> None: ...
    @overload
    @staticmethod
    def read_guide(isAdjustableValue: bool, guides: DmlGuides, isPreset: bool, reader: NrxXmlReader, /) -> None: ...
    @staticmethod
    def read_guide(isAdjustableValue: bool, guides: DmlGuides, isPreset: bool, reader: NrxXmlReader, guidesNames: HashSetGeneric[str] = ..., /) -> None:
        if guidesNames is ...:
            guidesNames = None

        guide_name = reader.read_attribute("name", "")
        guide_formula = reader.read_attribute("fmla", "")
        if guide_formula == "" or guide_name == "":
            return

        if isAdjustableValue:
            guides.add_adjustable_value(guide_name, guide_formula, isPreset)
        else:
            guides.add_guide(guide_name, guide_formula, isPreset)

        if guidesNames is not None:
            guidesNames.add(guide_name)

    def read_guides(self, geometry: DmlGeometry, isPreset: bool) -> None:
        while self.__reader.read_child("gdLst"):
            if self.__reader.local_name == "gd":
                DmlGeometryReader.read_guide(False, geometry.guides, isPreset, self.__reader, self.__guides_names)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

    def read_path_list(self, geometry: DmlGeometry) -> None:
        while self.__reader.read_child("pathLst"):
            if self.__reader.local_name == "path":
                path = DmlPathReader.read(self.__reader, self.__compliance_info)
                geometry.add_path(path)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

    def read_shape_position(self, site: DmlConnectionSite) -> None:

        x_coord = ""
        y_coord = ""

        while self.__reader.move_to_next_attribute():
            local_name = self.__reader.local_name
            if local_name == "x":
                x_coord = self.__reader.value
            elif local_name == "y":
                y_coord = self.__reader.value

        # Document can not be opened by MSW, when coordinates attributes are missing or empty.
        # For resilience purposes just skip current connection site.
        if self.check_attribute(x_coord, False) and self.check_attribute(y_coord, False):
            site.coordinates = DmlAdjustablePoint(x_coord, y_coord)

    def read_textbox_rect(self) -> DmlTextBoxRect:
        left = ""
        top = ""
        right = ""
        bottom = ""

        # Read attributes.
        while self.__reader.move_to_next_attribute():
            local_name = self.__reader.local_name
            if local_name == "l":
                left = self.__reader.value
                self.check_for_iso_transitional(left)
            elif local_name == "t":
                top = self.__reader.value
                self.check_for_iso_transitional(top)
            elif local_name == "r":
                right = self.__reader.value
                self.check_for_iso_transitional(right)
            elif local_name == "b":
                bottom = self.__reader.value
                self.check_for_iso_transitional(bottom)

        # There must be no children.
        while self.__reader.read_child("rect"):
            DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)

        return DmlTextBoxRect(left, top, right, bottom)

    def validate_connection_sites(self, geometry: DmlGeometry) -> None:

        if len(geometry.connection_sites) == 0:
            return

        # This method was added for resilience purposes.
        valid_sites = []

        for site in geometry.connection_sites:
            ang = site.angle.string

            coord = site.coordinates
            x_coord = coord.x.string
            y_coord = coord.y.string

            d_val_x = formatterpal.try_parse_double_invariant(x_coord)
            d_val_y = formatterpal.try_parse_double_invariant(y_coord)
            d_val_ang = formatterpal.try_parse_double_invariant(ang)

            # Position of the connection site can store as an absolute coordinate position
            # or a reference to a geometry guide. If reference is invalid then skip this site.
            # MSW does not open such documents.
            if ((math.isnan(d_val_x) and not self.__guides_names.contains(x_coord)) or
                    (math.isnan(d_val_y) and not self.__guides_names.contains(y_coord)) or
                    (math.isnan(d_val_ang) and not self.__guides_names.contains(ang))):
                warn(self.__reader.warning_callback, WarningType.UnexpectedContent,
                     WarningSource.DrawingML, UnacceptableMarkup)
            else:
                valid_sites.append(site)

        # Replace collection with valid connection sites.
        geometry.connection_sites = valid_sites