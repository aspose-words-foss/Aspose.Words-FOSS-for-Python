from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
else:
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')


class DocxRelationshipTypes_partial_part_1:
    @property
    def alternative_format_chunk(self) -> str:
        return self.get_rel_type(DocxRelationshipType.AlternativeFormatChunk)

    @property
    def attached_template(self) -> str:
        return self.get_rel_type(DocxRelationshipType.AttachedTemplate)

    @property
    def chart(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Chart)

    @property
    def chart_drawing(self) -> str:
        return self.get_rel_type(DocxRelationshipType.ChartDrawing)

    @property
    def comments(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Comments)

    @property
    def comments_ex(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CommentsEx)

    @property
    def comments_extensible(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CommentsExtensible)

    @property
    def comments_ids(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CommentsIds)

    @property
    def control(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Control)

    @property
    def core_properties(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CoreProperties)

    @property
    def custom_properties(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CustomProperties)

    @property
    def custom_xml(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CustomXml)

    @property
    def custom_xml_properties(self) -> str:
        return self.get_rel_type(DocxRelationshipType.CustomXmlProperties)

    @property
    def customizations(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Customizations)

    @property
    def diagram_colors(self) -> str:
        return self.get_rel_type(DocxRelationshipType.DiagramColors)

    @property
    def diagram_data(self) -> str:
        return self.get_rel_type(DocxRelationshipType.DiagramData)

    @property
    def diagram_drawing(self) -> str:
        return self.get_rel_type(DocxRelationshipType.DiagramDrawing)

    @property
    def diagram_layout(self) -> str:
        return self.get_rel_type(DocxRelationshipType.DiagramLayout)

    @property
    def diagram_style(self) -> str:
        return self.get_rel_type(DocxRelationshipType.DiagramStyle)

    @property
    def endnotes(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Endnotes)

    @property
    def extended_properties(self) -> str:
        return self.get_rel_type(DocxRelationshipType.ExtendedProperties)

    @property
    def font_table(self) -> str:
        return self.get_rel_type(DocxRelationshipType.FontTable)

    @property
    def footer(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Footer)

    @property
    def footnotes(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Footnotes)

    @property
    def glossary_document(self) -> str:
        return self.get_rel_type(DocxRelationshipType.GlossaryDocument)

    @property
    def header(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Header)

    @property
    def hyperlink(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Hyperlink)

    @property
    def image(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Image)

    @property
    def numbering(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Numbering)

    @property
    def office_document(self) -> str:
        return self.get_rel_type(DocxRelationshipType.OfficeDocument)

    @property
    def ole_object(self) -> str:
        return self.get_rel_type(DocxRelationshipType.OleObject)

    @property
    def package(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Package)

    @property
    def people(self) -> str:
        return self.get_rel_type(DocxRelationshipType.People)

    @property
    def printer_settings(self) -> str:
        return self.get_rel_type(DocxRelationshipType.PrinterSettings)

    @property
    def settings(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Settings)

    @property
    def sub_document(self) -> str:
        return self.get_rel_type(DocxRelationshipType.SubDocument)

    @property
    def theme(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Theme)

    @property
    def theme_override(self) -> str:
        return self.get_rel_type(DocxRelationshipType.ThemeOverride)

    @property
    def thumbnail(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Thumbnail)

    @property
    def vba(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Vba)

    @property
    def video(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Video)

    @property
    def web_settings(self) -> str:
        return self.get_rel_type(DocxRelationshipType.WebSettings)