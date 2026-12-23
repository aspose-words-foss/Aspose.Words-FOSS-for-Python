from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmleffectreference import DmlEffectReference
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_font_collection_index
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfillreference import DmlFillReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontreference import DmlFontReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmllinereference import DmlLineReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    DmlEffectReference = _lazy_import(globals(), 'DmlEffectReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmleffectreference', 'DmlEffectReference')
    dml_to_font_collection_index = _lazy_import(globals(), 'dml_to_font_collection_index', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_font_collection_index')
    DmlFillReference = _lazy_import(globals(), 'DmlFillReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfillreference', 'DmlFillReference')
    DmlFontReference = _lazy_import(globals(), 'DmlFontReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfontreference', 'DmlFontReference')
    DmlLineReference = _lazy_import(globals(), 'DmlLineReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmllinereference', 'DmlLineReference')
    DmlShapeStyle = _lazy_import(globals(), 'DmlShapeStyle', 'aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle', 'DmlShapeStyle')


class DmlShapeStyleReader(DmlReaderBase):
    def __init__(self, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        super().__init__()
        self.__reader: NrxXmlReader = reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo

    def rea_line_reference(self) -> DmlLineReference:
        line_reference = DmlLineReference()
        line_reference.style_matrix_index = self.__reader.read_int_attribute("idx", 0)
        self.read_reference_content(line_reference)
        return line_reference

    @staticmethod
    def read(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlShapeStyle:
        if reader.local_name != "style":
            return None

        shape_style_reader = DmlShapeStyleReader(reader, complianceInfo)

        style = DmlShapeStyle()
        while reader.read_child("style"):
            local_name = reader.local_name
            if local_name == "effectRef":
                style.effect_reference = shape_style_reader.read_effect_reference()
            elif local_name == "fillRef":
                style.fill_reference = shape_style_reader.read_fill_reference()
            elif local_name == "fontRef":
                style.font_reference = shape_style_reader.read_font_reference()
            elif local_name == "lnRef":
                style.line_reference = shape_style_reader.rea_line_reference()
            else:
                DmlShapeStyleReader.warn_unexpected_and_ignore_element(reader)
        return style

    def read_effect_reference(self) -> DmlEffectReference:
        effect_reference = DmlEffectReference()
        effect_reference.style_matrix_index = self.__reader.read_int_attribute("idx", 0)
        self.read_reference_content(effect_reference)
        return effect_reference

    def read_fill_reference(self) -> DmlFillReference:
        fill_reference = DmlFillReference()
        fill_reference.style_matrix_index = self.__reader.read_int_attribute("idx", 0)
        self.read_reference_content(fill_reference)
        return fill_reference

    def read_font_reference(self) -> DmlFontReference:
        font_reference = DmlFontReference()
        idx_value = self.__reader.read_attribute("idx", "")
        font_reference.font_collection_index = dml_to_font_collection_index(idx_value)
        self.read_reference_content(font_reference)
        return font_reference

    def read_reference_content(self, reference: DmlStyleReferenceBase) -> None:
        current_tag_name = self.__reader.local_name
        while self.__reader.read_child(current_tag_name):
            new_color = DmlColorReader.read(self.__reader, self.__compliance_info)
            # Reader returns null if it founds unknown tag.
            # We filter null value to disable overwriting of
            # already initialized Color property by null values.
            if new_color is not None:
                reference.color = new_color