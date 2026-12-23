from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from aspose.words_foss.model.drawing.core.dml.fills.dmllineargradient import DmlLinearGradient
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_theme
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphaceilingeffect import DmlAlphaCeilingEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphaflooreffect import DmlAlphaFloorEffect
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch import DmlBlipFillStretch
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile import DmlBlipFillTile
    from aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate import DmlCompressionState
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
    from aspose.words_foss.rw.dml.reader.dmleffectreader import DmlEffectReader
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgroupfill import DmlGroupFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathgradient import DmlPathGradient
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype import DmlPathShadeType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode import DmlTileFlipMode
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlAlphaCeilingEffect = _lazy_import(globals(), 'DmlAlphaCeilingEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphaceilingeffect', 'DmlAlphaCeilingEffect')
    DmlAlphaFloorEffect = _lazy_import(globals(), 'DmlAlphaFloorEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphaflooreffect', 'DmlAlphaFloorEffect')
    DmlBlip = _lazy_import(globals(), 'DmlBlip', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblip', 'DmlBlip')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlBlipFillStretch = _lazy_import(globals(), 'DmlBlipFillStretch', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch', 'DmlBlipFillStretch')
    DmlBlipFillTile = _lazy_import(globals(), 'DmlBlipFillTile', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile', 'DmlBlipFillTile')
    DmlEffectReader = _lazy_import(globals(), 'DmlEffectReader', 'aspose.words_foss.rw.dml.reader.dmleffectreader', 'DmlEffectReader')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    DmlGroupFill = _lazy_import(globals(), 'DmlGroupFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgroupfill', 'DmlGroupFill')
    DmlPathGradient = _lazy_import(globals(), 'DmlPathGradient', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathgradient', 'DmlPathGradient')
    DmlPatternFill = _lazy_import(globals(), 'DmlPatternFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill', 'DmlPatternFill')
    DmlPercentageOffsetRectangle = _lazy_import(globals(), 'DmlPercentageOffsetRectangle', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle', 'DmlPercentageOffsetRectangle')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')


class DmlFillReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        super().__init__()
        self.__document_reader: DocxDocumentReaderBase = reader

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__document_reader.compliance_info

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlFill:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_fill(reader)
            if result is not _fast_paths.DECLINED:
                return result
        return DmlFillReader._read_fill_port(reader)

    @staticmethod
    def _read_fill_port(reader: DocxDocumentReaderBase) -> DmlFill:
        fill_reader = DmlFillReader(reader)
        return fill_reader.read_core()

    def read_alignment(self) -> DmlRectangleAlignment:
        return dmlenum.dml_to_rectangle_alignment(
            self.xml_reader.read_attribute("algn", ""))

    @staticmethod
    def read_blip(reader: DocxDocumentReaderBase) -> DmlBlip:
        blip = DmlBlip()
        blip.compression_state = DmlFillReader.read_compression_state(reader.xml_reader)
        blip.document = reader.document

        embed = reader.xml_reader.read_attribute("embed", "")
        if stringutil.has_chars(embed):
            blip.embed_image = reader.get_bin_data(embed)

        link = reader.xml_reader.read_attribute("link", "")
        if stringutil.has_chars(link):
            blip.image_link = reader.get_relationship_target(link)

        DmlFillReader.read_blip_children(blip, reader)
        return blip

    @staticmethod
    def read_blip_children(blip: DmlBlip, reader: DocxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader

        effects: list[DmlEffect] = []
        xml_reader = reader.xml_reader

        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            local = xml_reader.local_name
            if local == "extLst":
                blip.extensions = DmlExtensionListReader.read(reader)
            elif local == "biLevel":
                effects.append(DmlEffectReader.read_bi_level_effect(reader))
            elif local == "clrChange":
                effects.append(DmlEffectReader.read_color_change_effect(reader))
            elif local == "grayscl":
                effects.append(DmlEffectReader.read_gray_scale_effect())
            elif local == "lum":
                effects.append(DmlEffectReader.read_luminance_effect(reader))
            elif local == "duotone":
                effects.append(DmlEffectReader.read_duotone_effect(reader))
            elif local == "blur":
                effects.append(DmlEffectReader.read_blur_effect(reader))
            elif local == "alphaBiLevel":
                effects.append(DmlEffectReader.read_alpha_bi_level_effect(reader))
            elif local == "alphaCeiling":
                effects.append(DmlAlphaCeilingEffect())
            elif local == "alphaFloor":
                effects.append(DmlAlphaFloorEffect())
            elif local == "alphaInv":
                effects.append(DmlEffectReader.read_alpha_invese_effect(reader))
            elif local == "alphaMod":
                effects.append(DmlEffectReader.read_alpha_modulate_effect(reader))
            elif local == "alphaModFix":
                effects.append(DmlEffectReader.read_alpha_modulate_fixed_effect(reader))
            elif local == "alphaRepl":
                effects.append(DmlEffectReader.read_alpha_replace_effect(reader))
            elif local == "clrRepl":
                effects.append(DmlEffectReader.read_color_replace_effect(reader))
            elif local == "fillOverlay":
                effects.append(DmlEffectReader.read_fill_overlay_effect(reader))
            elif local == "hsl":
                effects.append(DmlEffectReader.read_hue_saturation_luminance_effect(reader))
            elif local == "tint":
                effects.append(DmlEffectReader.read_tint_effect(reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        blip.effects = effects

    def read_blip_fill(self) -> DmlBlipFill:
        fill = DmlBlipFill()
        fill.dots_per_inch = self.xml_reader.read_u_int_attribute("dpi", 0)
        fill.rotate_with_shape = self.xml_reader.read_bool_attribute("rotWithShape", True)

        while self.xml_reader.read_child("blipFill"):
            local = self.xml_reader.local_name
            if local == "blip":
                fill.blip = DmlFillReader.read_blip(self.__document_reader)
            elif local == "srcRect":
                fill.source_rectangle = self.read_percentage_offset_rectangle()
            elif local == "stretch":
                fill.blip_fill_mode = self.read_stretch()
            elif local == "tile":
                fill.blip_fill_mode = self.read_tile()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return fill

    @staticmethod
    def read_compression_state(xmlReader: NrxXmlReader) -> DmlCompressionState:
        return dmlenum.dml_to_compression_state(xmlReader.read_attribute("cstate", ""))

    def read_core(self) -> DmlFill:
        local = self.xml_reader.local_name
        if local == "blipFill":
            return self.read_blip_fill()
        if local == "gradFill":
            return self.read_gradient_fill()
        if local == "grpFill":
            return DmlFillReader.read_group_fill()
        if local == "noFill":
            return DmlFillReader.read_no_fill()
        if local == "pattFill":
            return self.read_pattern_fill()
        if local == "solidFill":
            return self.read_solid_fill()
        DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return None

    def read_gradient_fill(self) -> DmlGradientFill:
        fill = DmlGradientFill()
        fill.tile_flip_mode = self.read_tile_flip_attribute()

        # WORDSNET-17952 The default value for "rotate with shape" flag is "true".
        fill.rotate_with_shape = self.xml_reader.read_bool_attribute("rotWithShape", True)

        self.read_gradient_fill_child(fill)

        return fill

    def read_gradient_fill_child(self, fill: DmlGradientFill) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_gradient_fill_child(self, fill) is not _fast_paths.DECLINED:
                return
        self._read_gradient_fill_child_port(fill)

    def _read_gradient_fill_child_port(self, fill: DmlGradientFill) -> None:
        while self.xml_reader.read_child("gradFill"):
            local = self.xml_reader.local_name
            if local == "gsLst":
                fill.gradient_stops = self.read_gradient_stops()
            elif local == "lin":
                fill.gradient = self.read_linear_gradient()
            elif local == "path":
                fill.gradient = self.read_path_gradient()
            elif local == "tileRect":
                fill.tile_rectangle = self.read_percentage_offset_rectangle()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_gradient_stop(self) -> DmlGradientStop:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_gradient_stop(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_gradient_stop_port()

    def _read_gradient_stop_port(self) -> DmlGradientStop:
        gradient_stop = DmlGradientStop()
        gradient_stop.position = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("pos", ""), self.compliance_info)
        # Children tags are colors
        gradient_stop.color = DmlColorReader.read_color(
            self.xml_reader, self.compliance_info)
        return gradient_stop

    def read_gradient_stops(self) -> list[DmlGradientStop]:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_gradient_stops(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_gradient_stops_port()

    def _read_gradient_stops_port(self) -> list[DmlGradientStop]:
        gradient_stops: list[DmlGradientStop] = []
        while self.xml_reader.read_child("gsLst"):
            local = self.xml_reader.local_name
            if local == "gs":
                gs = self.read_gradient_stop()
                gs.original_order = len(gradient_stops)
                gradient_stops.append(gs)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        # WORDSNET-9594 and WORDSNET-22003: gradient stops are kept in their
        # original order; they are not sorted here.
        return gradient_stops

    @staticmethod
    def read_group_fill() -> DmlGroupFill:
        return DmlGroupFill()

    def read_linear_gradient(self) -> DmlLinearGradient:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_linear_gradient(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_linear_gradient_port()

    def _read_linear_gradient_port(self) -> DmlLinearGradient:
        fill = DmlLinearGradient()
        fill.angle = DmlAngle(self.xml_reader.read_double_attribute("ang", 0.0))
        fill.is_scaled = self.xml_reader.read_bool_attribute("scaled", False)
        return fill

    @staticmethod
    def read_no_fill() -> DmlNoFill:
        return DmlNoFill()

    def read_path_gradient(self) -> DmlPathGradient:
        path_gradient = DmlPathGradient()
        path_gradient.path = self.read_path_shade_type()
        while self.xml_reader.read_child("path"):
            local = self.xml_reader.local_name
            if local == "fillToRect":
                path_gradient.fill_to_rectangle = self.read_percentage_offset_rectangle()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return path_gradient

    def read_path_shade_type(self) -> DmlPathShadeType:
        value = self.xml_reader.read_attribute("path", "")
        return dmlenum.dml_to_path_shade_type(value)

    def read_pattern_fill(self) -> DmlPatternFill:
        fill = DmlPatternFill()
        fill.fill_preset_pattern = self.read_pattern_type()
        while self.xml_reader.read_child("pattFill"):
            local = self.xml_reader.local_name
            if local == "bgClr":
                # Children tags are colors
                fill.background_color = DmlColorReader.read_color(
                    self.xml_reader, self.compliance_info)
            elif local == "fgClr":
                # Children tags are colors
                fill.foreground_color = DmlColorReader.read_color(
                    self.xml_reader, self.compliance_info)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return fill

    def read_pattern_type(self) -> PatternType:
        value = self.xml_reader.read_attribute("prst", "")
        return dmlenum.dml_to_pattern_type(value)

    def read_percentage_offset_rectangle(self) -> DmlPercentageOffsetRectangle:
        fill_to_rectangle = DmlPercentageOffsetRectangle()
        fill_to_rectangle.bottom_offset = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("b", ""), self.compliance_info)
        fill_to_rectangle.top_offset = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("t", ""), self.compliance_info)
        fill_to_rectangle.left_offset = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("l", ""), self.compliance_info)
        fill_to_rectangle.right_offset = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("r", ""), self.compliance_info)
        return fill_to_rectangle

    def read_solid_fill(self) -> DmlSolidFill:
        # WORDSNET-10911 If color of solid fill is not specified, treat as there is no fill at all.
        fill_color = DmlColorReader.read_color(self.xml_reader, self.compliance_info)
        if fill_color is None:
            return None

        fill = DmlSolidFill()
        fill.color = fill_color
        return fill

    def read_stretch(self) -> DmlBlipFillStretch:
        blip_fill_stretch = DmlBlipFillStretch()
        while self.xml_reader.read_child("stretch"):
            local = self.xml_reader.local_name
            if local == "fillRect":
                blip_fill_stretch.fill_rectangle = self.read_percentage_offset_rectangle()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return blip_fill_stretch

    @staticmethod
    def read_text_fill(reader: DocxDocumentReaderBase) -> DmlFill:
        fill_reader = DmlFillReader(reader)

        element = reader.xml_reader.local_name
        while reader.xml_reader.read_child(element):
            fill = fill_reader.read_text_fill_core()
            if fill is not None:
                return fill

        return None

    def read_text_fill_core(self) -> DmlFill:
        local = self.xml_reader.local_name
        if local == "gradFill":
            return self.read_gradient_fill()
        if local == "noFill":
            return DmlFillReader.read_no_fill()
        if local == "solidFill":
            return self.read_solid_fill()
        DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return None

    @staticmethod
    def read_text_outline_fill(reader: DocxDocumentReaderBase) -> DmlFill:
        fill_reader = DmlFillReader(reader)
        return fill_reader.read_text_fill_core()

    def read_tile(self) -> DmlBlipFillTile:
        tile = DmlBlipFillTile()
        tile.alignment = self.read_alignment()
        tile.tile_flip_mode = self.read_tile_flip_attribute()
        tile.horizontal_ratio = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("sx", ""), 1.0, self.compliance_info)
        tile.vertical_ratio = dmlpercentageutil.from_percent_or_dml_percent(
            self.xml_reader.read_attribute("sy", ""), 1.0, self.compliance_info)
        tile.horizontal_offset = self.xml_reader.read_attribute_as_emus(
            "tx", 0.0, self.compliance_info)
        tile.vertical_offset = self.xml_reader.read_attribute_as_emus(
            "ty", 0.0, self.compliance_info)
        return tile

    def read_tile_flip_attribute(self) -> DmlTileFlipMode:
        value = self.xml_reader.read_attribute("flip", "")
        return dmlenum.dml_to_tile_flip_mode(value)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader