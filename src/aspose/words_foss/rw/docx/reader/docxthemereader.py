from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmlscene3dreader import DmlScene3DReader
from aspose.words_foss.rw.dml.reader.dmlshapeeffectreader import DmlShapeEffectReader
from aspose.words_foss.model.themes.effectstyle import EffectStyle
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_styles
from aspose.words_foss import _fast_theme
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import stringutil
    from aspose.foundation.opcpackaging.opcrelationship import OpcRelationship
    from aspose.words_foss.model.themes.defaultshapedefinition import DefaultShapeDefinition
    from aspose.words_foss.model.themes.defaultshapeproperties import DefaultShapeProperties
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.rw.dml.reader.dmlshapestylereader import DmlShapeStyleReader
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles import DmlTextListStyles
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.fonts.fontpitch import FontPitch
    from aspose.words_foss.model.themes.formatscheme import FormatScheme
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.themes.themefonts import ThemeFonts
    from aspose.words_foss.model.themes.themeobjectdefaults import ThemeObjectDefaults
    from aspose.words_foss.model.themes.themesupplementalfont import ThemeSupplementalFont
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DefaultShapeDefinition = _lazy_import(globals(), 'DefaultShapeDefinition', 'aspose.words_foss.model.themes.defaultshapedefinition', 'DefaultShapeDefinition')
    DefaultShapeProperties = _lazy_import(globals(), 'DefaultShapeProperties', 'aspose.words_foss.model.themes.defaultshapeproperties', 'DefaultShapeProperties')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    DmlShapeStyleReader = _lazy_import(globals(), 'DmlShapeStyleReader', 'aspose.words_foss.rw.dml.reader.dmlshapestylereader', 'DmlShapeStyleReader')
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    DmlTextListStyles = _lazy_import(globals(), 'DmlTextListStyles', 'aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles', 'DmlTextListStyles')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')
    FontPitch = _lazy_import(globals(), 'FontPitch', 'aspose.words_foss.model.fonts.fontpitch', 'FontPitch')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')
    ThemeFonts = _lazy_import(globals(), 'ThemeFonts', 'aspose.words_foss.model.themes.themefonts', 'ThemeFonts')
    ThemeObjectDefaults = _lazy_import(globals(), 'ThemeObjectDefaults', 'aspose.words_foss.model.themes.themeobjectdefaults', 'ThemeObjectDefaults')
    ThemeSupplementalFont = _lazy_import(globals(), 'ThemeSupplementalFont', 'aspose.words_foss.model.themes.themesupplementalfont', 'ThemeSupplementalFont')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxThemeReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__document_reader.compliance_info

    @staticmethod
    def read(reader: DocxDocumentReader) -> None:
        if reader.load_options.skip_formatting:
            return

        # Find the theme part is present. The theme part seems to be only specified for the
        # main document (not for glossary document).
        theme_xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.theme)
        if theme_xml_reader is None:
            return

        # Create a theme and store in the document.
        theme = Theme()
        reader.document.set_theme_internal(theme)

        # The theme needs this information from the settings to work properly.
        theme.theme_font_languages = reader.document.doc_pr.ThemeFontLanguages

        # Store the unparsed theme part in the model because we do not do full parsing yet.
        theme.set_theme_part(theme_xml_reader.part, theme_xml_reader.namespace_uri)

        # Also store unparsed in the model all internal child parts that are related to the theme.
        for rel in theme_xml_reader.part.rels:
            DocxThemeReader.read_theme_rel(rel, reader, theme)

        theme_reader = DocxThemeReader(reader)
        theme_reader.read_core(theme)
        reader.restore_part_reader()

    def read_background_fill_style_list(self, formatScheme: FormatScheme) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_background_fill_style_list(self, formatScheme) is not _fast_paths.DECLINED:
                return
        self._read_background_fill_style_list_port(formatScheme)

    def _read_background_fill_style_list_port(self, formatScheme: FormatScheme) -> None:
        while self.xml_reader.read_child("bgFillStyleLst"):
            fill = DmlFillReader.read(self.__document_reader)
            if fill is not None:
                formatScheme.add_background_fill_style(fill)

    @staticmethod
    def read_child_color(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlColor:
        if _fast_paths.ENABLED:
            result = _fast_theme.read_child_color(reader, complianceInfo)
            if result is not _fast_paths.DECLINED:
                return result
        return DocxThemeReader._read_child_color_port(reader, complianceInfo)

    @staticmethod
    def _read_child_color_port(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlColor:
        if not reader.read_child(reader.local_name):
            return None
        return DmlColorReader.read(reader, complianceInfo)

    def read_color_scheme(self, theme: Theme) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_color_scheme(self, theme) is not _fast_paths.DECLINED:
                return
        self._read_color_scheme_port(theme)

    def _read_color_scheme_port(self, theme: Theme) -> None:
        theme.color_scheme.name = self.xml_reader.read_attribute("name", "")

        while self.xml_reader.read_child("clrScheme"):
            color = None
            color_name = self.xml_reader.local_name
            if color_name in ("accent1", "accent2", "accent3", "accent4", "accent5", "accent6",
                              "dk1", "dk2", "folHlink", "hlink", "lt1", "lt2"):
                color = DocxThemeReader.read_child_color(self.xml_reader, self.compliance_info)
            elif color_name == "extLst":
                if not self.xml_reader.is_empty_element:
                    self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

            if color is not None:
                theme.color_scheme.add_color(color, themecolorconverter.from_string(color_name))

    def read_core(self, theme: Theme) -> None:
        # Now parse some of the theme XML that we understand.
        theme.name = self.xml_reader.read_attribute("name", "")

        while self.xml_reader.read_child("theme"):
            local = self.xml_reader.local_name
            if local == "themeElements":
                self.read_theme_elements(theme)
            elif local == "extLst":
                # Extensions are not parsed now. A theme extension can only contain the element 2.4.1.1
                # themeFamily [MS-ODRAWXML]. See also 2.2.8 Themes [MS-ODRAWXML].
                theme.extensions = DmlExtensionListReader.read(self.__document_reader)
            elif local == "objectDefaults":
                theme.object_defaults = self.read_object_defaults()
            elif local in ("custClrLst", "extraClrSchemeLst"):
                # A warning is not generated since we write this XML to output document
                # in ThemeWriter.WriteUnparsedElements.
                self.xml_reader.ignore_element()
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_effect_style(self, effectStyle: EffectStyle) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_effect_style(self, effectStyle) is not _fast_paths.DECLINED:
                return
        self._read_effect_style_port(effectStyle)

    def _read_effect_style_port(self, effectStyle: EffectStyle) -> None:
        while self.xml_reader.read_child("effectStyle"):
            local = self.xml_reader.local_name
            if local == "effectLst":
                effectStyle.effects = DmlShapeEffectReader.read_effects(self.__document_reader, True, False)
            elif local == "scene3d":
                effectStyle.scene_3_d_properties = DmlScene3DReader.read_scene_3_d_properties(
                    self.__document_reader, True, self.compliance_info)
            elif local == "sp3d":
                effectStyle.shape_3_d_properties = DmlScene3DReader.read_shape_3_d_properties(
                    self.__document_reader, True, self.compliance_info)
            elif local == "effectDag":
                effectStyle.effects = DmlShapeEffectReader.read_effects(self.__document_reader, True, True)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_effect_style_list(self, formatScheme: FormatScheme) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_effect_style_list(self, formatScheme) is not _fast_paths.DECLINED:
                return
        self._read_effect_style_list_port(formatScheme)

    def _read_effect_style_list_port(self, formatScheme: FormatScheme) -> None:
        while self.xml_reader.read_child("effectStyleLst"):
            effect_style = EffectStyle()
            self.read_effect_style(effect_style)
            formatScheme.add_effect_style(effect_style)

    def read_fill_style_list(self, formatScheme: FormatScheme) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_fill_style_list(self, formatScheme) is not _fast_paths.DECLINED:
                return
        self._read_fill_style_list_port(formatScheme)

    def _read_fill_style_list_port(self, formatScheme: FormatScheme) -> None:
        while self.xml_reader.read_child("fillStyleLst"):
            fill = DmlFillReader.read(self.__document_reader)
            if fill is not None:
                formatScheme.add_fill_style(fill)

    def read_font(self) -> FontInfo:
        if _fast_paths.ENABLED:
            font = _fast_styles.read_font(self)
            if font is not _fast_paths.DECLINED:
                return font
        return self._read_font_port()

    def _read_font_port(self) -> FontInfo:
        font = FontInfo()

        while self.xml_reader.move_to_next_attribute():
            local = self.xml_reader.local_name
            if local == "charset":
                font.charset = self.xml_reader.value_as_int
            elif local == "panose":
                font.panose = nrxxmlutil.hex_to_bytes(self.xml_reader.value, FontInfo.PanoseLength)
            elif local == "pitchFamily":
                font.pitch = FontPitch(self.xml_reader.value_as_int)
            elif local == "typeface":
                font.set_name(self.xml_reader.value)
            else:
                self.warn_unexpected(self.xml_reader)

        return font

    def read_font_scheme(self, theme: Theme) -> None:
        theme.font_scheme_name = self.xml_reader.read_attribute("name", "")

        while self.xml_reader.read_child("fontScheme"):
            local = self.xml_reader.local_name
            if local == "majorFont":
                theme.set_major_fonts(self.read_fonts())
            elif local == "minorFont":
                theme.set_minor_fonts(self.read_fonts())
            elif local == "extLst":
                if not self.xml_reader.is_empty_element:
                    self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_fonts(self) -> ThemeFonts:
        if _fast_paths.ENABLED:
            fonts = _fast_styles.read_fonts(self)
            if fonts is not _fast_paths.DECLINED:
                return fonts
        return self._read_fonts_port()

    def _read_fonts_port(self) -> ThemeFonts:
        fonts = ThemeFonts()

        elem_name = self.xml_reader.local_name
        while self.xml_reader.read_child(elem_name):
            local = self.xml_reader.local_name
            if local == "cs":
                fonts.ComplexScriptFontInfo = self.read_font()
            elif local == "ea":
                fonts.EastAsianFontInfo = self.read_font()
            elif local == "latin":
                fonts.LatinFontInfo = self.read_font()
            elif local == "font":
                self.read_supplemental_font(fonts)
            elif local == "extLst":
                if not self.xml_reader.is_empty_element:
                    self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        return fonts

    def read_format_scheme(self, theme: Theme) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_format_scheme(self, theme) is not _fast_paths.DECLINED:
                return
        self._read_format_scheme_port(theme)

    def _read_format_scheme_port(self, theme: Theme) -> None:
        theme.format_scheme.name = self.xml_reader.read_attribute("name", "")
        while self.xml_reader.read_child("fmtScheme"):
            local = self.xml_reader.local_name
            if local == "bgFillStyleLst":
                self.read_background_fill_style_list(theme.format_scheme)
            elif local == "fillStyleLst":
                self.read_fill_style_list(theme.format_scheme)
            elif local == "lnStyleLst":
                self.read_line_style_list(theme.format_scheme)
            elif local == "effectStyleLst":
                self.read_effect_style_list(theme.format_scheme)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_line_style_list(self, formatScheme: FormatScheme) -> None:
        if _fast_paths.ENABLED:
            if _fast_theme.read_line_style_list(self, formatScheme) is not _fast_paths.DECLINED:
                return
        self._read_line_style_list_port(formatScheme)

    def _read_line_style_list_port(self, formatScheme: FormatScheme) -> None:
        while self.xml_reader.read_child("lnStyleLst"):
            outline = DmlOutlineReader.read(self.__document_reader)
            if outline is not None:
                formatScheme.add_line_style(outline)

    def read_object_defaults(self) -> ThemeObjectDefaults:
        if self.xml_reader.is_empty_element:
            return None

        result = ThemeObjectDefaults()

        tag_name = self.xml_reader.local_name
        while self.xml_reader.read_child(tag_name):
            local = self.xml_reader.local_name
            if local == "spDef":
                result.shape_defaults = self.read_shape_defaults()
            elif local == "lnDef":
                result.line_defaults = self.read_shape_defaults()
            elif local == "txDef":
                result.text_defaults = self.read_shape_defaults()
            elif local == "extLst":
                if not self.xml_reader.is_empty_element:
                    self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        return result

    def read_shape_defaults(self) -> DefaultShapeDefinition:
        result = DefaultShapeDefinition()

        tag_name = self.xml_reader.local_name
        while self.xml_reader.read_child(tag_name):
            local = self.xml_reader.local_name
            if local == "spPr":
                result.shape_pr = DefaultShapeProperties()
                DmlNodePropertiesReader.read_shape_properties(self.__document_reader, result.shape_pr)
            elif local == "bodyPr":
                result.text_body_pr = DmlTextBodyProperties()
                DmlTextShapeReader.read_text_body_properties(
                    self.__document_reader, result.text_body_pr, self.__document_reader.compliance_info)
            elif local == "lstStyle":
                result.list_styles = DmlTextListStyles()
                DmlTextShapeReader.read_list_styles(self.__document_reader, result.list_styles)
            elif local == "style":
                result.style = DmlShapeStyleReader.read(self.xml_reader, self.__document_reader.compliance_info)
            elif local == "extLst":
                if not self.xml_reader.is_empty_element:
                    self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        return result

    def read_supplemental_font(self, themeFonts: ThemeFonts) -> None:
        if _fast_paths.ENABLED:
            if _fast_styles.read_supplemental_font(self, themeFonts) is not _fast_paths.DECLINED:
                return
        self._read_supplemental_font_port(themeFonts)

    def _read_supplemental_font_port(self, themeFonts: ThemeFonts) -> None:
        script = None
        typeface = None

        while self.xml_reader.move_to_next_attribute():
            local = self.xml_reader.local_name
            if local == "script":
                script = self.xml_reader.value
            elif local == "typeface":
                typeface = self.xml_reader.value
            else:
                self.warn_unexpected(self.xml_reader)

        if stringutil.has_chars(script):
            font = ThemeSupplementalFont(script, typeface)
            themeFonts.supplemental_fonts[font.script] = font

    def read_theme_elements(self, theme: Theme) -> None:
        tag_name = self.xml_reader.local_name
        while self.xml_reader.read_child(tag_name):
            local = self.xml_reader.local_name
            if local == "fontScheme":
                self.read_font_scheme(theme)
            elif local == "clrScheme":
                self.read_color_scheme(theme)
            elif local == "fmtScheme":
                self.read_format_scheme(theme)
            elif local == "extLst":
                if not self.xml_reader.is_empty_element:
                    self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    @staticmethod
    def read_theme_override(reader: DocxDocumentReaderBase) -> Theme:
        if not reader.is_docx:
            return None

        theme_override_rel_type = reader.rel_types.theme_override
        docx_reader = reader.xml_reader
        theme_override_part = reader.get_part_by_relationship_type(docx_reader.part, theme_override_rel_type)
        if theme_override_part is None:
            return None

        # WORDSNET-21265 Clone theme override part to avoid duplicated references to the same part (i.e. stream).
        theme_xml_reader = DocxXmlReader(
            theme_override_part.clone(),
            reader.load_options.warning_callback,
            WarningSource.DrawingML,
            reader.compliance_info)
        reader.push_part_reader(theme_xml_reader)

        # Create a theme and store in the document.
        theme = Theme()

        # The theme needs this information from the settings to work properly.
        theme.theme_font_languages = reader.document.doc_pr.ThemeFontLanguages

        # Store the unparsed theme part in the model because we do not do full parsing yet.
        theme.set_theme_part(theme_xml_reader.part, theme_xml_reader.namespace_uri)

        # Also store unparsed in the model all internal child parts that are related to the theme.
        for rel in theme_xml_reader.part.rels:
            DocxThemeReader.read_theme_rel(rel, reader, theme)

        theme_reader = DocxThemeReader(reader)
        # Theme override is actually themeElements.
        theme_reader.read_theme_elements(theme)

        # Restore reader.
        reader.restore_part_reader()

        return theme

    @staticmethod
    def read_theme_rel(rel: OpcRelationship, reader: DocxDocumentReaderBase, theme: Theme) -> None:
        base_xml_reader = reader.xml_reader
        theme_xml_reader = base_xml_reader if isinstance(base_xml_reader, DocxXmlReader) else None
        if rel.is_external or (theme_xml_reader is None):
            return

        part_name = theme_xml_reader.part.get_related_part_name(rel)
        part = reader.get_part_by_name(part_name)

        if part is not None:
            theme.related_parts[rel.id] = part
        else:
            # WORDSNET-24536 Skip parts which has "NULL" target in relations.
            part_name_text = '' if part_name is None else part_name
            reader.warn(
                WarningType.DataLoss,
                WarningSource.Docx,
                warningstrings.ThemePartMissing.format(part_name_text))

    @staticmethod
    def read_theme_xml(reader: DocxDocumentReader) -> Theme:
        # Create a theme and store in the document.
        theme = Theme()

        # The theme needs this information from the settings to work properly.
        theme.theme_font_languages = reader.document.doc_pr.ThemeFontLanguages

        theme_reader = DocxThemeReader(reader)
        theme_reader.read_core(theme)
        reader.restore_part_reader()

        return theme

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader