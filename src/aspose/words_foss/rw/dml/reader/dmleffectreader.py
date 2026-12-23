from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphabileveleffect import DmlAlphaBiLevelEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphaceilingeffect import DmlAlphaCeilingEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphaflooreffect import DmlAlphaFloorEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphainverseeffect import DmlAlphaInverseEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulateeffect import DmlAlphaModulateEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulatefixedeffect import DmlAlphaModulateFixedEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphareplaceeffect import DmlAlphaReplaceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlbileveleffect import DmlBiLevelEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlblureffect import DmlBlurEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlcolorchangeeffect import DmlColorChangeEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlcolorreplaceeffect import DmlColorReplaceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlduotoneeffect import DmlDuotoneEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlfilloverlayeffect import DmlFillOverlayEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlgrayscaleeffect import DmlGrayScaleEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlhuesaturationluminanceeffect import DmlHueSaturationLuminanceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlluminanceeffect import DmlLuminanceEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmltinteffect import DmlTintEffect
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    DmlAlphaBiLevelEffect = _lazy_import(globals(), 'DmlAlphaBiLevelEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphabileveleffect', 'DmlAlphaBiLevelEffect')
    DmlAlphaCeilingEffect = _lazy_import(globals(), 'DmlAlphaCeilingEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphaceilingeffect', 'DmlAlphaCeilingEffect')
    DmlAlphaFloorEffect = _lazy_import(globals(), 'DmlAlphaFloorEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphaflooreffect', 'DmlAlphaFloorEffect')
    DmlAlphaInverseEffect = _lazy_import(globals(), 'DmlAlphaInverseEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphainverseeffect', 'DmlAlphaInverseEffect')
    DmlAlphaModulateEffect = _lazy_import(globals(), 'DmlAlphaModulateEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulateeffect', 'DmlAlphaModulateEffect')
    DmlAlphaModulateFixedEffect = _lazy_import(globals(), 'DmlAlphaModulateFixedEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulatefixedeffect', 'DmlAlphaModulateFixedEffect')
    DmlAlphaReplaceEffect = _lazy_import(globals(), 'DmlAlphaReplaceEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphareplaceeffect', 'DmlAlphaReplaceEffect')
    DmlBiLevelEffect = _lazy_import(globals(), 'DmlBiLevelEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlbileveleffect', 'DmlBiLevelEffect')
    DmlBlurEffect = _lazy_import(globals(), 'DmlBlurEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlblureffect', 'DmlBlurEffect')
    DmlColorChangeEffect = _lazy_import(globals(), 'DmlColorChangeEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlcolorchangeeffect', 'DmlColorChangeEffect')
    DmlColorReplaceEffect = _lazy_import(globals(), 'DmlColorReplaceEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlcolorreplaceeffect', 'DmlColorReplaceEffect')
    DmlDuotoneEffect = _lazy_import(globals(), 'DmlDuotoneEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlduotoneeffect', 'DmlDuotoneEffect')
    DmlFillOverlayEffect = _lazy_import(globals(), 'DmlFillOverlayEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlfilloverlayeffect', 'DmlFillOverlayEffect')
    DmlGrayScaleEffect = _lazy_import(globals(), 'DmlGrayScaleEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlgrayscaleeffect', 'DmlGrayScaleEffect')
    DmlHueSaturationLuminanceEffect = _lazy_import(globals(), 'DmlHueSaturationLuminanceEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlhuesaturationluminanceeffect', 'DmlHueSaturationLuminanceEffect')
    DmlLuminanceEffect = _lazy_import(globals(), 'DmlLuminanceEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlluminanceeffect', 'DmlLuminanceEffect')
    DmlTintEffect = _lazy_import(globals(), 'DmlTintEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmltinteffect', 'DmlTintEffect')


