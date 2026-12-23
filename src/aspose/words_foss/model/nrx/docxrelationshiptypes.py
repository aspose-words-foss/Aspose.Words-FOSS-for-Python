from __future__ import annotations
from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
from aspose.words_foss.model.nrx.docxrelationshiptypes_partial_part_1 import DocxRelationshipTypes_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import enumutilpal
else:
    enumutilpal = _lazy_import(globals(), 'enumutilpal', 'aspose.foundation.base', 'enumutilpal')


class DocxRelationshipTypes(DocxRelationshipTypes_partial_part_1):
    __docx_relationship_types_strict: list[str]
    __docx_relationship_types_transitional: list[str]

    @classmethod
    def _static_init(cls) -> None:
        docx_relationship_type_count = enumutilpal.get_effective_array_length(DocxRelationshipType, 58)

        cls.__docx_relationship_types_strict = [None] * docx_relationship_type_count
        cls.init_docx_relationship_type_strict()

        cls.__docx_relationship_types_transitional = [None] * docx_relationship_type_count
        cls.init_docx_relationship_type_transitional()

    def __init__(self, isStrict: bool) -> None:
        self.__is_strict: bool = isStrict

    @property
    def attached_toolbars(self) -> str:
        return self.get_rel_type(DocxRelationshipType.AttachedToolbars)

    @property
    def control_binary(self) -> str:
        return self.get_rel_type(DocxRelationshipType.ControlBinary)

    @property
    def font(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Font)

    @property
    def frameset(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Frameset)

    def get_rel_type(self, relationshipTypeName: DocxRelationshipType) -> str:
        return DocxRelationshipTypes.get_type(relationshipTypeName, self.__is_strict)

    @staticmethod
    def get_type(relationshipTypeName: DocxRelationshipType, isStrict: bool) -> str:
        docx_relationship_types = (
            DocxRelationshipTypes.__docx_relationship_types_strict
            if isStrict
            else DocxRelationshipTypes.__docx_relationship_types_transitional
        )
        index = int(relationshipTypeName)
        if not 0 <= index < len(docx_relationship_types):
            raise IndexError("Index was outside the bounds of the array.")
        return docx_relationship_types[index]

    @staticmethod
    def init_docx_relationship_type_strict() -> None:
        strict = DocxRelationshipTypes.__docx_relationship_types_strict
        strict[DocxRelationshipType.OfficeDocument] = "http://purl.oclc.org/ooxml/officeDocument/relationships/officeDocument"
        strict[DocxRelationshipType.CoreProperties] = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties"
        strict[DocxRelationshipType.ExtendedProperties] = "http://purl.oclc.org/ooxml/officeDocument/relationships/extendedProperties"
        strict[DocxRelationshipType.CustomProperties] = "http://purl.oclc.org/ooxml/officeDocument/relationships/customProperties"
        strict[DocxRelationshipType.WebExtensionTaskPanes] = "http://schemas.microsoft.com/office/2011/relationships/webextensiontaskpanes"
        strict[DocxRelationshipType.Thumbnail] = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"
        strict[DocxRelationshipType.FontTable] = "http://purl.oclc.org/ooxml/officeDocument/relationships/fontTable"
        strict[DocxRelationshipType.Styles] = "http://purl.oclc.org/ooxml/officeDocument/relationships/styles"
        strict[DocxRelationshipType.Numbering] = "http://purl.oclc.org/ooxml/officeDocument/relationships/numbering"
        strict[DocxRelationshipType.Settings] = "http://purl.oclc.org/ooxml/officeDocument/relationships/settings"
        strict[DocxRelationshipType.WebSettings] = "http://purl.oclc.org/ooxml/officeDocument/relationships/webSettings"
        strict[DocxRelationshipType.Theme] = "http://purl.oclc.org/ooxml/officeDocument/relationships/theme"
        strict[DocxRelationshipType.ThemeOverride] = "http://purl.oclc.org/ooxml/officeDocument/relationships/themeOverride"
        strict[DocxRelationshipType.Header] = "http://purl.oclc.org/ooxml/officeDocument/relationships/header"
        strict[DocxRelationshipType.Footer] = "http://purl.oclc.org/ooxml/officeDocument/relationships/footer"
        strict[DocxRelationshipType.Comments] = "http://purl.oclc.org/ooxml/officeDocument/relationships/comments"
        strict[DocxRelationshipType.CommentsEx] = "http://schemas.microsoft.com/office/2011/relationships/commentsExtended"
        strict[DocxRelationshipType.CommentsIds] = "http://schemas.microsoft.com/office/2016/09/relationships/commentsIds"
        strict[DocxRelationshipType.CommentsExtensible] = "http://schemas.microsoft.com/office/2018/08/relationships/commentsExtensible"
        strict[DocxRelationshipType.Footnotes] = "http://purl.oclc.org/ooxml/officeDocument/relationships/footnotes"
        strict[DocxRelationshipType.Endnotes] = "http://purl.oclc.org/ooxml/officeDocument/relationships/endnotes"
        strict[DocxRelationshipType.GlossaryDocument] = "http://purl.oclc.org/ooxml/officeDocument/relationships/glossaryDocument"
        strict[DocxRelationshipType.CustomXml] = "http://purl.oclc.org/ooxml/officeDocument/relationships/customXml"
        strict[DocxRelationshipType.AlternativeFormatChunk] = "http://purl.oclc.org/ooxml/officeDocument/relationships/aFChunk"
        strict[DocxRelationshipType.Chart] = "http://purl.oclc.org/ooxml/officeDocument/relationships/chart"
        strict[DocxRelationshipType.DiagramColors] = "http://purl.oclc.org/ooxml/officeDocument/relationships/diagramColors"
        strict[DocxRelationshipType.DiagramData] = "http://purl.oclc.org/ooxml/officeDocument/relationships/diagramData"
        strict[DocxRelationshipType.DiagramLayout] = "http://purl.oclc.org/ooxml/officeDocument/relationships/diagramLayout"
        strict[DocxRelationshipType.DiagramStyle] = "http://purl.oclc.org/ooxml/officeDocument/relationships/diagramQuickStyle"
        strict[DocxRelationshipType.PrinterSettings] = "http://purl.oclc.org/ooxml/officeDocument/relationships/printerSettings"
        strict[DocxRelationshipType.SubDocument] = "http://purl.oclc.org/ooxml/officeDocument/relationships/subDocument"
        strict[DocxRelationshipType.Image] = "http://purl.oclc.org/ooxml/officeDocument/relationships/image"
        strict[DocxRelationshipType.Video] = "http://purl.oclc.org/ooxml/officeDocument/relationships/video"
        strict[DocxRelationshipType.OleObject] = "http://purl.oclc.org/ooxml/officeDocument/relationships/oleObject"
        strict[DocxRelationshipType.Control] = "http://purl.oclc.org/ooxml/officeDocument/relationships/control"
        strict[DocxRelationshipType.Package] = "http://purl.oclc.org/ooxml/officeDocument/relationships/package"
        strict[DocxRelationshipType.Hyperlink] = "http://purl.oclc.org/ooxml/officeDocument/relationships/hyperlink"
        strict[DocxRelationshipType.AttachedTemplate] = "http://purl.oclc.org/ooxml/officeDocument/relationships/attachedTemplate"
        strict[DocxRelationshipType.ChartEx] = "http://schemas.microsoft.com/office/2014/relationships/chartEx"
        strict[DocxRelationshipType.Vba] = "http://schemas.microsoft.com/office/2006/relationships/vbaProject"
        strict[DocxRelationshipType.Customizations] = "http://schemas.microsoft.com/office/2006/relationships/keyMapCustomizations"
        strict[DocxRelationshipType.People] = "http://schemas.microsoft.com/office/2011/relationships/people"
        strict[DocxRelationshipType.ChartDrawing] = "http://purl.oclc.org/ooxml/officeDocument/relationships/chartUserShapes"
        strict[DocxRelationshipType.ChartStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartStyle"
        strict[DocxRelationshipType.ChartColorStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartColorStyle"
        strict[DocxRelationshipType.DiagramDrawing] = "http://schemas.microsoft.com/office/2007/relationships/diagramDrawing"
        strict[DocxRelationshipType.CustomXmlProperties] = "http://purl.oclc.org/ooxml/officeDocument/relationships/customXmlProps"
        strict[DocxRelationshipType.VbaData] = "http://schemas.microsoft.com/office/2006/relationships/wordVbaData"
        strict[DocxRelationshipType.VbaProjectSignature] = "http://schemas.microsoft.com/office/2006/relationships/vbaProjectSignature"
        strict[DocxRelationshipType.AttachedToolbars] = "http://schemas.microsoft.com/office/2006/relationships/attachedToolbars"
        strict[DocxRelationshipType.MailMergeDataSource] = "http://purl.oclc.org/ooxml/officeDocument/relationships/mailMergeSource"
        strict[DocxRelationshipType.MailMergeHeaderSource] = "http://purl.oclc.org/ooxml/officeDocument/relationships/mailMergeHeaderSource"
        strict[DocxRelationshipType.MailMergeRecipientData] = "http://purl.oclc.org/ooxml/officeDocument/relationships/mailMergeRecipientData"
        strict[DocxRelationshipType.Font] = "http://purl.oclc.org/ooxml/officeDocument/relationships/font"
        strict[DocxRelationshipType.Frameset] = "http://purl.oclc.org/ooxml/officeDocument/relationships/frame"
        strict[DocxRelationshipType.ControlBinary] = "http://schemas.microsoft.com/office/2006/relationships/activeXControlBinary"
        strict[DocxRelationshipType.SaveThroughXslt] = "http://purl.oclc.org/ooxml/officeDocument/relationships/transform"
        strict[DocxRelationshipType.WebExtension] = "http://schemas.microsoft.com/office/2011/relationships/webextension"

    @staticmethod
    def init_docx_relationship_type_transitional() -> None:
        transitional = DocxRelationshipTypes.__docx_relationship_types_transitional
        transitional[DocxRelationshipType.OfficeDocument] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
        transitional[DocxRelationshipType.CoreProperties] = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties"
        transitional[DocxRelationshipType.ExtendedProperties] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties"
        transitional[DocxRelationshipType.CustomProperties] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/custom-properties"
        transitional[DocxRelationshipType.WebExtensionTaskPanes] = "http://schemas.microsoft.com/office/2011/relationships/webextensiontaskpanes"
        transitional[DocxRelationshipType.Thumbnail] = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"
        transitional[DocxRelationshipType.FontTable] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/fontTable"
        transitional[DocxRelationshipType.Styles] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles"
        transitional[DocxRelationshipType.Numbering] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering"
        transitional[DocxRelationshipType.Settings] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings"
        transitional[DocxRelationshipType.WebSettings] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/webSettings"
        transitional[DocxRelationshipType.Theme] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme"
        transitional[DocxRelationshipType.ThemeOverride] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/themeOverride"
        transitional[DocxRelationshipType.Header] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/header"
        transitional[DocxRelationshipType.Footer] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer"
        transitional[DocxRelationshipType.Comments] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments"
        transitional[DocxRelationshipType.CommentsEx] = "http://schemas.microsoft.com/office/2011/relationships/commentsExtended"
        transitional[DocxRelationshipType.CommentsIds] = "http://schemas.microsoft.com/office/2016/09/relationships/commentsIds"
        transitional[DocxRelationshipType.CommentsExtensible] = "http://schemas.microsoft.com/office/2018/08/relationships/commentsExtensible"
        transitional[DocxRelationshipType.Footnotes] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes"
        transitional[DocxRelationshipType.Endnotes] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/endnotes"
        transitional[DocxRelationshipType.GlossaryDocument] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/glossaryDocument"
        transitional[DocxRelationshipType.CustomXml] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml"
        transitional[DocxRelationshipType.AlternativeFormatChunk] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/aFChunk"
        transitional[DocxRelationshipType.Chart] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/chart"
        transitional[DocxRelationshipType.DiagramColors] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/diagramColors"
        transitional[DocxRelationshipType.DiagramData] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/diagramData"
        transitional[DocxRelationshipType.DiagramLayout] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/diagramLayout"
        transitional[DocxRelationshipType.DiagramStyle] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/diagramQuickStyle"
        transitional[DocxRelationshipType.PrinterSettings] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/printerSettings"
        transitional[DocxRelationshipType.SubDocument] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/subDocument"
        transitional[DocxRelationshipType.Image] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
        transitional[DocxRelationshipType.Video] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/video"
        transitional[DocxRelationshipType.OleObject] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/oleObject"
        transitional[DocxRelationshipType.Control] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/control"
        transitional[DocxRelationshipType.Package] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/package"
        transitional[DocxRelationshipType.Hyperlink] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink"
        transitional[DocxRelationshipType.AttachedTemplate] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/attachedTemplate"
        transitional[DocxRelationshipType.ChartEx] = "http://schemas.microsoft.com/office/2014/relationships/chartEx"
        transitional[DocxRelationshipType.Vba] = "http://schemas.microsoft.com/office/2006/relationships/vbaProject"
        transitional[DocxRelationshipType.Customizations] = "http://schemas.microsoft.com/office/2006/relationships/keyMapCustomizations"
        transitional[DocxRelationshipType.People] = "http://schemas.microsoft.com/office/2011/relationships/people"
        transitional[DocxRelationshipType.ChartDrawing] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/chartUserShapes"
        transitional[DocxRelationshipType.ChartStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartStyle"
        transitional[DocxRelationshipType.ChartColorStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartColorStyle"
        transitional[DocxRelationshipType.DiagramDrawing] = "http://schemas.microsoft.com/office/2007/relationships/diagramDrawing"
        transitional[DocxRelationshipType.CustomXmlProperties] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps"
        transitional[DocxRelationshipType.VbaData] = "http://schemas.microsoft.com/office/2006/relationships/wordVbaData"
        transitional[DocxRelationshipType.VbaProjectSignature] = "http://schemas.microsoft.com/office/2006/relationships/vbaProjectSignature"
        transitional[DocxRelationshipType.AttachedToolbars] = "http://schemas.microsoft.com/office/2006/relationships/attachedToolbars"
        transitional[DocxRelationshipType.MailMergeDataSource] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/mailMergeSource"
        transitional[DocxRelationshipType.MailMergeHeaderSource] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/mailMergeHeaderSource"
        transitional[DocxRelationshipType.MailMergeRecipientData] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/recipientData"
        transitional[DocxRelationshipType.Font] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/font"
        transitional[DocxRelationshipType.Frameset] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/frame"
        transitional[DocxRelationshipType.ControlBinary] = "http://schemas.microsoft.com/office/2006/relationships/activeXControlBinary"
        transitional[DocxRelationshipType.SaveThroughXslt] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/transform"
        transitional[DocxRelationshipType.WebExtension] = "http://schemas.microsoft.com/office/2011/relationships/webextension"

    @property
    def mail_merge_data_source(self) -> str:
        return self.get_rel_type(DocxRelationshipType.MailMergeDataSource)

    @property
    def mail_merge_header_source(self) -> str:
        return self.get_rel_type(DocxRelationshipType.MailMergeHeaderSource)

    @property
    def mail_merge_recipient_data(self) -> str:
        return self.get_rel_type(DocxRelationshipType.MailMergeRecipientData)

    @property
    def save_through_xslt(self) -> str:
        return self.get_rel_type(DocxRelationshipType.SaveThroughXslt)

    @property
    def styles(self) -> str:
        return self.get_rel_type(DocxRelationshipType.Styles)

    @property
    def vba_data(self) -> str:
        return self.get_rel_type(DocxRelationshipType.VbaData)

    @property
    def vba_project_signature(self) -> str:
        return self.get_rel_type(DocxRelationshipType.VbaProjectSignature)

    @property
    def web_extension(self) -> str:
        return self.get_rel_type(DocxRelationshipType.WebExtension)

    @property
    def web_extension_task_panes(self) -> str:
        return self.get_rel_type(DocxRelationshipType.WebExtensionTaskPanes)


DocxRelationshipTypes._static_init()