from __future__ import annotations

import math
from typing import TYPE_CHECKING


from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.model.drawing.core.dml.outlines.dmlheadlineendstyle import DmlHeadLineEndStyle
from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import from_percent_or_dml_percent
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.drawing.core.dml.outlines.dmltaillineendstyle import DmlTailLineEndStyle
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_theme
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.outlines.dmlcustomdash import DmlCustomDash
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashstop import DmlDashStop
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_arrow_length
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_arrow_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_arrow_width
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_compound_line_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_line_ending_cap_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_preset_dash_type
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.outlines.dmlpresetdash import DmlPresetDash
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlCustomDash = _lazy_import(globals(), 'DmlCustomDash', 'aspose.words_foss.model.drawing.core.dml.outlines.dmlcustomdash', 'DmlCustomDash')
    DmlDashStop = _lazy_import(globals(), 'DmlDashStop', 'aspose.words_foss.model.drawing.core.dml.outlines.dmldashstop', 'DmlDashStop')
    dml_to_arrow_length = _lazy_import(globals(), 'dml_to_arrow_length', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_arrow_length')
    dml_to_arrow_type = _lazy_import(globals(), 'dml_to_arrow_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_arrow_type')
    dml_to_arrow_width = _lazy_import(globals(), 'dml_to_arrow_width', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_arrow_width')
    dml_to_compound_line_type = _lazy_import(globals(), 'dml_to_compound_line_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_compound_line_type')
    dml_to_line_ending_cap_type = _lazy_import(globals(), 'dml_to_line_ending_cap_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_line_ending_cap_type')
    dml_to_preset_dash_type = _lazy_import(globals(), 'dml_to_preset_dash_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_preset_dash_type')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    DmlPresetDash = _lazy_import(globals(), 'DmlPresetDash', 'aspose.words_foss.model.drawing.core.dml.outlines.dmlpresetdash', 'DmlPresetDash')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldash import DmlDash
    from aspose.words_foss.model.drawing.core.dml.outlines.dmllineendstyle import DmlLineEndStyle
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo


class DmlOutlineReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        super().__init__()
        self.__document_reader = reader

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__document_reader.compliance_info

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlOutline:

        outline_reader = DmlOutlineReader(reader)
        tag_name = reader.xml_reader.local_name

        if tag_name != "ln" and tag_name != "textOutline" and tag_name != "uLn" and tag_name != "hiddenLine":
            return None

        outline = DmlOutline()
        outline_reader.read_attributes(outline)
        outline_reader.read_child_tags(outline)
        return outline

    def read_attributes(self, outline: DmlOutline) -> None:
        self.read_width(outline)
        self.read_compound_line_type(outline)
        self.read_line_ending_cap(outline)
        self.read_stroke_alignment(outline)

    def read_child_tags(self, outline: DmlOutline) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_outline_child_tags(self, outline) is not _fast_paths.DECLINED:
                return
        self._read_outline_child_tags_port(outline)

    def _read_outline_child_tags_port(self, outline: DmlOutline) -> None:
        is_text = (self.xml_reader.local_name == "textOutline")

        element_name = self.xml_reader.local_name
        while self.xml_reader.read_child(element_name):
            tag = self.xml_reader.local_name
            if tag in ("gradFill", "pattFill", "noFill", "solidFill"):
                if is_text:
                    outline.fill = DmlFillReader.read_text_outline_fill(self.__document_reader)
                else:
                    outline.fill = DmlFillReader.read(self.__document_reader)
            elif tag == "prstDash":
                outline.dash = self.read_preset_dash()
            elif tag == "custDash":
                outline.dash = self.read_custom_dash()
            elif tag == "headEnd":
                outline.head_line_end_style = DmlHeadLineEndStyle()
                self.read_line_end_style(outline.head_line_end_style)
            elif tag == "tailEnd":
                outline.tail_line_end_style = DmlTailLineEndStyle()
                self.read_line_end_style(outline.tail_line_end_style)
            elif tag == "bevel":
                outline.line_join_style = JoinStyle.Bevel
            elif tag == "miter":
                self.read_miter(outline)
            elif tag == "round":
                outline.line_join_style = JoinStyle.Round
            elif tag == "extLst":
                outline.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_compound_line_type(self, outline: DmlOutline) -> None:
        attr_value = self.xml_reader.read_attribute("cmpd", "")

        if stringutil.has_chars(attr_value):
            outline.compound_line_type = dml_to_compound_line_type(attr_value)

    def read_custom_dash(self) -> DmlDash:
        dash = DmlCustomDash()
        while self.xml_reader.read_child("custDash"):
            tag = self.xml_reader.local_name
            if tag == "ds":
                dash.dash_stops.append(self.read_dash_stop())
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return dash

    def read_dash_stop(self) -> DmlDashStop:
        dash_stop = DmlDashStop()
        dash_stop.dash_length = from_percent_or_dml_percent(
            self.xml_reader.read_attribute("d", ""), self.compliance_info)
        dash_stop.space_length = from_percent_or_dml_percent(
            self.xml_reader.read_attribute("sp", ""), self.compliance_info)
        return dash_stop

    def read_line_end_length(self, attribureName: str) -> ArrowLength:
        attr_value = self.xml_reader.read_attribute(attribureName, "")
        return dml_to_arrow_length(attr_value)

    def read_line_end_style(self, endStyle: DmlLineEndStyle) -> None:
        endStyle.length = self.read_line_end_length("len")
        endStyle.type_ = self.read_line_end_type()
        endStyle.width = self.read_line_end_width("w")

    def read_line_end_type(self) -> ArrowType:
        attr_value = self.xml_reader.read_attribute("type", "")
        return dml_to_arrow_type(attr_value)

    def read_line_end_width(self, attribureName: str) -> ArrowWidth:
        attr_value = self.xml_reader.read_attribute(attribureName, "")
        return dml_to_arrow_width(attr_value)

    def read_line_ending_cap(self, outline: DmlOutline) -> None:
        attr_value = self.xml_reader.read_attribute("cap", "")

        if stringutil.has_chars(attr_value):
            outline.end_cap = dml_to_line_ending_cap_type(attr_value)

    def read_miter(self, outline: DmlOutline) -> None:
        outline.line_join_style = JoinStyle.Miter
        outline.line_miter_limit = from_percent_or_dml_percent(
            self.xml_reader.read_attribute("lim", ""), self.compliance_info)

    def read_preset_dash(self) -> DmlDash:
        dash = DmlPresetDash()
        val = self.xml_reader.read_attribute("solid")
        dash.preset = dml_to_preset_dash_type(val)
        return dash

    def read_stroke_alignment(self, outline: DmlOutline) -> None:
        attr_value = self.xml_reader.read_attribute("algn", "")

        if stringutil.has_chars(attr_value):
            outline.stroke_alignment = (attr_value == "in")

    def read_width(self, outline: DmlOutline) -> None:
        # If this attribute is omitted, then write nothing (then width from outline style will be used).
        attr_value = self.xml_reader.read_double_attribute("w", math.nan)

        if not math.isnan(attr_value):
            outline.width_in_emus = attr_value

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader