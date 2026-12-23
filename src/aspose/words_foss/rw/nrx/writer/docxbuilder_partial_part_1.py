from __future__ import annotations
from typing import overload

from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.nrx import nrxnamespaces
    from aspose.words_foss.rw.nrx.writer import nrxxmlbuilder
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    nrxxmlbuilder = _lazy_import(globals(), 'nrxxmlbuilder', 'aspose.words_foss.rw.nrx.writer', 'nrxxmlbuilder')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')


class DocxBuilder_partial_part_1:
    def start_custom_properties_document_part(self) -> None:
        self.start_document("Properties")
        if self.is_iso_29500_strict:
            self.write_attribute_string("xmlns", "http://purl.oclc.org/ooxml/officeDocument/customProperties")
            self.write_attribute_string("xmlns:vt", "http://purl.oclc.org/ooxml/officeDocument/docPropsVTypes")
        else:
            self.write_attribute_string("xmlns", "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties")
            self.write_attribute_string("xmlns:vt", "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes")

    def start_document_with_standard_namespaces(self, rootName: str) -> None:
        ns = self._DocxBuilder__docx_namespaces
        self.start_document(rootName)
        if self.is_iso_29500_up:
            self.write_attribute_string("xmlns:wpc", ns.wordprocessing_canvas)
            self.write_word_2016_specific_ns()
            self.write_markup_compatibility_ns()
        else:
            self.write_attribute_string("xmlns:ve", ns.markup_compatibility)
        self.write_attribute_string("xmlns:o", nrxnamespaces.Office)
        self.write_attribute_string("xmlns:r", ns.relationships)
        self.write_attribute_string("xmlns:m", ns.math)
        self.write_attribute_string("xmlns:v", nrxnamespaces.Vml)
        if self.is_iso_29500_up:
            self.write_attribute_string("xmlns:wp14", ns.drawing_ml_iso_29500)
        self.write_attribute_string("xmlns:wp", ns.drawing_ml)
        self.write_attribute_string("xmlns:w10", nrxnamespaces.Word)
        self.write_attribute_string("xmlns:w", ns.main)
        if self.is_iso_29500_up:
            self.write_word_2012_specific_ns()
        self.write_attribute_string("xmlns:wne", ns.wml_beta)
        if self.is_iso_29500_up:
            self.write_w_16_ns()
            self.write_attribute_string("xmlns:wpg", ns.wordprocessing_group)
            self.write_attribute_string("xmlns:wpi", ns.wordprocessing_ink)
            self.write_attribute_string("xmlns:wps", ns.wordrocessing_shape)
            self.write_ignorable_ns(True)

    def start_extended_properties_document_part(self) -> None:
        self.start_document("Properties")
        if self.is_iso_29500_strict:
            self.write_attribute_string("xmlns", "http://purl.oclc.org/ooxml/officeDocument/extendedProperties")
            self.write_attribute_string("xmlns:vt", "http://purl.oclc.org/ooxml/officeDocument/docPropsVTypes")
        else:
            self.write_attribute_string("xmlns", "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties")
            self.write_attribute_string("xmlns:vt", "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes")

    def start_font_table_document_part(self) -> None:
        self.start_document("w:fonts")
        self.write_standard_namespaces()

    def start_settings_document_part(self) -> None:
        ns = self._DocxBuilder__docx_namespaces
        self.start_document("w:settings")
        if self.is_iso_29500_up:
            self.write_markup_compatibility_ns()
        self.write_attribute_string("xmlns:o", nrxnamespaces.Office)
        self.write_attribute_string("xmlns:r", ns.relationships)
        self.write_attribute_string("xmlns:m", ns.math)
        self.write_attribute_string("xmlns:v", nrxnamespaces.Vml)
        self.write_attribute_string("xmlns:w10", nrxnamespaces.Word)
        self.write_attribute_string("xmlns:w", ns.main)
        if self.is_iso_29500_up:
            self.write_word_2012_specific_ns()
            self.write_w_16_ns()
        self.write_attribute_string("xmlns:sl", ns.schema_library)
        if self.is_iso_29500_up:
            self.write_ignorable_ns(False)

    def start_styles_document_part(self) -> None:
        self.start_document("w:styles")
        self.write_standard_namespaces()

    def start_web_settings_document_part(self) -> None:
        self.start_document("w:webSettings")
        self.write_standard_namespaces()

    def write_bool_val_explicit(self, elementName: str, value: bool) -> None:
        self.write_val(elementName, "1" if value else "0")

    def write_border_core(self, elementName: str, border: Border) -> None:
        self.write_element_with_attributes(
            elementName,
            "w:val", docxenum.line_style_to_docx(border.line_style),
            "w:sz", border.raw_line_width,
            "w:space", border.raw_distance_from_text,
            "w:color", border.color_internal,
            "w:themeColor", border.theme_color_internal,
            "w:themeShade", border.theme_shade,
            "w:themeTint", border.theme_tint,
            "w:shadow", self.dont_write_off(border.shadow),
            "w:frame", self.dont_write_off(border.frame))

    def write_ignorable_ns(self, writeDrawingNs: bool) -> None:
        version = self._DocxBuilder__ms_word_extension_version
        prefixes = (
            "w14 w15"
            + (" wp14" if writeDrawingNs else "")
            + (" w16se w16cid" if version >= MsWordVersionCore.Word2016 else "")
            + (" w16 w16cex w16sdtdh" if version >= MsWordVersionCore.Word2019 else "")
        )
        self.write_attribute_string("mc:Ignorable", prefixes)

    def write_markup_compatibility_ns(self) -> None:
        ns = self._DocxBuilder__docx_namespaces
        self.write_attribute_string("xmlns:mc", ns.markup_compatibility)

    def write_shd(self, shading: Shading) -> None:
        # Example:
        #     <w:shd w:val="pct-12" w:color="auto" w:fill="0B1621" wx:bgcolor="0B1520" />

        if shading is None or shading.is_inherited:
            return

        self.write_element_with_attributes(
            "w:shd",
            "w:val", styleconvertutil.texture_index_to_xml(shading.texture, True),
            "w:color", shading.foreground_pattern_color_internal,
            "w:fill", shading.background_pattern_color_internal,
            "w:themeColor", shading.theme_color,
            "w:themeShade", shading.theme_shade,
            "w:themeTint", shading.theme_tint,
            "w:themeFill", shading.theme_fill,
            "w:themeFillShade", shading.theme_fill_shade,
            "w:themeFillTint", shading.theme_fill_tint)

    def write_standard_namespaces(self) -> None:
        ns = self._DocxBuilder__docx_namespaces
        if self.is_iso_29500_up:
            self.write_markup_compatibility_ns()
        self.write_attribute_string("xmlns:r", ns.relationships)
        self.write_attribute_string("xmlns:w", ns.main)
        if self.is_iso_29500_up:
            self.write_word_2012_specific_ns()
            self.write_w_16_ns()
            self.write_ignorable_ns(False)

    @overload
    def write_val(self, elementName: str, value: bool, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: object, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: str, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: DrColor, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: int, /) -> None: ...
    @overload
    def write_val(self, elementName: str, value: list[int], /) -> None: ...
    def write_val(self, elementName: str, value: bool | object | str | DrColor | int | list[int], /) -> None:
        if isinstance(value, bool):
            if value:
                self.write_empty_element(elementName)  # do not write "1", "1" is default
            else:
                nrxxmlbuilder.NrxXmlBuilder.write_val(self, elementName, "0")
        else:
            nrxxmlbuilder.NrxXmlBuilder.write_val(self, elementName, value)

    def write_w_16_ns(self) -> None:
        ns = self._DocxBuilder__docx_namespaces
        version = self._DocxBuilder__ms_word_extension_version
        if version >= MsWordVersionCore.Word2016:
            self.write_attribute_string("xmlns:w16cid", ns.w_16_cid)
            self.write_attribute_string("xmlns:w16se", ns.w_16_symex)
        if version >= MsWordVersionCore.Word2019:
            self.write_attribute_string("xmlns:w16", ns.w_16_markup)
            self.write_attribute_string("xmlns:w16cex", ns.w_16_cex)
            self.write_attribute_string("xmlns:w16sdtdh", ns.w_16_sdtdh)

    def write_word_2012_specific_ns(self) -> None:
        ns = self._DocxBuilder__docx_namespaces
        self.write_attribute_string("xmlns:w14", ns.w_14_markup)
        self.write_attribute_string("xmlns:w15", ns.w_15_markup)

    def write_word_2016_specific_ns(self) -> None:
        ns = self._DocxBuilder__docx_namespaces
        self.write_attribute_string("xmlns:cx", ns.chart_ex)
        self.write_attribute_string("xmlns:cx1", ns.chart_ex_1)
        self.write_attribute_string("xmlns:cx2", ns.chart_ex_2)
        self.write_attribute_string("xmlns:cx3", ns.chart_ex_3)
        self.write_attribute_string("xmlns:cx4", ns.chart_ex_4)
        self.write_attribute_string("xmlns:cx5", ns.chart_ex_5)