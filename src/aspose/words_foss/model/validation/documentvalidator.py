from __future__ import annotations

from aspose.words_foss.model.validation.documentvalidator_partial_part_1 import DocumentValidator_partial_part_1
from aspose.words_foss.model.validation.documentvalidator_partial_part_2 import DocumentValidator_partial_part_2
from aspose.words_foss.model.validation.documentvalidator_partial_part_3 import DocumentValidator_partial_part_3
from aspose.words_foss.model.validation.documentvalidator_partial_part_4 import DocumentValidator_partial_part_4
from aspose.words_foss.model.validation.documentvalidator_partial_part_5 import DocumentValidator_partial_part_5
from aspose.words_foss.model.validation.documentvalidator_partial_part_6 import DocumentValidator_partial_part_6
from aspose.words_foss.model.validation.documentvalidator_partial_part_7 import DocumentValidator_partial_part_7

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.validation.annotationvalidator import AnnotationValidator
    from aspose.words_foss.model.validation.bookmarkvalidator import BookmarkValidator
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.validation.eqfieldconverter import EQFieldConverter
    from aspose.words_foss.model.validation.fieldvalidator import FieldValidator
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.validation.footnotevalidator import FootnoteValidator
    from aspose.words_foss.model.validation.iso29500complianceenforcer import Iso29500ComplianceEnforcer
    from aspose.words_foss.model.validation.mathvalidator import MathValidator
    from aspose.words_foss.model.validation.officemathtoshapeconverter import OfficeMathToShapeConverter
    from aspose.words_foss.model.settings.rsidtable import RsidTable
    from aspose.words_foss.model.validation.rubyconverter import RubyConverter
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.progress.savingprogressprocessor import SavingProgressProcessor
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander
    from aspose.words_foss.model.tables.tablemerger import TableMerger
    from aspose.words_foss.model.validation.tablevalidator import TableValidator
    from aspose.words_foss.model.validation.unitconverter import UnitConverter
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    DocumentValidatorActions = _lazy_import(globals(), 'DocumentValidatorActions', 'aspose.words_foss.model.validation.documentvalidatoractions', 'DocumentValidatorActions')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    TableMerger = _lazy_import(globals(), 'TableMerger', 'aspose.words_foss.model.tables.tablemerger', 'TableMerger')


