from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmltextshapereader_partial_part_1 import DmlTextShapeReader_partial_part_1
from aspose.words_foss.rw.dml.reader.dmltextshapereader_partial_part_2 import DmlTextShapeReader_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_text_shape_type
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.text.dmlfont import DmlFont
    from aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader import DmlGeometryReader
    from aspose.words_foss.model.drawing.core.dml.readers.dmlpathreader import DmlPathReader
    from aspose.words_foss.model.drawing.core.dml.text.dmlpresettextwarp import DmlPresetTextWarp
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullet import DmlTextBullet
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletfont import DmlTextBulletFont
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.core.dml.geometries.ipresettextwarpxmlrepository import IPresetTextWarpXmlRepository
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.core.dml.geometries.presettextwarpxmlrepository import PresetTextWarpXmlRepository
    from aspose.foundation.base import stringutil
else:
    dml_to_text_shape_type = _lazy_import(globals(), 'dml_to_text_shape_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_text_shape_type')
    DmlFont = _lazy_import(globals(), 'DmlFont', 'aspose.words_foss.model.drawing.core.dml.text.dmlfont', 'DmlFont')
    DmlGeometryReader = _lazy_import(globals(), 'DmlGeometryReader', 'aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader', 'DmlGeometryReader')
    DmlPathReader = _lazy_import(globals(), 'DmlPathReader', 'aspose.words_foss.model.drawing.core.dml.readers.dmlpathreader', 'DmlPathReader')
    DmlPresetTextWarp = _lazy_import(globals(), 'DmlPresetTextWarp', 'aspose.words_foss.model.drawing.core.dml.text.dmlpresettextwarp', 'DmlPresetTextWarp')
    DmlTextBullet = _lazy_import(globals(), 'DmlTextBullet', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullet', 'DmlTextBullet')
    DmlTextBulletFont = _lazy_import(globals(), 'DmlTextBulletFont', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletfont', 'DmlTextBulletFont')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    PresetTextWarpXmlRepository = _lazy_import(globals(), 'PresetTextWarpXmlRepository', 'aspose.words_foss.model.drawing.core.dml.geometries.presettextwarpxmlrepository', 'PresetTextWarpXmlRepository')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class DmlTextShapeReader(DmlTextShapeReader_partial_part_1, DmlTextShapeReader_partial_part_2, DmlReaderBase):
    __preset_text_warp_xml_repository: IPresetTextWarpXmlRepository = None

    def __init__(self) -> None:
        pass

    @staticmethod
    def preset_text_warp_xml_repository() -> IPresetTextWarpXmlRepository:
        if DmlTextShapeReader.__preset_text_warp_xml_repository is None:
            DmlTextShapeReader.__preset_text_warp_xml_repository = PresetTextWarpXmlRepository()
        return DmlTextShapeReader.__preset_text_warp_xml_repository

    @staticmethod
    def read_bullet_font(xmlReader: NrxXmlReader) -> DmlTextBulletFont:
        bullet_font = DmlTextBulletFont()

        if xmlReader.local_name == "buFont":
            bullet_font.font = DmlTextShapeReader.read_font(xmlReader)

        return bullet_font

    @staticmethod
    def read_char_bullet(xmlReader: NrxXmlReader) -> DmlTextBullet:
        bullet = DmlTextBullet()
        bullet.bullet_char = xmlReader.read_attribute("char", "")
        return bullet

    @staticmethod
    def read_font(reader: NrxXmlReader) -> DmlFont:
        font = DmlFont()

        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "charset":
                font.similar_character_set = reader.value_as_int
            elif name == "panose":
                font.panose_setting = reader.value
            elif name == "pitchFamily":
                font.similar_font_family = reader.value_as_int
            elif name == "typeface":
                font.text_typeface = reader.value
            else:
                DmlReaderBase.warn_unexpected(reader)

        return font

    @staticmethod
    def read_guides(isPreset: bool, props: DmlTextBodyProperties, reader: NrxXmlReader) -> None:
        while reader.read_child("gdLst"):
            if reader.local_name == "gd":
                DmlGeometryReader.read_guide(False, props.preset_text_wrap.guides, isPreset, reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

    @staticmethod
    def read_path_list(props: DmlTextBodyProperties, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        while reader.read_child("pathLst"):
            if reader.local_name == "path":
                path = DmlPathReader.read(reader, complianceInfo)
                props.preset_text_wrap.add_path(path)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

    @staticmethod
    def read_preset_text_wrap(props: DmlTextBodyProperties, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        value = reader.read_attribute("prst", "")
        preset_text_warp = DmlPresetTextWarp()
        preset_text_warp.text_shape_type = dml_to_text_shape_type(value)
        props.preset_text_wrap = preset_text_warp
        preset_xml = DmlTextShapeReader.preset_text_warp_xml_repository().get_preset_text_warp_xml(value)

        if stringutil.has_chars(preset_xml):
            guides_reader = NrxXmlReader(preset_xml, None)
            DmlTextShapeReader.read_preset_text_wrap_guides(value, True, props, guides_reader, complianceInfo)

        # Read children
        while reader.read_child("prstTxWarp"):
            if reader.local_name == "avLst":
                DmlGeometryReader.read_adjustable_values(props.preset_text_wrap.guides, False, reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

    @staticmethod
    def read_preset_text_wrap_guides(tag: str, isPreset: bool, props: DmlTextBodyProperties, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        while reader.read_child(tag):
            name = reader.local_name
            if name == "pathLst":
                DmlTextShapeReader.read_path_list(props, reader, complianceInfo)
            elif name == "avLst":
                DmlGeometryReader.read_adjustable_values(props.preset_text_wrap.guides, isPreset, reader)
            elif name == "gdLst":
                DmlTextShapeReader.read_guides(isPreset, props, reader)
            elif name == "ahLst":
                DmlReaderBase.warn_not_supported_and_ignore_element(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

    @staticmethod
    def read_underline_fill(reader: DocxDocumentReaderBase) -> DmlFill:
        fill = None
        xml_reader = reader.xml_reader
        while xml_reader.read_child("uFill"):
            name = xml_reader.local_name
            if name in ("blipFill", "gradFill", "grpFill", "pattFill", "noFill", "solidFill"):
                fill = DmlFillReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return fill