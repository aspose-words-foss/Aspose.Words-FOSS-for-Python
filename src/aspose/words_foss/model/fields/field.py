from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.field_partial_part_1 import Field_partial_part_1
from aspose.words_foss.model.fields.field_partial_part_2 import Field_partial_part_2
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcharcounter import FieldCharCounter
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.format.fieldformat import FieldFormat
    from aspose.words_foss.model.fields.fieldoldresultnodecollection import FieldOldResultNodeCollection
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
else:
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    FieldCharCounter = _lazy_import(globals(), 'FieldCharCounter', 'aspose.words_foss.model.fields.fieldcharcounter', 'FieldCharCounter')
    FieldCode = _lazy_import(globals(), 'FieldCode', 'aspose.words_foss.model.fields.fieldcode.fieldcode', 'FieldCode')
    FieldFormat = _lazy_import(globals(), 'FieldFormat', 'aspose.words_foss.model.fields.format.fieldformat', 'FieldFormat')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.mailmerge.fieldaddressblock import FieldAddressBlock
    from aspose.words_foss.model.fields.fields.equationsandformulas.fieldadvance import FieldAdvance
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldask import FieldAsk
    from aspose.words_foss.model.fields.fields.documentinformation.fieldauthor import FieldAuthor
    from aspose.words_foss.model.fields.fields.numbering.fieldautonum import FieldAutoNum
    from aspose.words_foss.model.fields.fields.numbering.fieldautonumlgl import FieldAutoNumLgl
    from aspose.words_foss.model.fields.fields.numbering.fieldautonumout import FieldAutoNumOut
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotext import FieldAutoText
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotextlist import FieldAutoTextList
    from aspose.words_foss.model.fields.fields.transitional.fieldbarcode import FieldBarcode
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliography import FieldBibliography
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation
    from aspose.words_foss.model.fields.fields.documentinformation.fieldcomments import FieldComments
    from aspose.words_foss.model.fields.fields.documentautomation.fieldcompare import FieldCompare
    from aspose.words_foss.model.fields.fields.dateandtime.fieldcreatedate import FieldCreateDate
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase
    from aspose.words_foss.model.fields.fields.dateandtime.fielddate import FieldDate
    from aspose.words_foss.model.fields.fields.linksandreferences.fielddde import FieldDde
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldddeauto import FieldDdeAuto
    from aspose.words_foss.model.fields.fields.transitional.fielddisplaybarcode import FieldDisplayBarcode
    from aspose.words_foss.model.fields.fields.documentinformation.fielddocproperty import FieldDocProperty
    from aspose.words_foss.model.fields.fields.documentautomation.fielddocvariable import FieldDocVariable
    from aspose.words_foss.model.fields.fields.transitional.fieldeq import FieldEQ
    from aspose.words_foss.model.fields.fields.dateandtime.fieldedittime import FieldEditTime
    from aspose.words_foss.model.fields.fields.documentinformation.fieldfilename import FieldFileName
    from aspose.words_foss.model.fields.fields.documentinformation.fieldfilesize import FieldFileSize
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldfillin import FieldFillIn
    from aspose.words_foss.model.fields.fields.formfields.fieldformdropdown import FieldFormDropDown
    from aspose.words_foss.model.fields.fields.formfields.fieldformtext import FieldFormText
    from aspose.words_foss.model.fields.fields.equationsandformulas.fieldformula import FieldFormula
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldglossary import FieldGlossary
    from aspose.words_foss.model.fields.fields.documentautomation.fieldgotobutton import FieldGoToButton
    from aspose.words_foss.model.fields.fields.mailmerge.fieldgreetingline import FieldGreetingLine
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink import FieldHyperlink
    from aspose.words_foss.model.fields.fields.documentautomation.fieldif import FieldIf
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldimport import FieldImport
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldinclude import FieldInclude
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludepicture import FieldIncludePicture
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetext import FieldIncludeText
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex
    from aspose.words_foss.model.fields.fields.transitional.fieldinfo import FieldInfo
    from aspose.words_foss.model.fields.fields.documentinformation.fieldkeywords import FieldKeywords
    from aspose.words_foss.model.fields.fields.documentinformation.fieldlastsavedby import FieldLastSavedBy
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldlink import FieldLink
    from aspose.words_foss.model.fields.fields.numbering.fieldlistnum import FieldListNum
    from aspose.words_foss.model.fields.fields.documentautomation.fieldmacrobutton import FieldMacroButton
    from aspose.words_foss.model.fields.fields.transitional.fieldmergebarcode import FieldMergeBarcode
    from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefield import FieldMergeField
    from aspose.words_foss.model.fields.fields.mailmerge.fieldmergerec import FieldMergeRec
    from aspose.words_foss.model.fields.fields.mailmerge.fieldmergeseq import FieldMergeSeq
    from aspose.words_foss.model.fields.fields.mailmerge.fieldnext import FieldNext
    from aspose.words_foss.model.fields.fields.mailmerge.fieldnextif import FieldNextIf
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldnoteref import FieldNoteRef
    from aspose.words_foss.model.fields.fields.documentinformation.fieldnumchars import FieldNumChars
    from aspose.words_foss.model.fields.fields.documentinformation.fieldnumpages import FieldNumPages
    from aspose.words_foss.model.fields.fields.documentinformation.fieldnumwords import FieldNumWords
    from aspose.words_foss.model.fields.fields.numbering.fieldpage import FieldPage
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldpageref import FieldPageRef
    from aspose.words_foss.model.fields.fields.documentautomation.fieldprint import FieldPrint
    from aspose.words_foss.model.fields.fields.dateandtime.fieldprintdate import FieldPrintDate
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldquote import FieldQuote
    from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldref import FieldRef
    from aspose.words_foss.model.fields.fields.numbering.fieldrevnum import FieldRevNum
    from aspose.words_foss.model.fields.fields.dateandtime.fieldsavedate import FieldSaveDate
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldset import FieldSet
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldshape import FieldShape
    from aspose.words_foss.model.fields.fields.mailmerge.fieldskipif import FieldSkipIf
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldstyleref import FieldStyleRef
    from aspose.words_foss.model.fields.fields.documentinformation.fieldsubject import FieldSubject
    from aspose.words_foss.model.fields.fields.equationsandformulas.fieldsymbol import FieldSymbol
    from aspose.words_foss.model.fields.fields.indexandtables.fieldta import FieldTA
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtc import FieldTC
    from aspose.words_foss.model.fields.fields.documentinformation.fieldtemplate import FieldTemplate
    from aspose.words_foss.model.fields.fields.dateandtime.fieldtime import FieldTime
    from aspose.words_foss.model.fields.fields.documentinformation.fieldtitle import FieldTitle
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtoa import FieldToa
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc
    from aspose.words_foss.model.fields.fields.other.fieldunknown import FieldUnknown
    from aspose.words_foss.model.fields.fields.userinformation.fielduseraddress import FieldUserAddress
    from aspose.words_foss.model.fields.fields.userinformation.fielduserinitials import FieldUserInitials
    from aspose.words_foss.model.fields.fields.userinformation.fieldusername import FieldUserName
    from aspose.words_foss.model.fields.fields.indexandtables.fieldxe import FieldXE


