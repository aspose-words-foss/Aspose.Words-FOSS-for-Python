from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base.language import Language
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import from_percent_or_dml_percent
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmlscene3dreader import DmlScene3DReader
from aspose.words_foss.rw.dml.reader.dmlshapeeffectreader import DmlShapeEffectReader
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import mathutil
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_capitalization
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_shape_text_orientation
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_anchoring_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_horizontal_overflow_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_strike
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_underline_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_vertical_overflow_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_wrapping_type
    from aspose.words_foss.rw.dml.reader.dmlhlinkreader import DmlHlinkReader
    from aspose.words_foss.model.drawing.core.dml.text.dmlnoautofitmode import DmlNoAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.dmlnormalautofitmode import DmlNormalAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.dmlpercentagetextspacing import DmlPercentageTextSpacing
    from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import to_dml_percent
    from aspose.words_foss.model.drawing.core.dml.text.dmlpointstextspacing import DmlPointsTextSpacing
    from aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode import DmlShapeAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletcolor import DmlTextBulletColor
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsize import DmlTextBulletSize
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsizetype import DmlTextBulletSizeType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder import DmlTextColumnOrder
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    dml_to_capitalization = _lazy_import(globals(), 'dml_to_capitalization', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_capitalization')
    dml_to_shape_text_orientation = _lazy_import(globals(), 'dml_to_shape_text_orientation', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_shape_text_orientation')
    dml_to_text_anchoring_type = _lazy_import(globals(), 'dml_to_text_anchoring_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_anchoring_type')
    dml_to_text_horizontal_overflow_type = _lazy_import(globals(), 'dml_to_text_horizontal_overflow_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_horizontal_overflow_type')
    dml_to_text_strike = _lazy_import(globals(), 'dml_to_text_strike', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_strike')
    dml_to_text_underline_type = _lazy_import(globals(), 'dml_to_text_underline_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_underline_type')
    dml_to_text_vertical_overflow_type = _lazy_import(globals(), 'dml_to_text_vertical_overflow_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_vertical_overflow_type')
    dml_to_text_wrapping_type = _lazy_import(globals(), 'dml_to_text_wrapping_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_wrapping_type')
    DmlHlinkReader = _lazy_import(globals(), 'DmlHlinkReader', 'aspose.words_foss.rw.dml.reader.dmlhlinkreader', 'DmlHlinkReader')
    DmlNoAutoFitMode = _lazy_import(globals(), 'DmlNoAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlnoautofitmode', 'DmlNoAutoFitMode')
    DmlNormalAutoFitMode = _lazy_import(globals(), 'DmlNormalAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlnormalautofitmode', 'DmlNormalAutoFitMode')
    DmlPercentageTextSpacing = _lazy_import(globals(), 'DmlPercentageTextSpacing', 'aspose.words_foss.model.drawing.core.dml.text.dmlpercentagetextspacing', 'DmlPercentageTextSpacing')
    to_dml_percent = _lazy_import(globals(), 'to_dml_percent', 'aspose.words_foss.model.drawing.core.dml.dmlpercentageutil', 'to_dml_percent')
    DmlPointsTextSpacing = _lazy_import(globals(), 'DmlPointsTextSpacing', 'aspose.words_foss.model.drawing.core.dml.text.dmlpointstextspacing', 'DmlPointsTextSpacing')
    DmlShapeAutoFitMode = _lazy_import(globals(), 'DmlShapeAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode', 'DmlShapeAutoFitMode')
    DmlTextBulletColor = _lazy_import(globals(), 'DmlTextBulletColor', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletcolor', 'DmlTextBulletColor')
    DmlTextBulletSize = _lazy_import(globals(), 'DmlTextBulletSize', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsize', 'DmlTextBulletSize')
    DmlTextBulletSizeType = _lazy_import(globals(), 'DmlTextBulletSizeType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsizetype', 'DmlTextBulletSizeType')
    DmlTextColumnOrder = _lazy_import(globals(), 'DmlTextColumnOrder', 'aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder', 'DmlTextColumnOrder')
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextspacing import DmlTextSpacing
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo


class DmlTextShapeReader_partial_part_1:
    @staticmethod
    def read_bullet_color(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlTextBulletColor:
        bullet_color = DmlTextBulletColor()

        name = xmlReader.local_name
        if name == "buClr":
            bullet_color.color = DmlColorReader.read_color(xmlReader, complianceInfo)
        elif name == "buClrTx":
            pass
        else:
            pass

        return bullet_color

    @staticmethod
    def read_bullet_size(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlTextBulletSize:
        value = 0.0
        size_type = DmlTextBulletSizeType.FolowText

        name = xmlReader.local_name
        if name == "buSzPct":
            as_fraction = from_percent_or_dml_percent(xmlReader.read_attribute(""), 1.0, complianceInfo)
            value = to_dml_percent(as_fraction)
            size_type = DmlTextBulletSizeType.Percentage
        elif name == "buSzPts":
            value = xmlReader.read_double_attribute(1.0)
            size_type = DmlTextBulletSizeType.Points
        elif name == "buSzTx":
            pass
        else:
            pass

        return DmlTextBulletSize(value, size_type)

    @staticmethod
    def read_run_properties(properties: DmlRunProperties, reader: DocxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader

        xml_reader = reader.xml_reader
        local_name = xml_reader.local_name
        compliance_info = reader.compliance_info

        # Read attributes.
        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "altLang":
                properties.alternative_language = Language(localeconverter.docx_tag_to_locale(xml_reader.value))
            elif name == "b":
                properties.bold = xml_reader.value_as_bool
            elif name == "baseline":
                properties.baseline = from_percent_or_dml_percent(xml_reader.value, compliance_info)
            elif name == "bmk":
                properties.bookmark_link_target = xml_reader.value
            elif name == "cap":
                properties.capitalization = dml_to_capitalization(xml_reader.value)
            elif name == "dirty":
                properties.is_dirty = xml_reader.value_as_bool
            elif name == "err":
                properties.has_spelling_error = xml_reader.value_as_bool
            elif name == "i":
                properties.italics = xml_reader.value_as_bool
            elif name == "kern":
                properties.kerning = DmlTextPoints(xml_reader.value_as_int)
            elif name == "kumimoji":
                properties.kumimoji = xml_reader.value_as_bool
            elif name == "lang":
                properties.language = Language(localeconverter.docx_tag_to_locale(xml_reader.value))
            elif name == "noProof":
                properties.no_proofing = xml_reader.value_as_bool
            elif name == "normalizeH":
                properties.normalize_heights = xml_reader.value_as_bool
            elif name == "smtClean":
                properties.smart_tags_clean = xml_reader.value_as_bool
            elif name == "smtId":
                properties.smart_tag_id = xml_reader.value_as_u_int
            elif name == "spc":
                properties.spacing = DmlTextPoints(xml_reader.get_value_as_100_ths_of_point(compliance_info))
            elif name == "strike":
                properties.strikethrough = dml_to_text_strike(xml_reader.value)
            elif name == "sz":
                properties.font_size = DmlTextPoints(xml_reader.value_as_int)
            elif name == "u":
                properties.underline = dml_to_text_underline_type(xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        while xml_reader.read_child(local_name):
            name = xml_reader.local_name
            if name in ("blipFill", "gradFill", "grpFill", "noFill", "pattFill", "solidFill"):
                properties.fill = DmlFillReader.read(reader)
            elif name == "ln":
                properties.outline = DmlOutlineReader.read(reader)
            elif name == "highlight":
                while xml_reader.read_child("highlight"):
                    properties.highlight_color = DmlColorReader.read(xml_reader, compliance_info)
            elif name == "cs":
                properties.complex_script_font = DmlTextShapeReader.read_font(xml_reader)
            elif name == "ea":
                properties.east_asian_font = DmlTextShapeReader.read_font(xml_reader)
            elif name == "sym":
                properties.symbol_font = DmlTextShapeReader.read_font(xml_reader)
            elif name == "latin":
                properties.latin_font = DmlTextShapeReader.read_font(xml_reader)
            elif name == "effectLst":
                properties.effects = DmlShapeEffectReader.read_effects(reader, False, False)
            elif name == "effectDag":
                properties.effects = DmlShapeEffectReader.read_effects(reader, False, True)
            elif name == "hlinkClick":
                properties.hlink_click = DmlHlinkReader.read(reader)
            elif name == "hlinkMouseOver":
                properties.hlink_hover = DmlHlinkReader.read(reader)
            elif name == "uFill":
                properties.underline_fill = DmlTextShapeReader.read_underline_fill(reader)
            elif name == "uFillTx":
                properties.underline_fill_tx = True
            elif name == "uLn":
                properties.underline_stroke = DmlOutlineReader.read(reader)
            elif name == "uLnTx":
                properties.underline_stroke_tx = True
            elif name == "rtl":
                properties.right_to_left_flow_direction = True
            elif name == "extLst":
                properties.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_text_body_properties(reader: DocxDocumentReaderBase, props: DmlTextBodyProperties, complianceInfo: OoxmlComplianceInfo) -> None:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader

        xml_reader = reader.xml_reader

        # Read attributes.
        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "anchor":
                props.anchor = dml_to_text_anchoring_type(xml_reader.value)
            elif name == "anchorCtr":
                props.anchor_center = xml_reader.value_as_bool
            elif name == "bIns":
                props.bottom_inset = mathutil.double_to_int(xml_reader.get_value_as_emus(complianceInfo))
            elif name == "lIns":
                props.left_inset = mathutil.double_to_int(xml_reader.get_value_as_emus(complianceInfo))
            elif name == "tIns":
                props.top_inset = mathutil.double_to_int(xml_reader.get_value_as_emus(complianceInfo))
            elif name == "rIns":
                props.right_inset = mathutil.double_to_int(xml_reader.get_value_as_emus(complianceInfo))
            elif name == "forceAA":
                props.force_anti_alias = xml_reader.value_as_bool
            elif name == "fromWordArt":
                props.from_word_art = xml_reader.value_as_bool
            elif name == "rot":
                props.rotation = DmlAngle(xml_reader.value_as_double)
            elif name == "numCol":
                props.column_number = xml_reader.value_as_int
            elif name == "rtlCol":
                props.column_order = (
                    DmlTextColumnOrder.RightToLeft if xml_reader.value_as_bool else DmlTextColumnOrder.LeftToRight
                )
            elif name == "spcCol":
                props.space_between_columns = xml_reader.value_as_int
            elif name == "compatLnSpc":
                props.use_compatible_line_spacing = xml_reader.value_as_bool
            elif name == "spcFirstLastPara":
                props.are_first_and_last_paragraphs_use_spacing = xml_reader.value_as_bool
            elif name == "horzOverflow":
                props.text_horizontal_overflow = dml_to_text_horizontal_overflow_type(xml_reader.value)
            elif name == "upright":
                props.is_text_upright = xml_reader.value_as_bool
            elif name == "vert":
                props.text_orientation = dml_to_shape_text_orientation(xml_reader.value)
            elif name == "vertOverflow":
                props.text_vertical_overflow = dml_to_text_vertical_overflow_type(xml_reader.value)
            elif name == "wrap":
                props.text_wrapping_type = dml_to_text_wrapping_type(xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        # Read children
        while xml_reader.read_child("bodyPr"):
            name = xml_reader.local_name
            if name == "noAutofit":
                props.auto_fit_mode = DmlNoAutoFitMode()
            elif name == "normAutofit":
                normal_auto_fit = DmlNormalAutoFitMode()
                normal_auto_fit.font_scale = from_percent_or_dml_percent(
                    AnyXmlReader.read_attribute(xml_reader, "fontScale", ""), 1.0, complianceInfo)
                normal_auto_fit.line_space_reduction = from_percent_or_dml_percent(
                    AnyXmlReader.read_attribute(xml_reader, "lnSpcReduction", ""), complianceInfo)
                props.auto_fit_mode = normal_auto_fit
            elif name == "spAutoFit":
                props.auto_fit_mode = DmlShapeAutoFitMode()
            elif name == "prstTxWarp":
                DmlTextShapeReader.read_preset_text_wrap(props, xml_reader, complianceInfo)
            elif name == "scene3d":
                props.scene_3_d_properties = DmlScene3DReader.read_scene_3_d_properties(reader, complianceInfo)
            elif name == "sp3d":
                props.shape_3_d_properties = DmlScene3DReader.read_shape_3_d_properties(reader, complianceInfo)
            elif name == "extLst":
                props.extensions = DmlExtensionListReader.read(reader)
            elif name == "flatTx":
                DmlReaderBase.warn_not_supported_and_ignore_element(xml_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_text_spacing(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlTextSpacing:
        result = None
        parent_element = reader.local_name
        while reader.read_child(parent_element):
            name = reader.local_name
            if name == "spcPct":
                value = from_percent_or_dml_percent(reader.read_attribute(""), 1.0, complianceInfo)
                result = DmlPercentageTextSpacing(value)
            elif name == "spcPts":
                int_value = reader.read_int_attribute(-1)
                result = DmlPointsTextSpacing(DmlTextPoints(int_value))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)
        return result