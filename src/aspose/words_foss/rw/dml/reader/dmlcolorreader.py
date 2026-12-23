from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalpha import DmlAlpha
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalphamodulation import DmlAlphaModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalphaoffset import DmlAlphaOffset
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlblue import DmlBlue
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlbluemodulation import DmlBlueModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlblueoffset import DmlBlueOffset
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcomplement import DmlComplement
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlgamma import DmlGamma
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlgray import DmlGray
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlgreen import DmlGreen
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlgreenmodulation import DmlGreenModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlgreenoffset import DmlGreenOffset
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlhuemodulation import DmlHueModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlinverse import DmlInverse
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlinversegamma import DmlInverseGamma
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminance import DmlLuminance
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import from_percent_or_dml_percent
from aspose.words_foss.model.drawing.core.dml.colors.dmlplaceholdercolor import DmlPlaceholderColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlpresetcolor import DmlPresetColor
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlred import DmlRed
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlredmodulation import DmlRedModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlredoffset import DmlRedOffset
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlsaturation import DmlSaturation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlsaturationmodulation import DmlSaturationModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlsaturationoffset import DmlSaturationOffset
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlshade import DmlShade
from aspose.words_foss.model.drawing.core.dml.colors.dmlsystemcolor import DmlSystemColor
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmltint import DmlTint
from aspose.words_foss.model.drawing.core.dml.themes.themecolorconverter import from_string
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_theme
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlhslcolor import DmlHslColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlhue import DmlHue
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlhueoffset import DmlHueOffset
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlpercentagebasedcolormodifier import DmlPercentageBasedColorModifier
    from aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor import DmlPercentageRgbColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlHslColor = _lazy_import(globals(), 'DmlHslColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlhslcolor', 'DmlHslColor')
    DmlHue = _lazy_import(globals(), 'DmlHue', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlhue', 'DmlHue')
    DmlHueOffset = _lazy_import(globals(), 'DmlHueOffset', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlhueoffset', 'DmlHueOffset')
    DmlPercentageRgbColor = _lazy_import(globals(), 'DmlPercentageRgbColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor', 'DmlPercentageRgbColor')


class DmlColorReader(DmlReaderBase):
    def __init__(self, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        super().__init__()
        self.__reader: NrxXmlReader = reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo

    @staticmethod
    def read(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlColor:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_color_value(reader, complianceInfo)
            if result is not _fast_paths.DECLINED:
                return result
        return DmlColorReader._read_color_value_port(reader, complianceInfo)

    @staticmethod
    def _read_color_value_port(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlColor:
        color_reader = DmlColorReader(reader, complianceInfo)
        return color_reader.read_core()

    @staticmethod
    def read_color(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlColor:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_color(reader, complianceInfo)
            if result is not _fast_paths.DECLINED:
                return result
        return DmlColorReader._read_color_port(reader, complianceInfo)

    @staticmethod
    def _read_color_port(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlColor:
        tag_name = reader.local_name
        result = None
        while reader.read_child(tag_name):
            name = reader.local_name
            if name in ("hslClr", "prstClr", "schemeClr", "scrgbClr", "srgbClr", "sysClr"):
                # If the property is already initialized
                # then overwrite it. It gives a possibility to
                # use color defined by the latest color tag.
                tmp = DmlColorReader.read(reader, complianceInfo)
                if tmp is not None:
                    result = tmp
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)
        return result

    def read_core(self) -> DmlColor:
        name = self.__reader.local_name
        if name == "hslClr":
            return self.read_hsl_color()
        if name == "prstClr":
            return self.read_preset_color()
        if name == "schemeClr":
            return self.read_scheme_color()
        if name == "scrgbClr":
            return self.read_percentage_rgb_color()
        if name == "srgbClr":
            return self.read_hex_rgb_color()
        if name == "sysClr":
            return self.read_system_color()
        DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)
        return None

    def read_hex_rgb_color(self) -> DmlColor:
        color = DmlHexRgbColor()
        color.value = self.__reader.read_attribute("")
        color.color_index = AnyXmlReader.read_attribute(self.__reader, "legacySpreadsheetColorIndex", None)
        color.color_modifiers = self._read_modifier_list()
        return color

    def read_hsl_color(self) -> DmlColor:
        color = DmlHslColor()
        color.hue = DmlAngle(self.__reader.read_int_attribute("hue", 0))
        color.luminance = from_percent_or_dml_percent(
            AnyXmlReader.read_attribute(self.__reader, "lum", ""), self.__compliance_info)
        color.saturation = from_percent_or_dml_percent(
            AnyXmlReader.read_attribute(self.__reader, "sat", ""), self.__compliance_info)
        color.color_modifiers = self._read_modifier_list()
        return color

    def read_hue(self, colorModifiers: list[IDmlColorModifier]) -> None:
        modificator = DmlHue()
        modificator.value = DmlAngle(self.__reader.read_double_attribute(0.0))
        colorModifiers.append(modificator)

    def read_hue_offset(self, colorModifiers: list[IDmlColorModifier]) -> None:
        modificator = DmlHueOffset()
        modificator.value = DmlAngle(self.__reader.read_double_attribute(0.0))
        colorModifiers.append(modificator)

    @overload
    @staticmethod
    def read_modifiers(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo, /) -> list[IDmlColorModifier]: ...
    @overload
    @staticmethod
    def read_modifiers(self) -> list[IDmlColorModifier]: ...
    @staticmethod
    def read_modifiers(reader: NrxXmlReader = ..., complianceInfo: OoxmlComplianceInfo = ..., /) -> list[IDmlColorModifier]:
        if isinstance(reader, DmlColorReader):
            return reader._read_modifier_list()
        color_reader = DmlColorReader(reader, complianceInfo)
        return color_reader._read_modifier_list()

    def _read_modifier_list(self) -> list[IDmlColorModifier]:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_modifier_list(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_modifier_list_port()

    def _read_modifier_list_port(self) -> list[IDmlColorModifier]:
        modifiers: list[IDmlColorModifier] = []
        tag_name = self.__reader.local_name
        while self.__reader.read_child(tag_name):
            name = self.__reader.local_name
            if name == "alpha":
                modifiers.append(self.read_percentage_based_modifier(DmlAlpha()))
            elif name == "alphaMod":
                modifiers.append(self.read_percentage_based_modifier(DmlAlphaModulation()))
            elif name == "alphaOff":
                modifiers.append(self.read_percentage_based_modifier(DmlAlphaOffset()))
            elif name == "blue":
                modifiers.append(self.read_percentage_based_modifier(DmlBlue()))
            elif name == "blueMod":
                modifiers.append(self.read_percentage_based_modifier(DmlBlueModulation()))
            elif name == "blueOff":
                modifiers.append(self.read_percentage_based_modifier(DmlBlueOffset()))
            elif name == "comp":
                modifiers.append(DmlComplement())
            elif name == "gamma":
                modifiers.append(DmlGamma())
            elif name == "gray":
                modifiers.append(DmlGray())
            elif name == "green":
                modifiers.append(self.read_percentage_based_modifier(DmlGreen()))
            elif name == "greenMod":
                modifiers.append(self.read_percentage_based_modifier(DmlGreenModulation()))
            elif name == "greenOff":
                modifiers.append(self.read_percentage_based_modifier(DmlGreenOffset()))
            elif name == "hue":
                self.read_hue(modifiers)
            elif name == "hueMod":
                modifiers.append(self.read_percentage_based_modifier(DmlHueModulation()))
            elif name == "hueOff":
                self.read_hue_offset(modifiers)
            elif name == "inv":
                modifiers.append(DmlInverse())
            elif name == "invGamma":
                modifiers.append(DmlInverseGamma())
            elif name == "lum":
                modifiers.append(self.read_percentage_based_modifier(DmlLuminance()))
            elif name == "lumMod":
                modifiers.append(self.read_percentage_based_modifier(DmlLuminanceModulation()))
            elif name == "lumOff":
                modifiers.append(self.read_percentage_based_modifier(DmlLuminanceOffset()))
            elif name == "red":
                modifiers.append(self.read_percentage_based_modifier(DmlRed()))
            elif name == "redMod":
                modifiers.append(self.read_percentage_based_modifier(DmlRedModulation()))
            elif name == "redOff":
                modifiers.append(self.read_percentage_based_modifier(DmlRedOffset()))
            elif name == "sat":
                modifiers.append(self.read_percentage_based_modifier(DmlSaturation()))
            elif name == "satMod":
                modifiers.append(self.read_percentage_based_modifier(DmlSaturationModulation()))
            elif name == "satOff":
                modifiers.append(self.read_percentage_based_modifier(DmlSaturationOffset()))
            elif name == "shade":
                modifiers.append(self.read_percentage_based_modifier(DmlShade()))
            elif name == "tint":
                modifiers.append(self.read_percentage_based_modifier(DmlTint()))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__reader)
        return modifiers

    def read_percentage_based_modifier(self, modifier: DmlPercentageBasedColorModifier) -> DmlPercentageBasedColorModifier:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_percentage_based_modifier(self, modifier)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_percentage_based_modifier_port(modifier)

    def _read_percentage_based_modifier_port(self, modifier: DmlPercentageBasedColorModifier) -> DmlPercentageBasedColorModifier:
        modifier.value = from_percent_or_dml_percent(self.__reader.read_attribute(""), self.__compliance_info)
        return modifier

    def read_percentage_rgb_color(self) -> DmlColor:
        color = DmlPercentageRgbColor()
        color.r = from_percent_or_dml_percent(
            AnyXmlReader.read_attribute(self.__reader, "r", ""), self.__compliance_info)
        color.g = from_percent_or_dml_percent(
            AnyXmlReader.read_attribute(self.__reader, "g", ""), self.__compliance_info)
        color.b = from_percent_or_dml_percent(
            AnyXmlReader.read_attribute(self.__reader, "b", ""), self.__compliance_info)
        color.color_modifiers = self._read_modifier_list()
        return color

    def read_preset_color(self) -> DmlColor:
        color = DmlPresetColor()
        color.value = self.__reader.read_attribute("")
        color.color_modifiers = self._read_modifier_list()
        return color

    def read_scheme_color(self) -> DmlColor:
        value = self.__reader.read_attribute("")
        if value == "phClr":
            # This color can appear in theme.
            placeholder_color = DmlPlaceholderColor()
            placeholder_color.color_modifiers = self._read_modifier_list()
            return placeholder_color

        color = DmlSchemeColor()
        color.value = from_string(value)
        color.color_modifiers = self._read_modifier_list()
        return color

    def read_system_color(self) -> DmlColor:
        color = DmlSystemColor()
        color.value = self.__reader.read_attribute("")
        color.last_color = AnyXmlReader.read_attribute(self.__reader, "lastClr", "")
        color.color_modifiers = self._read_modifier_list()
        return color