class Field(Field_partial_part_1, Field_partial_part_2):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, bundle: 'FieldBundle', /) -> None: ...
    def __init__(self, bundle: 'FieldBundle' = ..., /) -> None:
        self.__bundle: 'FieldBundle' = None
        self.__field_code_cache: FieldCode = None
        self.__field_format_cache: FieldFormat = None
        self.__update_context: 'FieldUpdateContext' = None
        self.__old_result_nodes: FieldOldResultNodeCollection = None
        self.__old_result_end_paragraph: Paragraph = None
        self.__old_result_start_paragraph: Paragraph = None
        if bundle is not ...:
            self.__bundle = bundle

    def before_unlink(self) -> None:
        pass

    def begin_update(self, context: 'FieldUpdateContext') -> None:
        self.__update_context = context
        self.parse_field_code()

    def determine_field_type(self) -> None:
        self.__bundle.determine_field_type()

    @property
    def display_result(self) -> str:
        from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
        fake_result = self.get_fake_result()
        if fake_result is not None:
            return NodeTextCollector.get_text(fake_result, True)
        return self.get_result(True)

    @property
    def document(self) -> DocumentBase:
        return self.start.document

    @property
    def end(self) -> FieldEnd:
        return self.__bundle.end

    def end_update(self) -> None:
        self.__update_context = None

    def ensure_field_code_cache(self) -> None:
        if not self.has_field_code_cache:
            self.parse_field_code()

    def fetch_document(self) -> Document:
        return self.start.fetch_document()

    @property
    def field_code_cache(self) -> FieldCode:
        self.ensure_field_code_cache()
        return self.__field_code_cache

    @property
    def field_code_end(self) -> FieldChar:
        return self.__bundle.field_code_end

    @property
    def format(self) -> FieldFormat:
        if self.__field_format_cache is None:
            self.__field_format_cache = FieldFormat(self)
        return self.__field_format_cache

    def get_default_date_time_format(self) -> str:
        return None

    def get_fake_result(self) -> NodeRange:
        return None

    def get_field_type_from_code(self) -> FieldType:
        from aspose.words_foss.model.fields import fieldutil
        return fieldutil.get_field_type(self.field_code_cache.field_type)

    def get_page_number_format_section(self) -> Section:
        return None

    def get_result(self, isFieldResultMode: bool) -> str:
        if self.has_separator:
            from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
            return NodeTextCollector.get_text(self.separator, False, self.end, False, isFieldResultMode)
        return ''

    def get_result_modifier(self) -> INodeModifier:
        return None

    @property
    def has_field_code_cache(self) -> bool:
        return self.__field_code_cache is not None

    @property
    def has_separator(self) -> bool:
        return self.separator is not None

    def initialize(self, start: 'FieldStart', separator: FieldSeparator, end: FieldEnd) -> None:
        from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
        self.__bundle = FieldBundle(start, separator, end)

    def invalidate_field_code_cache(self) -> None:
        self.__field_code_cache = None

    @property
    def is_dirty(self) -> bool:
        return self.__bundle.is_dirty

    @is_dirty.setter
    def is_dirty(self, value: bool) -> None:
        self.__bundle.is_dirty = value

    @property
    def is_in_header_footer(self) -> bool:
        return self.start.get_ancestor(NodeType.HeaderFooter) is not None

    @property
    def is_locked(self) -> bool:
        return self.__bundle.is_locked

    @is_locked.setter
    def is_locked(self, value: bool) -> None:
        self.__bundle.is_locked = value

    @overload
    def is_topmost_field(self) -> bool: ...
    @overload
    def is_topmost_field(fieldEnd: FieldEnd, /) -> bool: ...
    def is_topmost_field(self, fieldEnd: FieldEnd = ..., /) -> bool:
        if isinstance(self, Field):
            field_end = self.end
        else:
            field_end = self
        current_position = DocumentPosition.create_position_after(field_end)
        field_char_counter = FieldCharCounter()
        while True:
            last_node = current_position.node
            while True:
                if not current_position.move(None, True, True, True, False, False):
                    return True
                if current_position.node is not last_node:
                    break
            current_node = current_position.node
            if FieldCharCounter.is_valid_field_char(current_node):
                if current_node.node_type == NodeType.FieldSeparator:
                    if not field_char_counter.is_in_field_code:
                        return False
                elif current_node.node_type == NodeType.FieldEnd:
                    if not field_char_counter.is_in_field:
                        parent_field_end = current_node
                        return parent_field_end.has_separator and Field.is_topmost_field(parent_field_end)
            field_char_counter.visit_node(current_node)

    @property
    def is_updating(self) -> bool:
        return self.update_context is not None

    @property
    def old_result_end_paragraph(self) -> Paragraph:
        return self.__old_result_end_paragraph

    @old_result_end_paragraph.setter
    def old_result_end_paragraph(self, value: Paragraph) -> None:
        self.__old_result_end_paragraph = value

    @property
    def old_result_start_paragraph(self) -> Paragraph:
        return self.__old_result_start_paragraph

    @old_result_start_paragraph.setter
    def old_result_start_paragraph(self, value: Paragraph) -> None:
        self.__old_result_start_paragraph = value

    def parse_field_code(self) -> None:
        if self.is_updating:
            self.__update_context.notify_field_code_parsing()
        self.__field_code_cache = FieldCode(self)
        if self.is_updating:
            self.__update_context.notify_field_code_parsed()

    def remove_field_code(self) -> None:
        NodeRemover.remove(self.start, False, self.field_code_end, False)

    def remove_field_result(self) -> None:
        if not self.has_separator:
            return
        from aspose.words_foss.model.fields import fieldutil
        NodeRemover.remove(self.separator, False, self.end, False, fieldutil.get_field_result_removal_node_join_mode(self))

    def remove_stored_old_result_nodes(self) -> None:
        self.__old_result_nodes = None

    @property
    def separator(self) -> FieldSeparator:
        if self.__bundle.has_separator == self.end.has_separator:
            return self.__bundle.separator
        from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
        if self.end.has_separator:
            self.__bundle.separator = FieldBundle.get_field_bundle_no_separator_check(self.start).separator
        else:
            self.__bundle.separator = None
        return self.__bundle.separator

    def set_field_code(self, fieldCode: str) -> None:
        self.remove_field_code()
        builder = DocumentBuilder(self.fetch_document())
        builder.move_to(self.field_code_end)
        builder.write(fieldCode)

    def set_field_type(self, fieldType: FieldType) -> None:
        self.__bundle.field_type = fieldType

    @property
    def start(self) -> 'FieldStart':
        return self.__bundle.start

    @property
    def supports_conditional_update(self) -> bool:
        return False

    @property
    def update_context(self) -> 'FieldUpdateContext':
        return self.__update_context

    @property
    def updater(self) -> 'FieldUpdater':
        return self.__update_context.updater

    def as_field(self) -> 'Field':
        """This object as Field, None if it is not one."""
        return self if isinstance(self, Field) else None

    def as_field_address_block(self) -> 'FieldAddressBlock':
        """This object as FieldAddressBlock, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldaddressblock import FieldAddressBlock
        return self if isinstance(self, FieldAddressBlock) else None

    def as_field_advance(self) -> 'FieldAdvance':
        """This object as FieldAdvance, None if it is not one."""
        from aspose.words_foss.model.fields.fields.equationsandformulas.fieldadvance import FieldAdvance
        return self if isinstance(self, FieldAdvance) else None

    def as_field_ask(self) -> 'FieldAsk':
        """This object as FieldAsk, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldask import FieldAsk
        return self if isinstance(self, FieldAsk) else None

    def as_field_author(self) -> 'FieldAuthor':
        """This object as FieldAuthor, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldauthor import FieldAuthor
        return self if isinstance(self, FieldAuthor) else None

    def as_field_auto_num(self) -> 'FieldAutoNum':
        """This object as FieldAutoNum, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldautonum import FieldAutoNum
        return self if isinstance(self, FieldAutoNum) else None

    def as_field_auto_num_lgl(self) -> 'FieldAutoNumLgl':
        """This object as FieldAutoNumLgl, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldautonumlgl import FieldAutoNumLgl
        return self if isinstance(self, FieldAutoNumLgl) else None

    def as_field_auto_num_out(self) -> 'FieldAutoNumOut':
        """This object as FieldAutoNumOut, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldautonumout import FieldAutoNumOut
        return self if isinstance(self, FieldAutoNumOut) else None

    def as_field_auto_text(self) -> 'FieldAutoText':
        """This object as FieldAutoText, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotext import FieldAutoText
        return self if isinstance(self, FieldAutoText) else None

    def as_field_auto_text_list(self) -> 'FieldAutoTextList':
        """This object as FieldAutoTextList, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotextlist import FieldAutoTextList
        return self if isinstance(self, FieldAutoTextList) else None

    def as_field_barcode(self) -> 'FieldBarcode':
        """This object as FieldBarcode, None if it is not one."""
        from aspose.words_foss.model.fields.fields.transitional.fieldbarcode import FieldBarcode
        return self if isinstance(self, FieldBarcode) else None

    def as_field_bibliography(self) -> 'FieldBibliography':
        """This object as FieldBibliography, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliography import FieldBibliography
        return self if isinstance(self, FieldBibliography) else None

    def as_field_citation(self) -> 'FieldCitation':
        """This object as FieldCitation, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation
        return self if isinstance(self, FieldCitation) else None

    def as_field_comments(self) -> 'FieldComments':
        """This object as FieldComments, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldcomments import FieldComments
        return self if isinstance(self, FieldComments) else None

    def as_field_compare(self) -> 'FieldCompare':
        """This object as FieldCompare, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentautomation.fieldcompare import FieldCompare
        return self if isinstance(self, FieldCompare) else None

    def as_field_create_date(self) -> 'FieldCreateDate':
        """This object as FieldCreateDate, None if it is not one."""
        from aspose.words_foss.model.fields.fields.dateandtime.fieldcreatedate import FieldCreateDate
        return self if isinstance(self, FieldCreateDate) else None

    def as_field_database(self) -> 'FieldDatabase':
        """This object as FieldDatabase, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase
        return self if isinstance(self, FieldDatabase) else None

    def as_field_date(self) -> 'FieldDate':
        """This object as FieldDate, None if it is not one."""
        from aspose.words_foss.model.fields.fields.dateandtime.fielddate import FieldDate
        return self if isinstance(self, FieldDate) else None

    def as_field_dde(self) -> 'FieldDde':
        """This object as FieldDde, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fielddde import FieldDde
        return self if isinstance(self, FieldDde) else None

    def as_field_dde_auto(self) -> 'FieldDdeAuto':
        """This object as FieldDdeAuto, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldddeauto import FieldDdeAuto
        return self if isinstance(self, FieldDdeAuto) else None

    def as_field_display_barcode(self) -> 'FieldDisplayBarcode':
        """This object as FieldDisplayBarcode, None if it is not one."""
        from aspose.words_foss.model.fields.fields.transitional.fielddisplaybarcode import FieldDisplayBarcode
        return self if isinstance(self, FieldDisplayBarcode) else None

    def as_field_doc_property(self) -> 'FieldDocProperty':
        """This object as FieldDocProperty, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fielddocproperty import FieldDocProperty
        return self if isinstance(self, FieldDocProperty) else None

    def as_field_doc_variable(self) -> 'FieldDocVariable':
        """This object as FieldDocVariable, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentautomation.fielddocvariable import FieldDocVariable
        return self if isinstance(self, FieldDocVariable) else None

    def as_field_edit_time(self) -> 'FieldEditTime':
        """This object as FieldEditTime, None if it is not one."""
        from aspose.words_foss.model.fields.fields.dateandtime.fieldedittime import FieldEditTime
        return self if isinstance(self, FieldEditTime) else None

    def as_field_eq(self) -> 'FieldEQ':
        """This object as FieldEQ, None if it is not one."""
        from aspose.words_foss.model.fields.fields.transitional.fieldeq import FieldEQ
        return self if isinstance(self, FieldEQ) else None

    def as_field_file_name(self) -> 'FieldFileName':
        """This object as FieldFileName, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldfilename import FieldFileName
        return self if isinstance(self, FieldFileName) else None

    def as_field_file_size(self) -> 'FieldFileSize':
        """This object as FieldFileSize, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldfilesize import FieldFileSize
        return self if isinstance(self, FieldFileSize) else None

    def as_field_fill_in(self) -> 'FieldFillIn':
        """This object as FieldFillIn, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldfillin import FieldFillIn
        return self if isinstance(self, FieldFillIn) else None

    def as_field_form_drop_down(self) -> 'FieldFormDropDown':
        """This object as FieldFormDropDown, None if it is not one."""
        from aspose.words_foss.model.fields.fields.formfields.fieldformdropdown import FieldFormDropDown
        return self if isinstance(self, FieldFormDropDown) else None

    def as_field_form_text(self) -> 'FieldFormText':
        """This object as FieldFormText, None if it is not one."""
        from aspose.words_foss.model.fields.fields.formfields.fieldformtext import FieldFormText
        return self if isinstance(self, FieldFormText) else None

    def as_field_formula(self) -> 'FieldFormula':
        """This object as FieldFormula, None if it is not one."""
        from aspose.words_foss.model.fields.fields.equationsandformulas.fieldformula import FieldFormula
        return self if isinstance(self, FieldFormula) else None

    def as_field_glossary(self) -> 'FieldGlossary':
        """This object as FieldGlossary, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldglossary import FieldGlossary
        return self if isinstance(self, FieldGlossary) else None

    def as_field_go_to_button(self) -> 'FieldGoToButton':
        """This object as FieldGoToButton, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentautomation.fieldgotobutton import FieldGoToButton
        return self if isinstance(self, FieldGoToButton) else None

    def as_field_greeting_line(self) -> 'FieldGreetingLine':
        """This object as FieldGreetingLine, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldgreetingline import FieldGreetingLine
        return self if isinstance(self, FieldGreetingLine) else None

    def as_field_hyperlink(self) -> 'FieldHyperlink':
        """This object as FieldHyperlink, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink import FieldHyperlink
        return self if isinstance(self, FieldHyperlink) else None

    def as_field_if(self) -> 'FieldIf':
        """This object as FieldIf, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentautomation.fieldif import FieldIf
        return self if isinstance(self, FieldIf) else None

    def as_field_import(self) -> 'FieldImport':
        """This object as FieldImport, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldimport import FieldImport
        return self if isinstance(self, FieldImport) else None

    def as_field_include(self) -> 'FieldInclude':
        """This object as FieldInclude, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldinclude import FieldInclude
        return self if isinstance(self, FieldInclude) else None

    def as_field_include_picture(self) -> 'FieldIncludePicture':
        """This object as FieldIncludePicture, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludepicture import FieldIncludePicture
        return self if isinstance(self, FieldIncludePicture) else None

    def as_field_include_text(self) -> 'FieldIncludeText':
        """This object as FieldIncludeText, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetext import FieldIncludeText
        return self if isinstance(self, FieldIncludeText) else None

    def as_field_index(self) -> 'FieldIndex':
        """This object as FieldIndex, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex
        return self if isinstance(self, FieldIndex) else None

    def as_field_info(self) -> 'FieldInfo':
        """This object as FieldInfo, None if it is not one."""
        from aspose.words_foss.model.fields.fields.transitional.fieldinfo import FieldInfo
        return self if isinstance(self, FieldInfo) else None

    def as_field_keywords(self) -> 'FieldKeywords':
        """This object as FieldKeywords, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldkeywords import FieldKeywords
        return self if isinstance(self, FieldKeywords) else None

    def as_field_last_saved_by(self) -> 'FieldLastSavedBy':
        """This object as FieldLastSavedBy, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldlastsavedby import FieldLastSavedBy
        return self if isinstance(self, FieldLastSavedBy) else None

    def as_field_link(self) -> 'FieldLink':
        """This object as FieldLink, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldlink import FieldLink
        return self if isinstance(self, FieldLink) else None

    def as_field_list_num(self) -> 'FieldListNum':
        """This object as FieldListNum, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldlistnum import FieldListNum
        return self if isinstance(self, FieldListNum) else None

    def as_field_macro_button(self) -> 'FieldMacroButton':
        """This object as FieldMacroButton, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentautomation.fieldmacrobutton import FieldMacroButton
        return self if isinstance(self, FieldMacroButton) else None

    def as_field_merge_barcode(self) -> 'FieldMergeBarcode':
        """This object as FieldMergeBarcode, None if it is not one."""
        from aspose.words_foss.model.fields.fields.transitional.fieldmergebarcode import FieldMergeBarcode
        return self if isinstance(self, FieldMergeBarcode) else None

    def as_field_merge_field(self) -> 'FieldMergeField':
        """This object as FieldMergeField, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefield import FieldMergeField
        return self if isinstance(self, FieldMergeField) else None

    def as_field_merge_rec(self) -> 'FieldMergeRec':
        """This object as FieldMergeRec, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldmergerec import FieldMergeRec
        return self if isinstance(self, FieldMergeRec) else None

    def as_field_merge_seq(self) -> 'FieldMergeSeq':
        """This object as FieldMergeSeq, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldmergeseq import FieldMergeSeq
        return self if isinstance(self, FieldMergeSeq) else None

    def as_field_next(self) -> 'FieldNext':
        """This object as FieldNext, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldnext import FieldNext
        return self if isinstance(self, FieldNext) else None

    def as_field_next_if(self) -> 'FieldNextIf':
        """This object as FieldNextIf, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldnextif import FieldNextIf
        return self if isinstance(self, FieldNextIf) else None

    def as_field_note_ref(self) -> 'FieldNoteRef':
        """This object as FieldNoteRef, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldnoteref import FieldNoteRef
        return self if isinstance(self, FieldNoteRef) else None

    def as_field_num_chars(self) -> 'FieldNumChars':
        """This object as FieldNumChars, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldnumchars import FieldNumChars
        return self if isinstance(self, FieldNumChars) else None

    def as_field_num_pages(self) -> 'FieldNumPages':
        """This object as FieldNumPages, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldnumpages import FieldNumPages
        return self if isinstance(self, FieldNumPages) else None

    def as_field_num_words(self) -> 'FieldNumWords':
        """This object as FieldNumWords, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldnumwords import FieldNumWords
        return self if isinstance(self, FieldNumWords) else None

    def as_field_page(self) -> 'FieldPage':
        """This object as FieldPage, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldpage import FieldPage
        return self if isinstance(self, FieldPage) else None

    def as_field_page_ref(self) -> 'FieldPageRef':
        """This object as FieldPageRef, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldpageref import FieldPageRef
        return self if isinstance(self, FieldPageRef) else None

    def as_field_print(self) -> 'FieldPrint':
        """This object as FieldPrint, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentautomation.fieldprint import FieldPrint
        return self if isinstance(self, FieldPrint) else None

    def as_field_print_date(self) -> 'FieldPrintDate':
        """This object as FieldPrintDate, None if it is not one."""
        from aspose.words_foss.model.fields.fields.dateandtime.fieldprintdate import FieldPrintDate
        return self if isinstance(self, FieldPrintDate) else None

    def as_field_quote(self) -> 'FieldQuote':
        """This object as FieldQuote, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldquote import FieldQuote
        return self if isinstance(self, FieldQuote) else None

    def as_field_rd(self) -> 'FieldRD':
        """This object as FieldRD, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
        return self if isinstance(self, FieldRD) else None

    def as_field_ref(self) -> 'FieldRef':
        """This object as FieldRef, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldref import FieldRef
        return self if isinstance(self, FieldRef) else None

    def as_field_rev_num(self) -> 'FieldRevNum':
        """This object as FieldRevNum, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldrevnum import FieldRevNum
        return self if isinstance(self, FieldRevNum) else None

    def as_field_save_date(self) -> 'FieldSaveDate':
        """This object as FieldSaveDate, None if it is not one."""
        from aspose.words_foss.model.fields.fields.dateandtime.fieldsavedate import FieldSaveDate
        return self if isinstance(self, FieldSaveDate) else None

    def as_field_seq(self) -> 'FieldSeq':
        """This object as FieldSeq, None if it is not one."""
        from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
        return self if isinstance(self, FieldSeq) else None

    def as_field_set(self) -> 'FieldSet':
        """This object as FieldSet, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldset import FieldSet
        return self if isinstance(self, FieldSet) else None

    def as_field_shape(self) -> 'FieldShape':
        """This object as FieldShape, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldshape import FieldShape
        return self if isinstance(self, FieldShape) else None

    def as_field_skip_if(self) -> 'FieldSkipIf':
        """This object as FieldSkipIf, None if it is not one."""
        from aspose.words_foss.model.fields.fields.mailmerge.fieldskipif import FieldSkipIf
        return self if isinstance(self, FieldSkipIf) else None

    def as_field_style_ref(self) -> 'FieldStyleRef':
        """This object as FieldStyleRef, None if it is not one."""
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldstyleref import FieldStyleRef
        return self if isinstance(self, FieldStyleRef) else None

    def as_field_subject(self) -> 'FieldSubject':
        """This object as FieldSubject, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldsubject import FieldSubject
        return self if isinstance(self, FieldSubject) else None

    def as_field_symbol(self) -> 'FieldSymbol':
        """This object as FieldSymbol, None if it is not one."""
        from aspose.words_foss.model.fields.fields.equationsandformulas.fieldsymbol import FieldSymbol
        return self if isinstance(self, FieldSymbol) else None

    def as_field_ta(self) -> 'FieldTA':
        """This object as FieldTA, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldta import FieldTA
        return self if isinstance(self, FieldTA) else None

    def as_field_tc(self) -> 'FieldTC':
        """This object as FieldTC, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtc import FieldTC
        return self if isinstance(self, FieldTC) else None

    def as_field_template(self) -> 'FieldTemplate':
        """This object as FieldTemplate, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldtemplate import FieldTemplate
        return self if isinstance(self, FieldTemplate) else None

    def as_field_time(self) -> 'FieldTime':
        """This object as FieldTime, None if it is not one."""
        from aspose.words_foss.model.fields.fields.dateandtime.fieldtime import FieldTime
        return self if isinstance(self, FieldTime) else None

    def as_field_title(self) -> 'FieldTitle':
        """This object as FieldTitle, None if it is not one."""
        from aspose.words_foss.model.fields.fields.documentinformation.fieldtitle import FieldTitle
        return self if isinstance(self, FieldTitle) else None

    def as_field_toa(self) -> 'FieldToa':
        """This object as FieldToa, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoa import FieldToa
        return self if isinstance(self, FieldToa) else None

    def as_field_toc(self) -> 'FieldToc':
        """This object as FieldToc, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc
        return self if isinstance(self, FieldToc) else None

    def as_field_unknown(self) -> 'FieldUnknown':
        """This object as FieldUnknown, None if it is not one."""
        from aspose.words_foss.model.fields.fields.other.fieldunknown import FieldUnknown
        return self if isinstance(self, FieldUnknown) else None

    def as_field_user_address(self) -> 'FieldUserAddress':
        """This object as FieldUserAddress, None if it is not one."""
        from aspose.words_foss.model.fields.fields.userinformation.fielduseraddress import FieldUserAddress
        return self if isinstance(self, FieldUserAddress) else None

    def as_field_user_initials(self) -> 'FieldUserInitials':
        """This object as FieldUserInitials, None if it is not one."""
        from aspose.words_foss.model.fields.fields.userinformation.fielduserinitials import FieldUserInitials
        return self if isinstance(self, FieldUserInitials) else None

    def as_field_user_name(self) -> 'FieldUserName':
        """This object as FieldUserName, None if it is not one."""
        from aspose.words_foss.model.fields.fields.userinformation.fieldusername import FieldUserName
        return self if isinstance(self, FieldUserName) else None

    def as_field_xe(self) -> 'FieldXE':
        """This object as FieldXE, None if it is not one."""
        from aspose.words_foss.model.fields.fields.indexandtables.fieldxe import FieldXE
        return self if isinstance(self, FieldXE) else None


from inspect import getattr_static as _static

Field.__init__ = _api.keywords(_static(Field, '__init__'), False, [[], ['bundle']])
Field.type = _static(Field, 'type_')
