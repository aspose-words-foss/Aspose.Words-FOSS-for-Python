from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.nrx import nrxparaenum
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties import DmlParagraphProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbreakline import DmlTextBreakLine
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullet import DmlTextBullet
    from aspose.words_foss.model.drawing.core.dml.text.dmltextfield import DmlTextField
    from aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles import DmlTextListStyles
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
    from aspose.words_foss.rw.dml.reader.dmltransformreader import DmlTransformReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    nrxparaenum = _lazy_import(globals(), 'nrxparaenum', 'aspose.words_foss.rw.nrx', 'nrxparaenum')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlParagraph = _lazy_import(globals(), 'DmlParagraph', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraph', 'DmlParagraph')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlTextBreakLine = _lazy_import(globals(), 'DmlTextBreakLine', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbreakline', 'DmlTextBreakLine')
    DmlTextBullet = _lazy_import(globals(), 'DmlTextBullet', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullet', 'DmlTextBullet')
    DmlTextField = _lazy_import(globals(), 'DmlTextField', 'aspose.words_foss.model.drawing.core.dml.text.dmltextfield', 'DmlTextField')
    DmlTextShape = _lazy_import(globals(), 'DmlTextShape', 'aspose.words_foss.model.drawing.core.dml.text.dmltextshape', 'DmlTextShape')
    DmlTransformReader = _lazy_import(globals(), 'DmlTransformReader', 'aspose.words_foss.rw.dml.reader.dmltransformreader', 'DmlTransformReader')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')


class DmlTextShapeReader_partial_part_2:
    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlTextShape:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        if xml_reader.local_name != "txSp":
            return None
        result = DmlTextShape()
        while xml_reader.read_child("txSp"):
            local_name = xml_reader.local_name
            if local_name == "txBody":
                DmlTextShapeReader_partial_part_2.read_text_body(reader, result.text_body, "txBody")
            elif local_name == "useSpRect":
                result.use_shape_text_rectangle = True
            elif local_name == "xfrm":
                result.transform = DmlTransformReader.read_transform(xml_reader, compliance_info)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return result

    @staticmethod
    def read_auto_num_bullet(xmlReader: NrxXmlReader) -> DmlTextBullet:
        bullet = DmlTextBullet()
        bullet.start_at = xmlReader.read_int_attribute("startAt", 1)
        bullet.bullet_type = dmlenum.dml_to_text_bullet_type(xmlReader.read_attribute("type", ""))
        return bullet

    @staticmethod
    def read_blip_bullet(reader: DocxDocumentReaderBase) -> DmlTextBullet:
        bullet = DmlTextBullet()
        while reader.xml_reader.read_child("buBlip"):
            local_name = reader.xml_reader.local_name
            if local_name == "blip":
                bullet.picture_bullet = DmlFillReader.read_blip(reader)
            else:
                DmlReaderBase.warn_unexpected(reader.xml_reader)
        return bullet

    @staticmethod
    def read_break_line(reader: DocxDocumentReaderBase) -> DmlTextBreakLine:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
        xml_reader = reader.xml_reader
        break_line = DmlTextBreakLine()
        while xml_reader.read_child("br"):
            local_name = xml_reader.local_name
            if local_name == "rPr":
                DmlTextShapeReader.read_run_properties(break_line.run_properties, reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return break_line

    @staticmethod
    def read_inline(reader: DocxDocumentReaderBase) -> DmlParagraphTextElementBase:
        local_name = reader.xml_reader.local_name
        if local_name == "br":
            return DmlTextShapeReader_partial_part_2.read_break_line(reader)
        if local_name == "fld":
            return DmlTextShapeReader_partial_part_2.read_text_field(reader)
        if local_name == "r":
            return DmlTextShapeReader_partial_part_2.read_run(reader)
        if local_name == "m":
            from aspose.words_foss.rw.dml.reader.dmltextmathreader import DmlTextMathReader
            return DmlTextMathReader.read(reader)
        DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)
        return None

    @staticmethod
    def read_list_styles(reader: DocxDocumentReaderBase, styles: DmlTextListStyles) -> None:
        xml_reader = reader.xml_reader
        while xml_reader.read_child("lstStyle"):
            local_name = xml_reader.local_name
            if local_name == "defPPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.default_paragraph_properties, reader)
            elif local_name == "lvl1pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_1_style, reader)
            elif local_name == "lvl2pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_2_style, reader)
            elif local_name == "lvl3pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_3_style, reader)
            elif local_name == "lvl4pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_4_style, reader)
            elif local_name == "lvl5pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_5_style, reader)
            elif local_name == "lvl6pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_6_style, reader)
            elif local_name == "lvl7pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_7_style, reader)
            elif local_name == "lvl8pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_8_style, reader)
            elif local_name == "lvl9pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(styles.list_level_9_style, reader)
            else:
                xml_reader.ignore_element()

    @overload
    @staticmethod
    def read_paragraph(reader: DocxDocumentReaderBase, /) -> DmlParagraph: ...
    @overload
    @staticmethod
    def read_paragraph(paragraph: DmlParagraph, reader: DocxDocumentReaderBase, /) -> None: ...
    @staticmethod
    def read_paragraph(reader: DocxDocumentReaderBase | DmlParagraph, reader_2: DocxDocumentReaderBase = ..., /) -> DmlParagraph | None:
        if reader_2 is ...:
            paragraph = DmlParagraph()
            DmlTextShapeReader_partial_part_2.read_paragraph(paragraph, reader)
            return paragraph
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
        paragraph = reader
        docx_reader = reader_2
        xml_reader = docx_reader.xml_reader
        while xml_reader.read_child("p"):
            local_name = xml_reader.local_name
            if local_name in ("br", "fld", "r", "m"):
                paragraph.add_element(DmlTextShapeReader_partial_part_2.read_inline(docx_reader))
            elif local_name == "pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(paragraph.properties, docx_reader)
            elif local_name == "endParaRPr":
                DmlTextShapeReader.read_run_properties(paragraph.end_paragraph_run_properties, docx_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return None

    @staticmethod
    def read_paragraph_properties(properties: DmlParagraphProperties, reader: DocxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
        xml_reader = reader.xml_reader
        local_name = xml_reader.local_name
        compliance_info = reader.compliance_info

        # Read attributes.
        while xml_reader.move_to_next_attribute():
            attr = xml_reader.local_name
            if attr == "algn":
                properties.alignment = dmlenum.dml_to_text_alignment(xml_reader.value)
            elif attr == "defTabSz":
                properties.default_tab_size = mathutil.double_to_int(xml_reader.get_value_as_emus(compliance_info))
            elif attr == "eaLnBrk":
                properties.is_east_asian_line_break_allowed = xml_reader.value_as_bool
            elif attr == "hangingPunct":
                properties.is_hanging_punctuation_allowed = xml_reader.value_as_bool
            elif attr == "fontAlgn":
                properties.font_alignment = dmlenum.dml_to_font_alignment(xml_reader.value)
            elif attr == "indent":
                properties.text_identation = xml_reader.value_as_int
            elif attr == "latinLnBrk":
                properties.is_latin_line_break_allowed = xml_reader.value_as_bool
            elif attr == "lvl":
                properties.level = xml_reader.value_as_int
            elif attr == "marL":
                properties.left_margin = xml_reader.value_as_int
            elif attr == "marR":
                properties.right_margin = xml_reader.value_as_int
            elif attr == "rtl":
                properties.right_to_left_flow_direction = xml_reader.value_as_bool
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        while xml_reader.read_child(local_name):
            child = xml_reader.local_name
            if child == "defRPr":
                properties.has_default_run_properties = True
                DmlTextShapeReader.read_run_properties(properties.default_run_properties, reader)
            elif child == "lnSpc":
                properties.line_spacing = DmlTextShapeReader.read_text_spacing(xml_reader, compliance_info)
            elif child == "spcAft":
                properties.space_after = DmlTextShapeReader.read_text_spacing(xml_reader, compliance_info)
            elif child == "spcBef":
                properties.space_before = DmlTextShapeReader.read_text_spacing(xml_reader, compliance_info)
            elif child == "buAutoNum":
                properties.bullet = DmlTextShapeReader_partial_part_2.read_auto_num_bullet(xml_reader)
            elif child == "buBlip":
                properties.bullet = DmlTextShapeReader_partial_part_2.read_blip_bullet(reader)
            elif child == "buChar":
                properties.bullet = DmlTextShapeReader.read_char_bullet(xml_reader)
            elif child == "buNone":
                properties.bullet = DmlTextBullet()
            elif child in ("buClr", "buClrTx"):
                properties.bullet_color = DmlTextShapeReader.read_bullet_color(xml_reader, compliance_info)
            elif child in ("buFont", "buFontTx"):
                properties.bullet_font = DmlTextShapeReader.read_bullet_font(xml_reader)
            elif child in ("buSzPct", "buSzPts", "buSzTx"):
                properties.bullet_size = DmlTextShapeReader.read_bullet_size(xml_reader, compliance_info)
            elif child == "tabLst":
                properties.tab_list = DmlTextShapeReader_partial_part_2.read_tab_list(xml_reader, compliance_info)
            elif child == "extLst":
                properties.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

    @staticmethod
    def read_run(reader: DocxDocumentReaderBase) -> DmlRun:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
        xml_reader = reader.xml_reader
        run = DmlRun()
        while xml_reader.read_child("r"):
            local_name = xml_reader.local_name
            if local_name == "t":
                run.text += xml_reader.read_string()
            elif local_name == "rPr":
                DmlTextShapeReader.read_run_properties(run.run_properties, reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return run

    @staticmethod
    def read_tab_list(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> TabStopCollection:
        tab_stops = TabStopCollection()
        while xmlReader.read_child("tabLst"):
            local_name = xmlReader.local_name
            if local_name == "tab":
                alignment = TabAlignment.Center
                pos = 0
                while xmlReader.move_to_next_attribute():
                    attr = xmlReader.local_name
                    if attr == "algn":
                        alignment = nrxparaenum.xml_to_tab_alignment(xmlReader.value, complianceInfo)
                    elif attr == "pos":
                        pos = mathutil.double_to_int(xmlReader.get_value_as_emus(complianceInfo))
                    else:
                        DmlReaderBase.warn_unexpected(xmlReader)
                tab_stops.add(TabStop(pos, alignment, TabLeader.None_))
            else:
                DmlReaderBase.warn_unexpected(xmlReader)
        return tab_stops

    @staticmethod
    def read_text_body(reader: DocxDocumentReaderBase, textBody: DmlTextBody, tagName: str) -> None:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
        xml_reader = reader.xml_reader
        while xml_reader.read_child(tagName):
            local_name = xml_reader.local_name
            if local_name == "p":
                textBody.add_paragraph(DmlTextShapeReader_partial_part_2.read_paragraph(reader))
            elif local_name == "lstStyle":
                DmlTextShapeReader_partial_part_2.read_list_styles(reader, textBody.text_list_styles)
            elif local_name == "bodyPr":
                DmlTextShapeReader.read_text_body_properties(reader, textBody.properties, reader.compliance_info)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_text_field(reader: DocxDocumentReaderBase) -> DmlTextField:
        from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
        xml_reader = reader.xml_reader
        field = DmlTextField()
        field.id = xml_reader.read_guid_attribute("id", "00000000-0000-0000-0000-000000000000")
        field.type_ = xml_reader.read_attribute("type", "")
        while xml_reader.read_child("fld"):
            local_name = xml_reader.local_name
            if local_name == "rPr":
                DmlTextShapeReader.read_run_properties(field.run_properties, reader)
            elif local_name == "pPr":
                DmlTextShapeReader_partial_part_2.read_paragraph_properties(field.paragraph_properties, reader)
            elif local_name == "t":
                field.text += xml_reader.read_string()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return field