class DmlEffectReader(DmlReaderBase):
    def __init__(self) -> None:
        pass

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlEffect:
        local_name = reader.xml_reader.local_name
        if local_name == "biLevel":
            return DmlEffectReader.read_bi_level_effect(reader)
        if local_name == "clrChange":
            return DmlEffectReader.read_color_change_effect(reader)
        if local_name == "grayscl":
            return DmlEffectReader.read_gray_scale_effect()
        if local_name == "lum":
            return DmlEffectReader.read_luminance_effect(reader)
        if local_name == "duotone":
            return DmlEffectReader.read_duotone_effect(reader)
        if local_name == "blur":
            return DmlEffectReader.read_blur_effect(reader)
        if local_name == "alphaBiLevel":
            return DmlEffectReader.read_alpha_bi_level_effect(reader)
        if local_name == "alphaCeiling":
            return DmlAlphaCeilingEffect()
        if local_name == "alphaFloor":
            return DmlAlphaFloorEffect()
        if local_name == "alphaInv":
            return DmlEffectReader.read_alpha_invese_effect(reader)
        if local_name == "alphaMod":
            return DmlEffectReader.read_alpha_modulate_effect(reader)
        if local_name == "alphaModFix":
            return DmlEffectReader.read_alpha_modulate_fixed_effect(reader)
        if local_name == "alphaRepl":
            return DmlEffectReader.read_alpha_replace_effect(reader)
        if local_name == "clrRepl":
            return DmlEffectReader.read_color_replace_effect(reader)
        if local_name == "fillOverlay":
            return DmlEffectReader.read_fill_overlay_effect(reader)
        if local_name == "hsl":
            return DmlEffectReader.read_hue_saturation_luminance_effect(reader)
        if local_name == "tint":
            return DmlEffectReader.read_tint_effect(reader)
        DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)
        return None

    @staticmethod
    def read_alpha_bi_level_effect(reader: DocxDocumentReaderBase) -> DmlAlphaBiLevelEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        alpha_bi_level = DmlAlphaBiLevelEffect()
        alpha_bi_level.threshold = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("thresh", ""), compliance_info)
        return alpha_bi_level

    @staticmethod
    def read_alpha_invese_effect(reader: DocxDocumentReaderBase) -> DmlAlphaInverseEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        alpha_inverse = DmlAlphaInverseEffect()
        alpha_inverse.color = DmlColorReader.read(xml_reader, compliance_info)
        return alpha_inverse

    @staticmethod
    def read_alpha_modulate_effect(reader: DocxDocumentReaderBase) -> DmlAlphaModulateEffect:
        xml_reader = reader.xml_reader
        alpha_modulate = DmlAlphaModulateEffect()

        while xml_reader.read_child("alphaMod"):
            if xml_reader.local_name == "cont":
                while xml_reader.read_child("cont"):
                    # Children tag are effects tag.
                    # According to the specification in the container might be picture effects as well as shape effects,
                    # lets read only picture effects for now.
                    dml_effect = DmlEffectReader.read(reader)
                    if dml_effect is not None:
                        alpha_modulate.effects_container.append(dml_effect)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return alpha_modulate

    @staticmethod
    def read_alpha_modulate_fixed_effect(reader: DocxDocumentReaderBase) -> DmlAlphaModulateFixedEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        alpha_modulate_fixed = DmlAlphaModulateFixedEffect()

        # andrnosk: WORDSNET-11656 Default value for "amt" equals 100000, please see spec ECMA 376 Part4 p.5.1.10.6
        alpha_modulate_fixed.amount = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("amt", ""), 1.0, compliance_info)
        return alpha_modulate_fixed

    @staticmethod
    def read_alpha_replace_effect(reader: DocxDocumentReaderBase) -> DmlAlphaReplaceEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        alpha_replace = DmlAlphaReplaceEffect()
        alpha_replace.alpha = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("a", ""), compliance_info)
        return alpha_replace

    @staticmethod
    def read_bi_level_effect(reader: DocxDocumentReaderBase) -> DmlBiLevelEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        bi_level_effect = DmlBiLevelEffect()
        bi_level_effect.threshold = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("thresh", ""), compliance_info)
        return bi_level_effect

    @staticmethod
    def read_blur_effect(reader: DocxDocumentReaderBase) -> DmlBlurEffect:
        xml_reader = reader.xml_reader
        blur_effect = DmlBlurEffect()
        blur_effect.radius = xml_reader.read_double_attribute("rad", 0.0)
        blur_effect.grow = xml_reader.read_bool_attribute("grow", True)
        return blur_effect

    @staticmethod
    def read_brightness(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> float:
        # Change brightness ranges from (-1, 1) to (0, 1).
        percent_val = dmlpercentageutil.from_percent_or_dml_percent(
            xmlReader.read_attribute("bright", ""), complianceInfo)
        return (percent_val + 1) / 2

    @staticmethod
    def read_color_change_effect(reader: DocxDocumentReaderBase) -> DmlColorChangeEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        color_change_effect = DmlColorChangeEffect()
        color_change_effect.consider_alpha_values = xml_reader.read_bool_attribute("useA", True)
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "clrFrom":
                color_change_effect.source_color = DmlColorReader.read_color(xml_reader, compliance_info)
            elif name == "clrTo":
                color_change_effect.destination_color = DmlColorReader.read_color(xml_reader, compliance_info)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return color_change_effect

    @staticmethod
    def read_color_replace_effect(reader: DocxDocumentReaderBase) -> DmlColorReplaceEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        color_replace = DmlColorReplaceEffect()
        color_replace.color = DmlColorReader.read(xml_reader, compliance_info)
        return color_replace

    @staticmethod
    def read_contrast(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> float:
        # Change contrast ranges from (-1, 1) to (0, 1).
        percent_val = dmlpercentageutil.from_percent_or_dml_percent(
            xmlReader.read_attribute("contrast", ""), complianceInfo)
        return (percent_val + 1) / 2

    @staticmethod
    def read_duotone_effect(reader: DocxDocumentReaderBase) -> DmlDuotoneEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        duotone_effect = DmlDuotoneEffect()

        tag_name = xml_reader.local_name

        # Read the first color.
        if xml_reader.read_child(tag_name):
            duotone_effect.color_1 = DmlColorReader.read(xml_reader, compliance_info)

        # Read the second color.
        if xml_reader.read_child(tag_name):
            duotone_effect.color_2 = DmlColorReader.read(xml_reader, compliance_info)

        return duotone_effect

    @staticmethod
    def read_fill_overlay_effect(reader: DocxDocumentReaderBase) -> DmlFillOverlayEffect:
        from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader

        xml_reader = reader.xml_reader
        fill_overlay = DmlFillOverlayEffect()
        fill_overlay.blend = dmlenum.dml_to_effect_blend_mode(xml_reader.read_attribute("blend", ""))

        while xml_reader.read_child("fillOverlay"):
            name = xml_reader.local_name
            if name in ("blipFill", "gradFill", "grpFill", "pattFill", "noFill", "solidFill"):
                fill_overlay.fill = DmlFillReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return fill_overlay

    @staticmethod
    def read_gray_scale_effect() -> DmlGrayScaleEffect:
        return DmlGrayScaleEffect()

    @staticmethod
    def read_hue_saturation_luminance_effect(reader: DocxDocumentReaderBase) -> DmlHueSaturationLuminanceEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        hsl = DmlHueSaturationLuminanceEffect()
        hsl.hue = DmlAngle(xml_reader.read_double_attribute("hue", 0.0))
        hsl.luminance = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("lum", ""), compliance_info)
        hsl.saturation = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("sat", ""), compliance_info)
        return hsl

    @staticmethod
    def read_luminance_effect(reader: DocxDocumentReaderBase) -> DmlLuminanceEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        luminance_effect = DmlLuminanceEffect()
        luminance_effect.brightness = DmlEffectReader.read_brightness(xml_reader, compliance_info)
        luminance_effect.contrast = DmlEffectReader.read_contrast(xml_reader, compliance_info)
        return luminance_effect

    @staticmethod
    def read_tint_effect(reader: DocxDocumentReaderBase) -> DmlTintEffect:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        tint = DmlTintEffect()
        tint.amount = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("amt", ""), compliance_info)
        tint.hue = dmlpercentageutil.from_percent_or_dml_percent(
            xml_reader.read_attribute("hue", ""), compliance_info)
        return tint