class DocumentValidator(
    DocumentValidator_partial_part_1,
    DocumentValidator_partial_part_2,
    DocumentValidator_partial_part_3,
    DocumentValidator_partial_part_4,
    DocumentValidator_partial_part_5,
    DocumentValidator_partial_part_6,
    DocumentValidator_partial_part_7,
    DocumentVisitor,
):
    Ecma376FormatTitle: str = "OOXML ECMA-376"
    __max_tab_stop_position: int = 0xFFFF
    __line_numbering_attrs: list[int] = [2180, 2400, 2120, 2110]
    __static_save_actions: dict[SaveFormat, DocumentValidatorActions] = {}

    def __init__(self) -> None:
        super().__init__()
        self.__progress_processor: SavingProgressProcessor = None
        self.__save_info: SaveInfo = None
        self.__shape_validator: 'ShapeValidator' = None
        self.__custom_xml_validator: 'CustomXmlValidator' = None
        self.__iso_29500_compliance_enforcer: Iso29500ComplianceEnforcer = None
        self.__save_actions: DocumentValidatorActions = DocumentValidatorActions.None_
        self.__bookmark_validator: BookmarkValidator = None
        self.__annotation_validator: AnnotationValidator = None
        self.__field_validator: FieldValidator = None
        self.__math_validator: MathValidator = None
        self.__table_validator: TableValidator = None
        self.__list_validator: 'ListValidator' = None
        self.__footnote_validator: FootnoteValidator = None
        self.__used_font_names: ISetGeneric[str] = None
        self.__story_type_stack: StoryTypeStack = None
        self.__table_formatting_expanders: dict[DocumentBase, TableFormattingExpander] = None
        self.__unit_converter: UnitConverter = None
        self.__office_math_to_shape_converter: OfficeMathToShapeConverter = None
        self.__table_merger: TableMerger = TableMerger()
        self.__nested_tables: list[Table] = []
        self.__ruby_converter: RubyConverter = None
        self.__eq_field_converter: EQFieldConverter = None
        self.__rsid_table: RsidTable = None
        self.__sdt_stack: list[StructuredDocumentTag] = []
        self.__sdt_ids: HashSetGeneric[int] = HashSetGeneric()
        self.__sdt_range_stack: list[StructuredDocumentTagRangeStart] = []
        self.__xml_mapping_context: XmlMappingContext = None
        self.__list_labels_updated: bool = False

    @classmethod
    def _static_init(cls) -> None:
        doc_actions = (
            DocumentValidatorActions.ExpandTableStyles
            | DocumentValidatorActions.ConvertDmlPicturesToVml
            | DocumentValidatorActions.ExplicitAutoPreferredWidth
            | DocumentValidatorActions.WordTableLimits
        )
        cls.__static_save_actions[SaveFormat.Doc] = doc_actions
        cls.__static_save_actions[SaveFormat.Dot] = doc_actions

        docx_actions = (
            DocumentValidatorActions.NormalizeHorizontalMerge
            | DocumentValidatorActions.WordTableLimits
        )
        cls.__static_save_actions[SaveFormat.Docx] = docx_actions
        cls.__static_save_actions[SaveFormat.Dotx] = docx_actions
        cls.__static_save_actions[SaveFormat.Docm] = docx_actions
        cls.__static_save_actions[SaveFormat.Dotm] = docx_actions

        fopc_actions = (
            DocumentValidatorActions.NormalizeHorizontalMerge
            | DocumentValidatorActions.WordTableLimits
        )
        cls.__static_save_actions[SaveFormat.FlatOpc] = fopc_actions
        cls.__static_save_actions[SaveFormat.FlatOpcMacroEnabled] = fopc_actions
        cls.__static_save_actions[SaveFormat.FlatOpcTemplate] = fopc_actions
        cls.__static_save_actions[SaveFormat.FlatOpcTemplateMacroEnabled] = fopc_actions

        rtf_actions = (
            DocumentValidatorActions.ExpandTableStyles
            | DocumentValidatorActions.ConvertDmlPicturesToVml
            | DocumentValidatorActions.UpdateListLabels
            | DocumentValidatorActions.ExplicitAutoPreferredWidth
        )
        cls.__static_save_actions[SaveFormat.Rtf] = rtf_actions

        wml_actions = (
            DocumentValidatorActions.ConvertDmlPicturesToVml
            | DocumentValidatorActions.UpdateListLabels
            | DocumentValidatorActions.NormalizeHorizontalMerge
            | DocumentValidatorActions.WordTableLimits
        )
        cls.__static_save_actions[SaveFormat.WordML] = wml_actions

        cls.__static_save_actions[SaveFormat.Pdf] = (
            DocumentValidatorActions.Rendering
            | DocumentValidatorActions.LongBookmarkNames
        )
        cls.__static_save_actions[SaveFormat.Xps] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.OpenXps] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.XamlFixed] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Svg] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.HtmlFixed] = DocumentValidatorActions.Rendering

        cls.__static_save_actions[SaveFormat.Tiff] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Png] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Bmp] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Emf] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Jpeg] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Gif] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.Eps] = DocumentValidatorActions.Rendering
        cls.__static_save_actions[SaveFormat.WebP] = DocumentValidatorActions.Rendering

        html_based_actions = (
            DocumentValidatorActions.NonMSWordFormat
            & ~DocumentValidatorActions.ConvertDmlPicturesToVml
        )
        cls.__static_save_actions[SaveFormat.Html] = html_based_actions
        cls.__static_save_actions[SaveFormat.Mhtml] = html_based_actions
        cls.__static_save_actions[SaveFormat.Epub] = html_based_actions
        cls.__static_save_actions[SaveFormat.Azw3] = html_based_actions
        cls.__static_save_actions[SaveFormat.Mobi] = html_based_actions

        odt_actions = (
            DocumentValidatorActions.NonMSWordFormat
            | DocumentValidatorActions.UpdateFontInfo
            | DocumentValidatorActions.NormalizeHorizontalMerge
        )
        cls.__static_save_actions[SaveFormat.Odt] = odt_actions
        cls.__static_save_actions[SaveFormat.Ott] = odt_actions

        cls.__static_save_actions[SaveFormat.Text] = DocumentValidatorActions.NonMSWordFormat
        cls.__static_save_actions[SaveFormat.XamlFlow] = DocumentValidatorActions.NonMSWordFormat
        cls.__static_save_actions[SaveFormat.XamlFlowPack] = DocumentValidatorActions.NonMSWordFormat
        cls.__static_save_actions[SaveFormat.Markdown] = (
            DocumentValidatorActions.NonMSWordFormat
            | DocumentValidatorActions.LongBookmarkNames
        )

        docling_actions = (
            DocumentValidatorActions.ExpandTableStyles
            | DocumentValidatorActions.ConvertLegacyListFormatting
            | DocumentValidatorActions.UpdateListLabels
            | DocumentValidatorActions.NormalizeHorizontalMerge
        )
        cls.__static_save_actions[SaveFormat.Docling] = docling_actions

    def check_can_save_macros(self) -> None:
        if not self.__save_info.Document.has_macros:
            return

        if self.__save_info.save_format in (
            SaveFormat.Docx,
            SaveFormat.Dotx,
            SaveFormat.FlatOpc,
        ):
            raise InvalidOperationException(
                "This document contains macros (VBA project) and you are "
                "attempting to save it in a Macro-Free format. "
                "Such document will be invalid if created. "
                "You need to either save it in a Macro-Enabled format (.DOCM or .DOTM) or "
                "remove macros before saving using the Document.RemoveMacros method."
            )

    @staticmethod
    def fetch_save_actions(saveFormat: SaveFormat) -> DocumentValidatorActions:
        if saveFormat not in DocumentValidator.__static_save_actions:
            raise ArgumentOutOfRangeException("saveFormat")

        return DocumentValidator.__static_save_actions[saveFormat]

    def is_save_action(self, actions: DocumentValidatorActions) -> bool:
        return (self.__save_actions & actions) == actions

    @property
    def nested_tables(self) -> list[Table]:
        return self.__nested_tables

    def nil_border_hack(self, run: Run) -> None:
        if self.__save_info.save_format == SaveFormat.Docx:
            if run.run_pr.contains_key(fontattr.Border):
                border = run.run_pr.border
                if border.is_nil:
                    border.is_nil = False


DocumentValidator._static_init()